# 13: Smart Build Orchestration, Concurrency Locks & Host vs. Docker Execution

**Spec ID:** `REL-13`
**Status:** Active (Normative)
**Scope:** Generic high-speed build orchestration, cross-process mutual exclusion locking, dynamic CPU/RAM worker scaling, host-native vs. Docker build trade-offs, and reusable Python builder architecture for Rust, Tauri, Go, and polyglot repositories.
**Companion Specs:**

- [02-cross-compilation.md](./02-cross-compilation.md)
- [10-polyglot-targets-and-multi-binary-bundling.md](./10-polyglot-targets-and-multi-binary-bundling.md)
- [11-gitlab-raw-chunked-release-channel.md](./11-gitlab-raw-chunked-release-channel.md)
- [12-release-governance-hygiene-and-readme-sync.md](./12-release-governance-hygiene-and-readme-sync.md)

---

## 1. Host-Native Builds vs. Docker Containers (Decision Matrix)

For iterative local builds and desktop/CLI release compilation (especially Rust + Cargo + Tauri), **native host execution with dynamic concurrency control is faster and more reliable than Docker** on Windows and macOS workstations.

| Dimension | Native Host Smart Builder (Recommended) | Docker Container Build |
| :--- | :--- | :--- |
| **Filesystem I/O** | Direct NVMe/SSD access for Cargo `target/` incremental artifacts and `node_modules` | On Windows/macOS, bind-mounting host repos into Linux VM (WSL2 9P / VirtioFS) adds **3x–5x I/O overhead** across thousands of `.rlib`/`.rmeta` files |
| **Toolchain & Target ABI** | Native MSVC (`x86_64-pc-windows-msvc`), WebView2, or Apple `lipo` / codesign | Linux containers cannot natively link Windows MSVC GUI binaries or macOS `.dmg`/universal binaries without fragile cross-toolchains |
| **Incremental Cache** | Reuses warm `target/release/` and `dist/` directly on disk | Ephemeral container layers or isolated volumes lose cache parity unless manually mounted |
| **Host Binary Deployment** | Can atomically swap/relaunch local binaries (`%LOCALAPPDATA%\Programs\...`, `~/.local/bin/`) | Isolated from host process table and local install directories |
| **When Docker Wins** | — | Clean-room Linux release parity (`linux/amd64`, `linux/arm64`) on a Linux CI host or when building Linux-only server images |

> **Rule:** Never wrap local Windows or macOS Rust/Tauri builds inside Docker. Use Docker only on native Linux hosts/CI when targeting reproducible Linux containers or older `glibc` baselines.

---

## 2. Canonical Python Smart Builder Architecture

Repositories with heavy Rust/Tauri or polyglot toolchains SHOULD centralize build, test, and local deployment behind a single dependency-free Python orchestrator (e.g., `03-ai-scripts/58-smart-build-and-deploy.py` with CLI helpers in `03-ai-scripts/58-smart-deploy-cli.py` and shared utilities in `scripts/deploy_common.py`).

### 2.1 Core Capabilities (5-Layer Contract)

1. **Cross-Process Mutual Exclusion Lock (`acquire_build_lock` / `release_build_lock`):**
   - Lock file path: `<target-dir>/.<project>-build.lock` (JSON payload: `pid`, `timestamp`, `started_at`, `caller`).
   - Before starting `cargo` or `npm`, check if the lock exists and verify whether `pid` is actually alive (`OpenProcess` + `GetExitCodeProcess == 259` on Windows; `os.kill(pid, 0)` on POSIX).
   - **Stale lock eviction:** If the recorded PID is dead, delete the stale lock and proceed.
   - **Active lock handling:**
     - Default: print a clear skip notice (`Active Build PID`, `Running Duration`, `Triggered By`) and exit `0` (`is_skipped=True`) so concurrent agents do not fight over `target/.cargo-lock`.
     - `--wait`: poll every `2.0s` up to `wait_timeout` (default `300s`).
     - `--force`: unlink active lock and take ownership.
   - Always release the lock in a `finally:` block only when `lock_data["pid"] == os.getpid()`.

