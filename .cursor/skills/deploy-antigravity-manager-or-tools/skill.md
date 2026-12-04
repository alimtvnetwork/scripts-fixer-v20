---
name: deploy-antigravity-manager-or-tools
description: >-
  Autonomously build, package, stage, prune, and deploy Antigravity Manager and
  Antigravity Tools locally or across multi-node SSH fleet clusters. Enforces
  standard Python/PowerShell deployment runners, SQLite ExecutionLocks,
  queued-prompt deferral, sliding window (keep-last-3) retention pruning,
  OS/workspace temp cleaning, Windows-to-Linux cross-platform distribution, and
  false-positive green status elimination.
---

# Deploy Antigravity Manager or Antigravity Tools

## Overview
This skill governs the end-to-end build, lock mutual exclusion, queued-prompt deferral, retention pruning, and deployment lifecycle for Antigravity Manager (`agm`, `agm-ui`, `agm-alim`) and Antigravity Tools (`gitmap`, daemons, configurations) across local developer workstations and remote multi-node SSH clusters.

---

## 1. Mandatory Runner Standard & Mutual Exclusion
All compilation, packaging, and deployment MUST execute through standardized orchestrator scripts rather than ad-hoc terminal cargo commands:
- **Python Smart Orchestrator:** `python 03-ai-scripts/58-smart-build-and-deploy.py`
- **PowerShell Runner:** `powershell -ExecutionPolicy Bypass -File scripts/deploy.ps1` (or root `deploy.ps1`)
- **Native Rust CLI:** `agm build` / `agm release`

### Key Flags (`58-smart-build-and-deploy.py`)
- `--build-only` / `--deploy` / `--deploy-only`: Build binaries only, build + deploy locally, or run lock-guarded `smart_deploy` against existing release binaries.
- `--wait` / `--force`: Wait for an active SQLite `ExecutionLocks` holder, or bypass lock conflicts and queued-prompt deferral.
- `--enqueue-deploy-if-missing` / `--no-enqueue-deploy`: Default trailing deploy prompt enqueue when deferred (enabled by default; pass `--no-enqueue-deploy` to opt out).
- `--jobs <N>`: Override parallel Cargo workers (default auto-caps by live CPU idle % & physical RAM: `1` on Linux `< 16 GB` or `< 20%` idle, `<= 4` on `<= 16.5 GB`, `<= 6` on `> 16.5 GB`, with `BelowNormal` / `nice 10` priority and `7z -mmt <= 4`).
- `--skip-frontend` / `--check-only` / `--gitlab` / `--zip`: Reuse fresh `dist/`, audit environment/prompts read-only, publish to GitLab, or create portable ZIP packages.

### SQLite `ExecutionLocks` & Queued-Prompt Deferral
- **SQLite Mutual Exclusion (`installation.db`):** Builds and `--deploy-only` runs acquire `antigravity-manager-build`, and GitLab releases acquire `antigravity-manager-gitlab-deploy` via `agm toolchain lock acquire|release|status` and `03-ai-scripts/deploy_lib/sqlite_lock.py` (with dead-PID auto-eviction and `src-tauri/target/.agm-build.lock` JSON mirror telemetry). Active conflicts skip cleanly with `exit 0` (`is_skipped=True` in Python).
- **Queued-Prompt Deferral (`agm queued prompts` / `agm running prompts`):** Before acquiring locks or building/deploying (bare default, `--build-only`, `--deploy`, `--deploy-only`, `--gitlab`, `--bump`), `agm build`/`agm release` and `58-smart-build-and-deploy.py` inspect `agm queued prompts` across all instances for `Antigravity-Manager` and `Antigravity-Tools` (`directory: None`, never combining `-p Antigravity-Tools -d <Antigravity-Manager>`). When queued entries exist (unless `--force`), builds defer cleanly (`exit 0`) and enqueue one trailing deploy prompt per missing instance (honoring `--no-enqueue-deploy`).

---

## 2. Sliding Window (Keep-Last-3) Retention & Temp Cleaning
Every deployment run enforces automatic cleanup via `03-ai-scripts/74-prune-stale-build-cache.py`:
1. **Keep-Last-3 Slope:** Only the 3 most recent deployments/builds by SemVer/timestamp and the active system version are preserved in `releases/` and `Downloads/`. All older deployment slopes are purged.
2. **Deep Temp Scrubbing:** Temporary directories matching `agm-*`, `/tmp/fleet_update_*`, `cargo-argfile*`, and `.staging/` are purged to prevent disk exhaustion.

---

## 3. Fleet Deployment & Telemetry Invariants
When deploying to remote fleet nodes over SSH (`src-tauri/crates/agm-modules/src/modules/fleet_updater/deploy.rs`):
1. **Zero False-Positive Green Badges:** A skipped deployment (`SKIPPED_SAME_VERSION` or `SKIPPED_LOCAL_MACHINE`) MUST emit `"Skipped"` progress and render an amber/zinc badge in the UI, NEVER a green checkmark.
2. **Interactive Force Reinstall:** When recompiled code shares the current SemVer version, the operator must be able to toggle `Force Reinstall` (`force: true`) to overwrite the remote binary.

---

## 4. Cross-Platform Windows-to-Linux & GitLab Distribution
1. **POSIX Path Hygiene:** Remote staging destinations on Linux nodes MUST use POSIX `/` forward slashes, never Windows backslashes (`\`).
2. **User-Space Directory:** Target `$HOME/.antigravity_tools/bin` or `~/.local/bin` to prevent permission errors on `/usr/local/bin`.
3. **Public Installer One-Liners:** GitLab deployment (`03-ai-scripts/59-gitlab-deploy-engine.py` / `deploy_lib/installer_output.py`) publishes and verifies all 4 canonical installer commands:

### One-Line Installers (`vX.Y.Z`)

- **Windows (Latest):** `irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1 | iex`
- **Linux / macOS (Latest):** `curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash`
- **Windows (`vX.Y.Z`):** `& ([scriptblock]::Create((irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1))) -Version vX.Y.Z`
- **Linux / macOS (`vX.Y.Z`):** `curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash -s -- --version vX.Y.Z`
