# 07: Universal `run.config.json` and Self-Healing Runner

**Spec ID:** `DIST-07`
**Status:** Active (Normative)
**Scope:** Universal `run.config.json` project manifest, `local-install.{ps1,sh}` self-healing rerun lifecycle, `--ci` non-interactive sequential mode, process-tree exit traps and `Wait-PortFree`, `.agm-build.lock` concurrency guard, dynamic CPU scaling, and Linux `< 16 GB` RAM `--lowmem` + `ram-watchdog.sh` protection.
**Companion Specs:**

- [03-runner-contract.md](./03-runner-contract.md)
- [06-fix-repo-forwarding.md](./06-fix-repo-forwarding.md)
- [../21-app/08-distribution-and-release.md](../21-app/08-distribution-and-release.md)

---

## 1. Universal `run.config.json` Schema

Repositories adopting the universal runner (`run.ps1` / `run.sh`) centralize project build, dev-server, and pre-flight metadata in a root `run.config.json` file instead of hardcoding paths or ports inside shell scripts.

### 1.1 Combined Configuration Structure

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "projectName": "antigravity-manager",
  "target": "tauri-desktop",
  "entrypoint": "src-tauri/Cargo.toml",
  "host": "127.0.0.1",
  "frontend": {
    "dir": "src",
    "port": 1420
  },
  "backend": {
    "dir": "src-tauri",
    "port": 8080
  },
  "commands": {
    "install": "npm ci",
    "dev:frontend": "npm run dev -- --port {fePort}",
    "dev:backend": "cargo run --manifest-path src-tauri/Cargo.toml -- --port {bePort}",
    "build": "npm run build && cargo build --release --manifest-path src-tauri/Cargo.toml",
    "test": "npm test && cargo test --manifest-path src-tauri/Cargo.toml",
    "lint": "cargo fmt -- --check && cargo clippy --all-targets"
  },
  "buildCmd": "npm run tauri build",
  "testCmd": "cargo test",
  "env": {
    "RUST_LOG": "info"
  },
  "preFlightChecks": [
    "node --version",
    "cargo --version",
    "rustc --version"
  ]
}
```

### 1.2 Placeholder Substitution Contract

Before executing any command under `commands.*`:

- Substitute `{fePort}` with `frontend.port` (or overridden `--fe-port`).
- Substitute `{bePort}` with `backend.port` (or overridden `--be-port`).
- Merge `env` key-value pairs cleanly into the child environment without discarding existing OS `PATH` entries.

---

## 2. Self-Healing Dependency Probe & Auto-Rerun Lifecycle

`run.ps1` / `run.sh` MUST recover automatically on fresh developer workstations when required runtimes or tools are missing:

```text
run.{ps1,sh} <original args...>
  │
  ├─► Step 1: Parse flags (--ci, --wait, --force, --lowmem, passthrough args)
  ├─► Step 2: Run preFlightChecks / toolchain dependency probes
  │      ├─► ALL PRESENT ──► Proceed to Build / Dev / Subcommand dispatch
  │      └─► MISSING DEPS ─► Attempt 1: If `gitmap` exists -> `gitmap aum install`
  │                          Attempt 2: Invoke `./local-install.ps1` or `./local-install.sh`
  │                          Re-load refreshed PATH / env shims
  │                          Re-exec self with exact original `@args` / `"$@"` (bounded retry = 1)
  │                          └─► Still missing after bootstrap? Exit non-zero with exact blocker
