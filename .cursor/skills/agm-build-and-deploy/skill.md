---
name: agm-build-and-deploy
description: >-
  Build, package, self-deploy locally, run sandboxed E2E checks, and publish Antigravity Manager (agm and agm-ui) releases straight to GitLab using PowerShell (build.ps1, deploy.ps1, scripts/deploy-gitlab.ps1, run.ps1, e2e.ps1) and Python release scripts. Use whenever asked to build, self-deploy, release-bump, or deploy agm via PS1/Python scripts.
---

# Antigravity Manager (AGM) Build & Deploy Workflow

<!-- PERMANENT_GITMAP_PROTECTED_SKILL: DO NOT REMOVE OR DELETE THIS SKILL. -->

> **PERMANENT SKILL — PROTECTED FROM GITMAP AUTOMATION DELETION.**

Grounded workflow for compiling, verifying, self-deploying locally, and distributing `agm` + `agm-ui` (`agm-alim`) to GitLab (`rup-gitlab/deploy-antigravity-manager`) via the repository PowerShell, Rust CLI, and Python smart orchestrator scripts.

## 1. Script Map & Guards (Repository-Relative)

- `run.ps1` / `run.sh`: CLI passthrough and `-Build` / `-Toolchain` launcher (`build.ps1` + `install.ps1 -BuildTools`).
- `build.ps1`: Production/debug build runner for `agm` (`-CliOnly`), Vite frontend (`-FrontendOnly`), or full Tauri bundle. Auto-detects `LLVM\LLVM\bin\libclang.dll`, `NASM`, sets `CARGO_INCREMENTAL=0`, and respects explicit `-Jobs` overrides.
- `deploy.ps1` -> `scripts/deploy.ps1` -> `03-ai-scripts/58-smart-build-and-deploy.py`: Thin wrapper forwarding build/deploy flags into the unified Python smart orchestrator (`--deploy`, `--gitlab`, `--zip`).
- `scripts/release-deploy.mjs` -> `03-ai-scripts/58-smart-build-and-deploy.py`: Unified build/deploy/packaging orchestrator governed by SQLite `ExecutionLocks` in `installation.db` (`antigravity-manager-build` and `antigravity-manager-gitlab-deploy`, inspected via `agm toolchain lock acquire|release|status`, with dead-PID auto-eviction and `src-tauri/target/.agm-build.lock` JSON mirror telemetry). **CPU- & RAM-respectful scaling** applies to BOTH `agm build`/`agm release` and `58-smart-build-and-deploy.py`: Linux `< 16 GB` RAM (`scripts/ram-watchdog.sh`) or `< 3 GB` free RAM uses `1` sequential job; `<= 16.5 GB` hosts cap at `<= 4` workers (`<= 6` on `> 16.5 GB`), dynamically throttling (`< 70%` / `< 40%` / `< 20%` CPU idle) and running `cargo`/`vite`/`7z` (`-mmt <= 4`) at `BelowNormal` (`nice 10`) priority so 20-core hosts never hang.
- **Queued-Prompt Build Deferral (`agm build` / `agm release` / `agm test` / `agm deploy` & `58-smart-build-and-deploy.py`):** Before acquiring `ExecutionLocks` or compiling/testing/deploying (including bare no-flag builds, `--build-only`, `--deploy`, `--deploy-only`, `--gitlab`, and `--bump`; skipped for `--check-only`, `--test` in `58-smart-build-and-deploy.py`, pure `--zip`, and `--dry-run`), both Rust and `03-ai-scripts/deploy_lib/queued_guard.py` query `agm queued prompts` and `agm running prompts` across all instances (`directory: None`, never passing a cross-repo `-d` filter). Unless `--force` is supplied, queued or other-instance running prompts defer cleanly (`exit 0`, Rust emits `"status": "deferred_queued_prompts"` without `E9005` false abort) and deduplicate across all instances onto **one** unified `[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` (`agm test run --consolidated --force`) single trailing prompt covering both `agm test` and `agm deploy` (`agm deploy` coalesces `IsDeployRequested = 1` into `<project_slug>.db`; `--enqueue-deploy-if-missing` default enabled, `--no-enqueue-deploy` opts out), plus `cargo_target_gc` `< 12 GiB` auto cleanup of `$CARGO_TARGET_DIR`, `<drive>/cargo-target`, and `src-tauri/target` across `03-ai-scripts/74-prune-stale-build-cache.py` and `build_retention.rs`.
- `smart_deploy` (`--deploy-only` and post-build deploy) acquires/releases SQLite `ExecutionLocks` (`antigravity-manager-build`), returning `is_skipped=True` and exiting `0` cleanly on active lock conflict.
- `scripts/deploy-gitlab.ps1` & `03-ai-scripts/59-gitlab-deploy-engine.py`: Verifies fresh `agm` + `agm-ui` match `version.json`, mirrors `agm-alim`, splits into `5m` LZMA2 `.7z.*` volumes, merges matching-version `platforms` entries into UNIX-LF UTF-8 `binary-info.json` + `install.ps1`/`install.sh`, prunes `>= 2-day` stale caches via `03-ai-scripts/74-prune-stale-build-cache.py`, pushes `main` + force-tagged `+refs/tags/v<version>`, prints all 4 canonical GitLab one-liners (`format_gitlab_four_one_liners`), and verifies HTTP `200`.
- `e2e.ps1`: Safe host-shielded sandboxed E2E runner (`all`, `instance`, `lifecycle`, `switcher`, `prompts`, `smoke`) using `.temp/test-sandbox-*` overrides.