2. **Dynamic CPU Idle & Low-RAM Worker Scaling (`get_dynamic_worker_count`):**
   - Measure host CPU idle percentage via native OS APIs without external dependencies (`ctypes.windll.kernel32.GetSystemTimes` on Windows; `/proc/stat` delta on Linux):
     - `idle >= 70%`: scale to `effective_max` (all logical cores) for maximum throughput.
     - `40% <= idle < 70%`: scale to `50%` of logical cores to keep IDE/UI responsive.
     - `idle < 40%`: throttle to `min_workers` (e.g., `2`) to prevent thermal/UI freezes.
   - **Linux Low-RAM OOM Guard (`is_linux_low_ram`):** Strictly on Linux hosts with `< 16 GB` physical RAM (`/proc/meminfo` `MemTotal`), cap workers to `--jobs 1` and compile workspace crates sequentially (`_run_linux_lowmem_cargo`), setting `MALLOC_ARENA_MAX=2`, `CARGO_INCREMENTAL=0`, `CARGO_PROFILE_RELEASE_CODEGEN_UNITS=256`, and supervising with an optional `scripts/ram-watchdog.sh`. Windows, macOS, and `>= 16 GB` Linux hosts run unrestricted.

3. **Process Priority & Toolchain Environment (`get_extended_env`):**
   - Spawn compiler subprocesses with `BELOW_NORMAL_PRIORITY_CLASS` (`0x00004000`) on Windows so desktop apps and IDEs stay responsive under full-core builds.
   - Auto-discover `~/.cargo/bin`, LLVM (`libclang.dll` -> `LIBCLANG_PATH`, `lld-link.exe`), and NASM (`nasm.exe`) without requiring manual shell restarts.
   - Set `RUST_MIN_STACK=16777216` (`16 MB`) on Windows MSVC (never `64 MB`, which exhausts virtual memory commit charge) and `CARGO_INCREMENTAL=0` for clean release builds.

4. **Frontend Freshness Skip (`is_frontend_fresh`):**
   - Before invoking `npm run build` (`tsc && vite build`), compare `dist/index.html` mtime against `src/` and manifest files.
   - Skip frontend compilation automatically when `dist/` is already fresh unless `--rebuild-frontend` is passed.

5. **Artifact Mirroring, Packaging & Stale Cache Pruning:**
   - Mirror compiled binaries (`<ui-binary>`, `<cli-binary>`) from triple-specific output dirs (`target/<triple>/release/`) into `target/release/`.
   - Optionally package versioned ZIP/7z bundles with companion `install.ps1` / `install.sh` scripts (`package_release_binaries_zip`).
   - Run a post-build stale cache pruner (`run_stale_cache_pruner(keep_recent=3)`) to reclaim old incremental fingerprints without wiping the active release cache.

---

## 3. Generic Top-Level Python API Contract

Any project adopting this pattern SHOULD expose importable, typed result dataclasses and top-level functions so CI runners, test suites, and AI agents can invoke builds programmatically:

```python
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class SmartBuildResult:
    is_success: bool
    is_skipped: bool
    duration_seconds: float
    workers_used: int
    message: str
    zip_path: Optional[str] = None

def get_dynamic_worker_count(min_workers: int = 2, max_workers: Optional[int] = None) -> int: ...
def acquire_build_lock(caller_info: str = "smart_build", force: bool = False, wait: bool = False) -> tuple[bool, Optional[dict]]: ...
def smart_build(profile: str = "release", skip_frontend: bool = False, jobs: Optional[int] = None, force: bool = False, wait: bool = False) -> SmartBuildResult: ...
def smart_deploy(no_launch: bool = False, force: bool = False) -> object: ...
def smart_test(test_args: Optional[List[str]] = None, force: bool = False) -> object: ...
```

### 3.1 Standard CLI Invocation Matrix

| Action | Command | Behavior |
| :--- | :--- | :--- |
| **Smart Build** | `python <smart-build-script> --build` | Acquires lock, skips fresh frontend, scales Cargo `--jobs` by CPU/RAM |
| **Force Rebuild Frontend + Rust** | `python <smart-build-script> --build --rebuild-frontend --force` | Overrides active lock and forces `npm run build` + `cargo build` |
| **Wait for Active Build** | `python <smart-build-script> --build --wait` | Waits for in-flight PID lock instead of skipping |
| **Build + Local Deploy** | `python <smart-build-script> --deploy` | Builds if needed, atomically replaces local binaries, relaunches UI |
| **Deploy Without Relaunch** | `python <smart-build-script> --deploy --no-launch` | Useful for headless/CI verification |
| **Low-Memory Linux Mode** | `python <smart-build-script> --build --lowmem` | Forces sequential per-crate `--jobs 1` build |

---

## 4. Verification

```bash
python3 linter-scripts/check-spec-cross-links.py --root 02-spec --repo-root .
```

Expected: exit `0`.