```

### Key Rules

1. **Verbatim Arg Preservation:** Self-rerun MUST preserve exact caller arguments (`@args` in PowerShell, `"$@"` in Bash) and MUST pass `-CI` / `--ci` forward so non-interactive builds never hang waiting on keypresses after installation.
2. **Loop Prevention:** Guard re-execution with an environment sentinel (`AGM_RUNNER_REEXEC=1`) so missing dependencies never cause infinite recursion.
3. **Standalone Installer (`local-install.{ps1,sh}`):** Installs language toolchains (`rustup`/`cargo`, `node`/`npm`, `go`, `python3`, `7z`/`aria2c`) using native OS package managers (`winget`, `choco`, `brew`, `apt-get`, `dnf`) with SHA-256 verification where binaries are fetched directly.

---

## 3. `--ci` Mode, Headless TTY Guard & Process Cleanup

### 3.1 Non-Interactive & Redirected Stdin Discipline

- When `--ci` / `-CI` is supplied, OR when stdin is non-interactive (`[Console]::IsInputRedirected` in PowerShell, `! [ -t 0 ]` in Bash):
  - Skip confirmation prompts, dev server background waits, and browser opens.
  - Execute `install` -> `lint` -> `build` -> `test` sequentially and exit immediately on the first non-zero return code.

### 3.2 PID Tree Traps & `Wait-PortFree`

When dev/service runners spawn background frontend or backend child processes:

- Register cleanup traps (`trap cleanup EXIT INT TERM` in Bash; `try { ... } finally { ... }` in PowerShell) before spawning the first child PID.
- On shutdown or failure, terminate all tracked PIDs and their child trees (`taskkill /T /F /PID` on Windows, negative PGID `kill -TERM -$pgid` -> `kill -KILL -$pgid` on POSIX).
- Call `Wait-PortFree` (`frontend.port`, `backend.port`) with bounded timeout polling so immediate subsequent test/runner launches never fail with `EADDRINUSE`.

---

## 4. Build Lockfile (`src-tauri/target/.agm-build.lock`)

Concurrent Cargo/Vite invocations corrupt incremental caches or thrash memory. Heavy compile steps acquire `src-tauri/target/.agm-build.lock`:

| Scenario | Behavior |
|---|---|
| No lockfile | Write `{ "pid": <self>, "started_at": <rfc3339>, "command": <cmd> }` and proceed; remove in `EXIT`/`finally` cleanup |
| Stale lockfile (PID dead) | Probe PID liveness (`kill -0` / `Get-Process -Id`); evict stale lock automatically with diagnostic log and acquire |
| Live lockfile (default) | Fail fast with actionable error showing holding PID and elapsed duration |
| Live lockfile + `--wait` | Poll until holding process exits or lockfile clears before acquiring |
| Live lockfile + `--force` | Break lock only when user explicitly overrides contention |

---

## 5. Dynamic CPU Scaling & Windows Priority Class

Before launching parallel builds (`cargo`, `ninja`, `go build`, `make`):

1. **Idle Sampling:** Query real host CPU idle percentage (`GetSystemTimes` kernel+user vs idle delta on Windows; `/proc/stat` delta on Linux).
2. **Dynamic Worker Allocation:**
   - `>= 70%` CPU idle -> full logical cores (`NCPU`).
   - `40%–70%` CPU idle -> half cores (`max(1, floor(NCPU / 2))`).
   - `< 40%` CPU idle -> conservative budget (`max(1, floor(NCPU / 4))`, capped at `2`).
3. **Priority Throttling (Windows):** Set compiler child priority to `BELOW_NORMAL_PRIORITY_CLASS` (`0x00004000`) so active GUI windows and user terminals remain responsive during heavy Rust link steps.

---

## 6. Linux `< 16 GB` RAM `--lowmem` Guard & `ram-watchdog.sh`

Heavy Rust/Tauri linkers (`rustc` + `ld`/`lld` + LTO) frequently trigger hard OS freezes on constrained Linux VMs with `< 16 GB` physical RAM.

### 6.1 Auto-Detection Threshold & Compiler Throttling

- On Linux hosts, read `MemTotal` from `/proc/meminfo` (converting kB to GB/MB; threshold constant `LINUX_LOW_RAM_THRESHOLD_GB = 16.0`, i.e., `16384 MB`).
- When Linux total RAM `< 16384 MB` OR caller passes `--lowmem`:
  - Cap Cargo/script concurrency: `workers = 1`.
  - Export memory-bounding compiler environment variables:
    - `MALLOC_ARENA_MAX=2`
    - `CARGO_INCREMENTAL=0`
    - `RUST_MIN_STACK=16777216`
    - `CARGO_PROFILE_RELEASE_CODEGEN_UNITS=256`
  - Compile workspace crates strictly sequentially (for example `agm-foundation` -> `agm-modules` -> `agm-proxy` -> `agm-shell`) instead of parallel workspace-wide link fan-out.
- **Unrestricted Hosts Invariant:** Windows hosts, macOS hosts, and Linux hosts with `>= 16 GB` RAM stay completely unthrottled by default (unless `--lowmem` is passed explicitly).

### 6.2 `scripts/ram-watchdog.sh` Safety Supervisor

During `--lowmem` Linux builds, launch `scripts/ram-watchdog.sh` alongside the build process group:

| Constant / Mechanism | Default Value | Action |
|---|---|---|
| `RAM_WATCHDOG_INTERVAL` | `5` seconds | Poll `/proc/meminfo` `MemAvailable` continuously |
| `RAM_WATCHDOG_MIN_MB` | `500` MB | Minimum safe free/available headroom floor |
| Graceful Breach Signal | `SIGTERM` + `10s` wait | Cleanly signal tracked build process group (`-$PGID`) to unwind without filesystem corruption |
| Forceful Breach Fallback | `SIGKILL` | Force-kill remaining build workers after `10s` if headroom stays below `500 MB`, avoiding full OS kernel OOM deadlock |

---

## 7. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-RUNNER-07-01` | `run.config.json` substitutes `{fePort}` / `{bePort}` cleanly across both `run.ps1` and `run.sh` | Config parser unit test with custom port flags |
| `AC-RUNNER-07-02` | Missing prerequisite triggers `gitmap aum install` / `local-install.{ps1,sh}` fallback and re-execs with verbatim `@args`/`"$@"` once (`AGM_RUNNER_REEXEC=1`) | Mock missing binary on PATH + verify second invocation args |
| `AC-RUNNER-07-03` | Redirected stdin or `--ci` disables interactive prompts and runs sequentially with fail-fast exit code | Pipe `< /dev/null` and assert zero prompt hangs |
| `AC-RUNNER-07-04` | `.agm-build.lock` evicts dead PIDs and honors `--wait` / `--force` for live PIDs | Write lockfile with fake dead PID + live sleep PID test |
| `AC-RUNNER-07-05` | Linux host `< 16384 MB` auto-enables `--lowmem` (`workers=1`, `MALLOC_ARENA_MAX=2`, `CARGO_INCREMENTAL=0`, sequential crates); `>= 16 GB` Linux, Windows, macOS stay unthrottled | Mock `/proc/meminfo` threshold boundary tests (`15900 MB` vs `16384 MB`) |
| `AC-RUNNER-07-06` | `ram-watchdog.sh` stops build process group (`SIGTERM`, `10s` grace, `SIGKILL`) when `MemAvailable < 500 MB` | Watchdog dry-run test against synthetic memory metric |