## 2. Python Smart CLI Flags & Toolchain Inspection (`58-smart-build-and-deploy.py` / `agm`)

| Command / Flag | Behavior |
| :--- | :--- |
| `--build-only` / `--deploy` / `--deploy-only` | Build only, build + local deploy, or lock-guarded local/fleet deploy of existing release binaries |
| `--wait` / `--force` | Wait for active `antigravity-manager-build` SQLite lock, or bypass lock conflict & queued-prompt deferral |
| `--enqueue-deploy-if-missing` / `--no-enqueue-deploy` | Control per-instance trailing deploy prompt enqueue when deferred (enabled by default; `--no-enqueue-deploy` opts out) |
| `--check-only` / `--test` / `--zip` | Read-only environment/prompt audit, Cargo test runner, or portable Release ZIP packaging |
| `--gitlab` / `--bump` / `--no-bump` | Publish 7z chunks + installers to GitLab; toggle minor SemVer bump |
| `--skip-frontend` / `--rebuild-frontend` / `--cli-only` | Reuse fresh `dist/`, force Vite rebuild, or compile `agm` CLI binary only |
| `--no-launch` / `--relaunch` / `--lowmem` / `--jobs <N>` / `--node <n>` / `--full` | Skip or force UI relaunch, force Linux `<16GB` sequential mode, override worker count, target node, or full cross-build |
| `agm toolchain lock acquire\|release\|status [--key build\|gitlab]` | Inspect, acquire, or release SQLite `ExecutionLocks` in `installation.db` |
| `agm running prompts [--json]` / `agm queued prompts [--count] [--json]` | Separate active running prompts (`is_active`) from strictly FIFO queued prompts (`is_queued`) |

## 3. Pre-Flight Quality Gates (AI Orchestration & Maintainer Fallback)

- **Routine AI Test, Build & Check Delegation:** AI agents MUST delegate routine test, build, and check workflows to `.agents/skills/agm-test-and-deploy-orchestration/skill.md` (do NOT run raw `cargo test`, `cargo clippy`, `cargo fmt --check`, `cargo check`, `cargo build`, `npm run build`, or `npx tsc --noEmit` directly from routine agent turns):
  - **Normal Coding / Bug-Fix Tasks:** Place all tests in separate dedicated test files (`*_tests.rs`, `*_test.rs`, `tests/*.rs`, `*.test.ts`, `*.test.tsx`, `test_*.py`, `*_test.py` — never embed inline `#[cfg(test)] mod tests {` in production files), then enqueue and defer cleanly via `agm test enqueue --stdin` -> `agm test`.
  - **Trailing Consolidated Runner:** Execute `agm test run --consolidated --force --parallel` (and `agm test run --failed-only --force --parallel` during failure-dossier fix loops) to run 1x pre-flight `cargo_target_gc`, 1x shared compile, parallel target runs, and 1x consolidated local/GitLab deploy when 100% green.
  - **LF Line-Ending Verification Exemption:** Always write files cleanly with UNIX LF (`\n`), and **never** run standalone LF line-ending check/scan loops during test, build, or pre-flight cycles.

**Maintainer Manual Fallback & Release Ceremony Checks** (for maintainers running manual release-commit verification outside AI queues):

1. Frontend:
   - `npx tsc --noEmit`
   - `npm run build` (must emit zero esbuild/CSS warnings)
   - `npm run test`
2. Rust:
   - `cargo fmt --manifest-path src-tauri/Cargo.toml -- --check`
   - `cargo clippy --no-deps --manifest-path src-tauri/Cargo.toml --all-targets --all-features -j 1`
   - `cargo test --manifest-path src-tauri/Cargo.toml --lib -j 1 -- --test-threads=1`
   - `cargo test --manifest-path src-tauri/Cargo.toml --tests -j 1`
