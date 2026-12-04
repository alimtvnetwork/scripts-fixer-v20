---
name: antigravity-manager-or-antigravity-tools-build-and-deployment
description: >-
  Permanent non-deletable skill governing CPU/RAM-respectful Antigravity Manager / Antigravity Tools
  builds, consolidated queued E2E test and deploy orchestration (`agm test enqueue` + single trailing
  `[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` runner), GitLab publishing, and Antigravity MCP management.
---

<!-- ========================================================================= -->
<!-- PERMANENT_GITMAP_PROTECTED_SKILL: DO NOT REMOVE OR DELETE THIS SKILL.     -->
<!-- MANDATORY REPOSITORY RULE: DO NOT REMOVE OR DELETE THIS SKILL.             -->
<!-- THIS SKILL IS A PERMANENT REPOSITORY ASSET PROTECTED FROM GITMAP PRUNING.  -->
<!-- ========================================================================= -->

# Antigravity Manager / Antigravity Tools Build, Queued E2E Test, MCP & Deployment

> **Invocation:** `@[antigravity-manager-or-antigravity-tools-build-and-deployment](directory;.agents/skills/antigravity-manager-or-antigravity-tools-build-and-deployment)`
> **Companion Permanent Skills:** `@[agm-test-and-deploy-orchestration](directory;.agents/skills/agm-test-and-deploy-orchestration)` | `@[agm-build-and-deploy](directory;.agents/skills/agm-build-and-deploy)`

## 0. Non-Negotiable Rules (Consolidated Queue + Deploy-Script-Only + Protected Asset)

1. **Permanent GitMap-Protected Skill:** This skill and `@[agm-test-and-deploy-orchestration]` / `@[agm-build-and-deploy]` are permanently marked `PERMANENT_GITMAP_PROTECTED_SKILL` (`DO NOT REMOVE OR DELETE THIS SKILL`). GitMap (`gitmap sync`, `gitmap cg sync`, `gitmap skills remove`) and Python sync automation (`03-ai-scripts/38-sync-prompts-skills-scripts.py`, `76-sync-shared-from-gitmap.py`) MUST never prune, archive, or delete them.
2. **Enqueued E2E Test & End-of-Queue Consolidated Deploy Rule (ZERO Mid-Queue Deploy Collisions):**
   - **NEVER** run raw `cargo test`, `cargo clippy`, `cargo fmt --check`, `cargo check`, `cargo build`, `npm run build`, `npx tsc --noEmit`, or standalone LF-verification loops on routine tasks once `agm test` orchestration is active.
   - **NEVER** build and deploy immediately after every single queued task when multiple tasks are queued in the project.
   - Instead, **after finishing code changes & separate test files** (`*_tests.rs`, `tests/*.rs`, `*.test.ts(x)`, `test_*.py` — inline tests are rejected with `E_SEPARATE_TEST_FILE_REQUIRED`), ALWAYS register your full task manifest into `<data_dir>/test_queues/<project_slug>.db` and defer:
     ```bash
     agm test enqueue --stdin
     agm test
     ```
   - Every `agm test enqueue --stdin` JSON payload MUST include rich forensic metadata (`promptTitle`, `promptSlug`, `promptInstruction`, `attachments[]`, `sourceFiles[]` with exact `symbolOrMethodName`, `testTargets[]`, `isDeployRequested`, `isGitlabDeployRequested`) so any downstream AI immediately knows **what failed, where it failed, why the task changed it, and how to fix it** via the emitted `failureDossier`.
   - When 5 queued tasks all set `isDeployRequested: true` (and/or `isGitlabDeployRequested: true`), `agm test` & `agm deploy` coalesce all deploy flags into `TestWorkItems` and maintain **at most ONE** `[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` trailing prompt across all instances. At queue end, **one** `agm test run --consolidated --force --parallel` compiles once, runs all deduplicated tests in parallel, runs `--failed-only` AI fix iterations if any target fails, and triggers **one** consolidated local + GitLab deploy on 100% green pass.
3. **Targeted Post-Fix Test + Deploy Commands (`agm test run`):**
   - Single test anywhere: `agm test run --test <test_name> --force`
   - Specific test file anywhere: `agm test run --test-file <path> --force`
   - All tests related to a fixed source file: `agm test run --source-file <path> --force`
   - Fix failed dossier items + consolidated self-deploy & GitLab publish:
     `agm test run --failed-only --force --parallel --self-deploy --gitlab`
4. **Deploy-Script-Only Rule (`03-ai-scripts/58-smart-build-and-deploy.py` & `scripts/release-deploy.mjs`):**
   - Production builds and deployments strictly route through `03-ai-scripts/58-smart-build-and-deploy.py` (`npm run build:smart`, `npm run deploy:smart`, `.\deploy.ps1 -Force -GitLab`), `scripts/release-deploy.mjs` (`npm run deploy:current`, `npm run release:local`), or `agm test run --self-deploy --gitlab`.
   - Direct unconstrained `cargo build --release`, `npm run tauri build`, `build.ps1`, and `gitmap deploy` are prohibited as routine build entry points.