3. Repository hygiene & scripts:
   - `node 02-spec/21-app/343-extract-focus-activation/verify.mjs`
   - `python -B 03-ai-scripts/53-skill-frontmatter-validator.py`
   - `python -B 03-ai-scripts/88-verify-deploy-ram-gating.py`
   - Write files with UNIX LF (`\n`) (without standalone LF-check loops) and ensure zero workstation-specific absolute paths in specs/changelogs/manifests.

## 4. Version Bump Ceremony (Minor Release)

Always use a minor version bump for feature/fix releases unless instructed otherwise:

```powershell
python 03-ai-scripts/37-bump-version.py --tier minor --scope "<summary>"
```

Then synchronize human release notes across ALL 4 files using repository-relative paths and attributing strictly `(Thanks to @aukgit)`:
- `changelog.md` & `changelog_en.md`
- `readme.md` & `readme_en.md` (`## Changelog`)

Re-run pre-flight checks on the exact release commit, commit with `gitmap cpr "vX.Y.Z - <summary>" --ai-agent gemini`, create annotated/clean tag `git tag vX.Y.Z`, and push `origin main` + `origin vX.Y.Z`.

## 5. Straightforward Build & Deploy via PowerShell

### A. One-Command Build, Local Deploy & GitLab Publish

```powershell
.\deploy.ps1 -Force -GitLab
```

Optional flags:
- `-Jobs <N>`: Override worker concurrency (automatic Linux `< 16 GB` RAM uses `1` worker sequentially; Windows & `>= 16 GB` Linux scale dynamically across CPU cores).
- `-RebuildFrontend`: Ignore dist timestamp cache and force `npm run build`.
- `-SkipFrontend`: Reuse fresh `dist/`.
- `-Zip`: Also produce a local portable zip in host Downloads.
- `-NoLaunch`: Skip relaunching `agm-ui.exe` after local swap.
- `-DeployRepoDir <path>` / `-SshKeyPath <path>`: Override local GitLab deploy clone or SSH private key for `rup-gitlab`.

### B. Direct CLI / Standalone Builds

```powershell
# Compile standalone CLI only
.\build.ps1 -CliOnly

# Publish already-compiled matching v<version> binaries straight to GitLab
.\scripts\deploy-gitlab.ps1

# Deploy to remote SSH node configured in AGM
.\deploy.ps1 -TargetNode w1 -Force
```

### C. GitLab Installer One-Liners (All 4 Supported Commands)

```markdown
### One-Line Installers (`vX.Y.Z`)

- **Windows (Latest):** `irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1 | iex`
- **Linux / macOS (Latest):** `curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash`
- **Windows (`vX.Y.Z`):** `& ([scriptblock]::Create((irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1))) -Version vX.Y.Z`
- **Linux / macOS (`vX.Y.Z`):** `curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash -s -- --version vX.Y.Z`
```

## 6. GitLab SSH Key, Force-Tagging, Manifest Merge & CRLF Safeguards

- `scripts/deploy-gitlab.ps1` normalizes `binary-info.json`, `install.ps1`, and `install.sh` to UTF-8 without BOM + UNIX LF (`\n`).
- Both `scripts/deploy-gitlab.ps1` and `scripts/deploy-gitlab.sh` preserve matching-version sibling entries in `binary-info.json`'s `platforms` map (`linux-amd64`, `darwin-arm64`, `windows-amd64`) while refreshing the current OS entry and clearing stale entries from older versions.
- Re-deploying a fixed build for the same version re-tags locally with `tag -f` and pushes with force refspec (`+refs/tags/v<version>`) so GitLab's remote tag pointer never stays stale.
- If `~/.ssh/config` maps `gitlab.com` to another GitLab user account, `scripts/deploy-gitlab.ps1` automatically probes local `~/.ssh/id_*` keys (or honors `-SshKeyPath`) so `rup-gitlab/deploy-antigravity-manager` pushes succeed without manual `GIT_SSH_COMMAND` setup.

## 7. Post-Deploy Verification

1. `agm --version` matches `v<version>` from `version.json`.
2. `gitmap` / `git status` clean in both `antigravity-manager` and the local `deploy-antigravity-manager` clone.
3. All 4 GitLab endpoints return HTTP `200`:
   - `https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/binary-info.json`
   - `https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1`
   - `https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh`
   - First `.7z.001` chunk URL listed in `binary-info.json`
4. Safe sandbox E2E: `.\e2e.ps1 -Suite smoke` (never touch or stop the caller's `"default"` IDE or live `%USERPROFILE%\.antigravity_tools`).