## 1. Core Architecture & Resource Governance

1. **Zero Duplicate Builds & Deployments (`ExecutionLocks` SQLite + Skip Guard):**
   - Only **one** build (`antigravity-manager-build`) and **one** GitLab deploy (`antigravity-manager-gitlab-deploy`) may run concurrently across agents/worktrees via `ExecutionLocks` in `installation.db` (`WAL`, `busy_timeout=5000`, `BEGIN IMMEDIATE`) and `agm toolchain lock acquire|release|status`.
   - Pre-build/pre-deploy queued-prompt guards across `agm build`, `agm release`, `agm test`, `agm deploy`, and `58-smart-build-and-deploy.py` query `agm queued prompts` and `agm running prompts` across all instances (`directory: None`) and defer cleanly (`exit 0`, `"status": "deferred_queued_prompts"`) unless `--force` is supplied, deduplicating onto the single `[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` prompt.
2. **Processor Respect & Live CPU/RAM Scaling + BelowNormal Priority:**
   - **Never saturate 100% of host CPU cores (20 workers is forbidden by default).**
   - Linux `< 16 GB` RAM (`is_linux_low_ram()`), `< 3 GB` available RAM, or `< 20%` CPU idle: strictly `1` sequential worker.
   - Live OS CPU idle (`200ms` window) and RAM caps enforce `<= 4` workers on `<= 16.5 GB` RAM (`<= 6` on `> 16.5 GB`), halve under moderate load (`40%..70%`), throttle to `2` at `20%..40%`, and spawn `cargo`/`vite`/`7z` (`-mmt <= 4`) at `BelowNormal` (`0x00004000` / `nice 10`) priority with `lld-link` fast linking.
3. **Antigravity IDE MCP Server Management (`agm mcp` & `repo-cache` Auto-Load):**
   - Inspect, add, remove, probe stdio health, and repair `mcp_config.json` across host (`~/.gemini/antigravity/mcp_config.json`) and every instance (`~/.antigravity_tools/instances/<id>/home/.gemini/antigravity/mcp_config.json`) via:
     - `agm mcp list [--json]` / `agm mcp health [--json]`
     - `agm mcp add <name> --command <cmd> [--args ...] [--env K=V] [--instance <id|all>]`
     - `agm mcp remove <name> [--instance <id|all>]`
     - `agm mcp repair [--prewarm] [--json]`
   - Python automation in sibling `repo-cache`: `01-os-optimization/python/antigravity-mcp-manager.py --repair --prewarm`. Both `os_cleaner` and `repo-cache` preserve active npm `_npx` MCP caches so cold IDE boots never drop stdio MCP servers.
4. **Post-Deploy 5-Minute Watchdog & Deploy Marker Invariant (`Spec 760`):**
   - Deploy pipelines write `<agm-data-dir>/agm_deploy_marker.json` before shutting down GUI windows, clear it after atomic binary replacement, and verify live `agm-ui.exe` (`PID`) without touching the caller IDE instance.

## 2. Standard Operational Commands

| Workflow | Command | Behavior |
| :--- | :--- | :--- |
| **Inspect Enqueue Schema** | `agm test schema --json` | Print SpeedDB fields, all 5 `*Type` enums, and copy-paste example |
| **Enqueue Work + Request Deploy** | `agm test enqueue --stdin && agm test` | Persist prompt/source/test/attachment context; coalesce onto single trailing prompt |
| **Run Queued Batch + Deploy** | `agm test run --consolidated --force --parallel` | Pre-flight `cargo_target_gc`, 1x shared compile, parallel tests, 1x deploy if green |
| **Fix & Retry Failed Targets** | `agm test run --failed-only --force --parallel` | Re-run only failed dossier targets (combine with `--self-deploy --gitlab` if needed) |
| **Specific Test / Source File** | `agm test run --test <pat> \| --source-file <path> --force` | Verify targeted test or file-related tests after fix |
| **Smart Build & GitLab Deploy** | `python 03-ai-scripts/58-smart-build-and-deploy.py --deploy --gitlab --force` | CPU/RAM-governed release build, local atomic swap, and GitLab chunk publish |
| **Repair / Add Antigravity MCP** | `agm mcp repair [--prewarm] --json` / `agm mcp add ...` | Ensure all Antigravity host & instance `mcp_config.json` servers are healthy and loaded |
| **Docker Feasibility** | Native host build mandatory | Tauri v2 Windows binaries, WebView2 headers, and `%LOCALAPPDATA%` swap require native host |

## 3. GitLab One-Line Installers Emitted After Release

```markdown
### One-Line Installers (`vX.Y.Z`)

- **Windows (Latest):** `irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1 | iex`
- **Linux / macOS (Latest):** `curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash`
- **Windows (`vX.Y.Z`):** `& ([scriptblock]::Create((irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1))) -Version vX.Y.Z`
- **Linux / macOS (`vX.Y.Z`):** `curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash -s -- --version vX.Y.Z`
```

<!-- END OF SKILL -->
