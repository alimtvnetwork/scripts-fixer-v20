# Strictly Avoid: Shell Execution, OS & Build Workflows

> Shell safety, filesystem isolation, build discipline, and test isolation.

---

## Un-namespaced OS Temp Writes & Un-cleaned Builds — TOTAL BAN

🔴 **NEVER write loose build artifacts or temporary test files directly to the root of the OS/user temp directory (`os.TempDir()`, `tempfile.gettempdir()`, `$env:TEMP`, `$TMPDIR`).**

All operations targeting OS/user temp must strictly write inside a repository-named directory: `<temp_dir>/gitmap/<subfolder>/` (e.g. `build/`, `test/`, `purge/`, `downloads/`).

🔴 **NEVER execute a build without clearing previous build artifacts first.**
Before any build command runs, the build output directory must be purged of stale artifacts to respect disk storage, prevent accumulation of orphaned binaries, and guarantee clean storage reuse.

---

---

## Noisy Passing Quality Gate Output in CI Runners — TOTAL BAN

🔴 **NEVER flood developer terminals with stdout/stderr logs from passing quality gates in local CI test runners.**

Forbidden:
- ❌ Dumping passing command outputs to the console when all gates succeed.
- ❌ Interleaving asynchronous stdout streams from parallel workers across terminal lines.

Allowed work:
- ✅ Real-time single-line status ticker for completion progress (`[ 1/21] ✅ [PASS] <Gate> (<duration>s)`).
- ✅ Selective log suppression: print stdout/stderr ONLY for gates that exit with a non-zero status code or timeout.
- ✅ Full verbose logs emitted ONLY when the user explicitly passes the `--all` (`-a`) flag.

---

---

## Bare Platform-Specific `open` in Macro Steps Without Cross-Platform Shims — TOTAL BAN

🔴 **NEVER execute raw platform-specific commands like `open` in macro runners without cross-platform shimming or OS-aware dispatching.**

Forbidden:
- ❌ Assuming `open` is a universal shell executable across Windows and Linux.
- ❌ Spawning unshimmed `open <target>` on Windows where `open` does not exist, causing exit status 1 failures (`E9000:EXECUTION`).

Allowed work:
- ✅ Provide internal shimming in the macro execution engine: translate `open` on Windows to `explorer.exe`, `cmd.exe /c start ""`, or `rundll32 url.dll,FileProtocolHandler`, and on Linux to `xdg-open`.
- ✅ Delegate URL/browser operations to GitMap's built-in commands (`gitmap open`, `gitmap chrome open`).

---

---

## Executing Git Command Chains via Shell String Concatenation (`cmd /c`) on Windows — TOTAL BAN

🔴 **NEVER execute composite Git command chains using shell string concatenation (`cmd /c`, `sh -c`) without structured argument isolation.**

Forbidden:
- ❌ Running `exec.Command("cmd", "/c", "git -C <path> commit -m \"...\"")`. Windows `cmd.exe` strips or mishandles double quotes around commit messages, causing Git to mistake message words for file pathspecs (`error: pathspec '<word>' did not match any file(s) known to git`).
- ❌ Relying on shell quote-escaping for compound operations (`&&`, `;`) containing dynamic commit messages or file paths with spaces.
- ❌ Compiling only `bin/gitmap.exe` while neglecting `<LOCALAPPDATA>/gitmap-cli/gitmap.exe` and root `gitmap.exe`, causing user terminals to invoke stale binaries through PowerShell wrappers.

Allowed work:
- ✅ Execute discrete command steps natively via `RemediationStep{Name: "git", Args: []string{"-C", repoPath, "commit", "-m", msg}}` with `exec.Command(step.Name, step.Args...)`.
- ✅ Synthesize structured steps dynamically when recipes are loaded from legacy serializations missing `steps`.
- ✅ Synchronize all 4 Gitmap execution paths upon compilation (`bin/gitmap.exe`, root `gitmap.exe`, `AppData\Local\gitmap-cli\gitmap.exe`, and `AppData\Local\gitmap\gitmap.exe`).

---

---

## Running Tests Without Owner Explicit Command — TOTAL BAN

🔴 **NEVER run unit tests, test suites, or CI test jobs (`go test`, `pytest`, `npm test`, or test jobs in CI runners) during standard development tasks or prompt execution unless explicitly commanded by the repository owner.**

Forbidden:
- ❌ Executing `go test`, `pytest`, `npm test`, or `cargo test` during standard development tasks, prompt executions, coding guideline fixes, or refactoring loops.
- ❌ Running `python 03-ai-scripts/06-cicd-local-runner.py` without `--no-tests` during standard development; always pass `--no-tests`.
- ❌ Adding automatic test execution steps to non-release workflows or prompts.

Allowed work:
- ✅ Run tests when the repository owner explicitly requests it in their prompt (e.g., "run tests", "execute unit tests", "fix failing tests").
- ✅ **ALL CI/CD Fix Workflows (`ci-cd-fix`, `16-ci-cd/*`):** MUST run all unit test suites, integration tests, linters, and quality gates properly (`python 03-ai-scripts/06-cicd-local-runner.py`) to diagnose, surface, and repair pipeline failures. Skipping tests with `--no-tests` in CI/CD fix tasks is strictly prohibited.
- ✅ **ALL Release Workflows (`release-management`, `release-orchestrator`, `01`, `03`, `07`, `16-ci-cd/04`):** MUST run all unit test suites (`--run-tests`) and verify 100% green passing before cutting any release.
- ✅ Always use `--no-tests` (or `--skip-tests`) when running standard routine development quality gate checks (`06-cicd-local-runner.py`) unless running CI/CD fixes, release ceremonies, or explicitly instructed by the owner.

**Why:** Unit test suites can be slow, resource-heavy, and disruptive during rapid iterative development loops. Running tests without explicit owner authorization wastes resources. Quality gates in standard turns focus on static analysis, linting, and structural integrity.

---

---

## Test Inventory & Atomic Recent File Changes Locking Mandate

🔴 **NEVER record or modify recent file change logs without cross-platform atomic file locking, and NEVER bypass `.ai-memory/test-inventory.json`.**

Forbidden:
- ❌ Writing directly to `.ai-memory/temp/recent-file-changes.json` without acquiring `.ai-memory/temp/recent-file-changes.lock`.
- ❌ Failing to release the lock or failing to handle stale locks properly.
- ❌ Guessing or manually hard-coding test file relationships without checking `.ai-memory/test-inventory.json`.

Allowed work:
- ✅ Use `python 03-ai-scripts/33-test-inventory-generator.py --record <relative-path>...` to atomically record modified files and resolve associated tests.
- ✅ Maintain and synchronize `.ai-memory/test-inventory.json` when adding, moving, or deleting test files by running `python 03-ai-scripts/33-test-inventory-generator.py`.
- ✅ Ensure all recorded paths are distinct, lowercase, and strictly relative to the repository root.

**Why:** Concurrent multi-agent orchestration and asynchronous script runs will corrupt `recent-file-changes.json` if writes are uncoordinated. Centralized test inventory mapping guarantees reproducible test discovery when an authorized release or targeted test fix is executed.

---

---

## Running Full CI/CD Runner During Routine Development or Coding Guideline Turns — TOTAL BAN

🔴 **NEVER run `python 03-ai-scripts/06-cicd-local-runner.py` during routine development tasks, coding guideline fixes (`15-cg-execute/*`), micro-loops, or sub-agent turns.**

Forbidden:
- ❌ Running `python 03-ai-scripts/06-cicd-local-runner.py` (with or without `--no-tests`) during routine task execution loops, coding standard audits, single-file refactoring, or micro-batches.
- ❌ Re-running the heavy 28-38 gate pipeline repeatedly for routine edits, wasting minutes across unrelated files and packages.
- ❌ Using the full pipeline runner to verify a single guideline edit (e.g. nested-if or boolean condition) when a targeted linter is available.

Allowed work:
- ✅ Run targeted file-level linters/autofixers directly on the modified file(s) (e.g., `python linter-scripts/check-nested-ifs.py <file>`, `python 03-ai-scripts/08-naming-autofixer.py <file>`, `python linter-scripts/check-boolean-guidelines.py <file>`).
- ✅ **Owner Explicit Command:** Run the runner if and only if the repository owner explicitly requests running the pipeline.
- ✅ **CI/CD Fix Tasks (`ci-cd-fix`, `16-ci-cd/*`):** May run `python 03-ai-scripts/06-cicd-local-runner.py` because the primary goal of those tasks is specifically repairing CI/CD infrastructure.
- ✅ **Release Ceremonies (`release-orchestrator`, `01`, `03`, `07`, `16-ci-cd/04`):** Run `python 03-ai-scripts/06-cicd-local-runner.py --run-tests` as the mandatory final pre-release gate before cutting a release.

**Why:** The local CI/CD runner runs up to 38 segments (linters, cross-OS compilation, snapshot builds, web builds) across the entire codebase. Executing this massive suite on every micro-turn or coding guideline edit causes immense latency, hits unrelated files, and wastes substantial developer and compute time.

---

---

## Running Builds During Routine Guideline Turns — TOTAL BAN

🔴 **NEVER run full builds (`npm run build`, `go build ./...`) or packaging suites during routine coding guideline turns unless explicitly commanded by the repository owner.**

Forbidden:
- ❌ Running `npm run build` or `go build` during routine styling, naming, or guideline verification turns.
- ❌ Triggering expensive bundle transforms and minifications on routine audits.

Allowed work:
- ✅ Run targeted linters (`check-newline-styling.py`, `check-boolean-guidelines.py`, etc.) for fast validation.
- ✅ Run builds ONLY when explicitly requested or at the final release stage (`01-prompts/16-ci-cd/04-ci-cd-fix-with-release.md`).

**Why:** Running heavy frontend and backend builds repeatedly slows down feedback loops and consumes significant CPU/IO resources.

---

---

## Stale gitmap/scripts/ or gitmap/data/ Paths — TOTAL BAN

🔴 **NEVER reference legacy gitmap/scripts/, gitmap/data/, or gitmap/constants/ in workflows, installers, or Go constants.**

Forbidden:
- ❌ Referencing `gitmap/scripts/install.ps1` or `gitmap/scripts/install.sh` in `.github/workflows/` or documentation.
- ❌ Hardcoding raw GitHub seed URLs pointing to `gitmap/data/` (e.g. `raw.githubusercontent.com/.../main/gitmap/data/...`).
- ❌ Hardcoding `gitmap/constants/` or legacy package paths in Go code.

Allowed work:
- ✅ Use canonical `cli/scripts/install.ps1`, `cli/scripts/install.sh`, and `cli/data/`.
- ✅ Include local relative fallbacks (`data/`, `cli/data/`, `../data/`) in installers before attempting remote network downloads.

**Why:** Legacy path references cause silent remote 404s and CI installer dry-run / smoke failures during release validation.

---

---

## Piping Commands to Select-String / Grep & Running `--help` Discovery — TOTAL BAN

🔴 **NEVER run `gitmap --help | Select-String "..."`, `gitmap <cmd> --help | grep "..."`, or pipe commands to `Select-String`, `grep`, or `findstr`.**

Forbidden:
- ❌ Running `gitmap --help | Select-String "..."` or `<cmd> --help | grep "..."` to discover flags or subcommands.
- ❌ Using PowerShell `Select-String`, `Get-ChildItem -Recurse`, `git grep`, `grep`, or `findstr` across the repository.
- ❌ Running `--help` to check whether a command exists. Rule R4 states: verify commands with a harmless call (`gitmap lf readme.md`), not `--help`.

Allowed work:
- ✅ Use GitMap high-speed streaming live search: `gitmap aum search "<pattern>" [dir] [-e <.ext>] [-r] [-i]`.
- ✅ Use indexed symbol search: `gitmap search "<query>"`.
- ✅ Use fast file finding: `gitmap find "<pattern>" [-ext <ext>]` or `gitmap lf [path]`.
- ✅ Inspect CLI command routing directly in Go code (`cli/cmd/rootcore.go`, `cli/cmd/`).

**Why:** User explicitly flagged `Ran gitmap --help | Select-String "cpb"` with "make sure we have remedy for this". Running generic shell search pipelines and piping `--help` violates GitMap high-speed primacy, wastes execution turn budget, and violates Rule R4.

---

---

## Non-Idempotent Windows PowerShell Removal in Macro Steps & Stale User-Profile Binaries — TOTAL BAN

🔴 **NEVER permit macro execution on Windows PowerShell to invoke raw, unshimmed removal commands (`rm`, `rmdir`, `del`, `Remove-Item`, `erase`) that abort terminatingly with `ItemNotFoundException` (`exit status 1`) when encountering absent targets, and NEVER deploy or update `gitmap.exe` to only a single system path while neglecting user-specific installation targets (`<USERPROFILE>/AppData/Local/gitmap/gitmap.exe` and `AppData/Local/gitmap-cli/gitmap.exe`).**

Forbidden:
- ❌ Allowing macro execution engines to dispatch raw `rm <target>` directly to Windows PowerShell without platform adaptation shims.
- ❌ Relying on PowerShell's default `rm` alias (`Remove-Item`) without idempotent existence guards (`Test-Path`), which triggers `ItemNotFoundException` whenever the target file or directory is already absent.
- ❌ Compiling or installing `gitmap.exe` exclusively to `%LOCALAPPDATA%/gitmap-cli/gitmap.exe` (`Administrator`) while leaving stale binaries in other active user profiles (`<USERPROFILE-2>/AppData/Local/gitmap/gitmap.exe` and `<USERPROFILE-2>/AppData/Local/gitmap-cli/gitmap.exe`).
- ❌ Leaving user shell sessions invoking legacy binaries that lack recent platform adaptation and safe removal enhancements.

Allowed work:
- ✅ Always route macro execution through `macro.AdaptCommandForPlatform(cmdText)` (`cli/macro/safe_rm.go`), dynamically transforming Windows removal commands into safe, idempotent PowerShell loops with `Test-Path`.
- ✅ Use native `gitmap safe-rm <path...> [--force]` (alias `gitmap rm-safe`), which guarantees exit code 0 when targets are already absent.
- ✅ Synchronize all 4 active binary targets upon compilation or deployment:
  1. `./gitmap.exe` and `./bin/gitmap.exe`
  2. `%LOCALAPPDATA%\gitmap-cli\gitmap.exe` (`%USERPROFILE%\AppData\Local\gitmap-cli\gitmap.exe`)
  3. `<USERPROFILE-2>/AppData/Local/gitmap-cli/gitmap.exe`
  4. `<USERPROFILE-2>/AppData/Local/gitmap/gitmap.exe`
- ✅ Ensure `gitmap macro edit` records intended commands reliably and persists updated steps without dropping configuration.

**Why:** Executing `gitmap alim1` failed with `exit status 1` (`ItemNotFoundException` from `Remove-Item`) because user `Alim` was running a stale runtime binary (`v6.442.0` at `<USERPROFILE-2>/AppData/Local/gitmap/gitmap.exe`) that preceded the introduction of `safe-rm` and `AdaptCommandForPlatform` platform adaptation shims. Synchronizing all active binary paths and enforcing platform-adaptive removal prevents runtime regressions.

---

---

## Direct Cargo Build in Antigravity Manager (AGM) / Antigravity Tools — TOTAL BAN

🔴 **NEVER execute direct, unthrottled `cargo build`, `cargo check`, or raw Rust compiler invocations in Antigravity Manager (`src-tauri/`) or Antigravity Tools.**

Forbidden:
- ❌ Running `cargo build`, `cargo build --release`, `cargo check`, or raw `cargo` commands directly inside `src-tauri/` or `Antigravity-Manager`.
- ❌ Spawning unthrottled Cargo jobs that consume 100% of logical CPU cores (`runtime.NumCPU() = 20`) without sampling CPU idle rates.
- ❌ Building Antigravity Manager concurrently without verifying the cross-process build lock (`.agm-build.lock` / `.cargo-build.lock`).
- ❌ Bypassing the smart build orchestrator (`03-ai-scripts/58-smart-build-and-deploy.py` or `gitmap cargo`) with raw compiler commands.

Allowed work:
- ✅ Use the smart build orchestrator: `python 03-ai-scripts/58-smart-build-and-deploy.py --build` (or `--deploy` / `--test`).
- ✅ Use `gitmap cargo build` with dynamic CPU load sensing (<1ms `GetSystemTimes`), physical RAM guards (`ram_gb / 2.0`), mutual exclusion locks (`.agm-build.lock`), and LLVM fast linking (`rust-lld` / `lld-link`).
- ✅ If an active build is already running, respect the skip notice:
  *"Antigravity Manager / Tools is already building. You don't have to build. If you have put the code, so relax, the code will come back."*

**Why:** Direct, unthrottled `cargo build` in AGM spawns worker threads equal to maximum logical cores (20 workers) with ~2GB RAM consumption per worker, completely saturating the CPU and memory, freezing the host Windows machine, lagging the desktop UI, crashing running IDE windows, and causing duplicate build lock collisions across concurrent agents.


---

---

## Unbounded Temp Growth on Drive C: & Unrouted Go Build $WORK Cache — TOTAL BAN

🔴 **NEVER execute Go builds or fleet operations without verifying Drive `C:` headroom ($\ge 2$ GB free) and routing `$env:GOTMPDIR` to `<secondary-drive>/temp`.**

Forbidden:
- ❌ Running `go build` or `run.ps1` with default `$WORK` on Drive `C:` when `C:` has less than 2 GB free space, causing `write $WORK\...: There is not enough space on the disk`.
- ❌ Allowing temporary fleet deployment directories (`%TEMP%\fleet_update_*_w1-*`, VS Code update packages) to accumulate in OS temp without scheduled cleanup.
- ❌ Ignoring SQLite WAL disk I/O errors (`error 4874`) resulting from 0-byte drive capacity.

Allowed work:
- ✅ When compiling locally on storage-constrained environments, explicitly route temporary builds: `$env:GOTMPDIR = "<secondary-drive>/temp"`, `$env:TEMP = "<secondary-drive>/temp"`.
- ✅ Periodically run `python 03-ai-scripts/44-work-and-system-cache-cleaner.py --only temp-dirs,recycle-bin -y` to purge stale fleet and IDE staging archives.
- ✅ Maintain Drive `C:` free space above 1 GB to ensure SQLite WAL journal operations (`PRAGMA journal_mode = WAL`) succeed uninterrupted.

**Why:** Go's compiler generates substantial intermediate object archives (`_pkg_.a`) inside `$WORK`. When Drive `C:` hits 0 bytes free, both the compiler and SQLite database engines fail with fatal disk I/O errors (4874). Routing `$WORK` to secondary storage (`<secondary-drive>/temp`) prevents compiler crashes and database locks.

---

---

## Complex PowerShell Command Interpolation & Unbounded Background Tasks — TOTAL BAN (RCA-82)

🔴 **NEVER execute multi-statement PowerShell `-Command "..."` strings with embedded variable assignments, and NEVER launch network or process tasks without enforced hard timeouts.**

Forbidden:
- ❌ Running `pwsh -Command "$var = ...; Invoke-WebRequest ... -OutFile $var"` inside double quotes, where the parent shell prematurely expands `$var` to an empty string, triggering syntax and parameter errors.
- ❌ Spawning background tasks or subprocesses without an explicit execution timeout (`timeout=N`), causing orphaned tasks to remain permanently pinned in `RUNNING` status.
- ❌ Allowing background tasks to linger across conversation turns without inspecting and cleaning up via `manage_task(kill)`.

Allowed work:
- ✅ Use dedicated Python runner scripts (e.g. `03-ai-scripts/57-test-chunk-download.py`) using `urllib.request` or `requests` with explicit socket timeouts (`timeout=15` / `30`) and deterministic SHA-256 validation.
- ✅ When PowerShell execution is required, wrap scriptblocks in single quotes or use `03-ai-scripts/58-pwsh-runner-with-timeout.py` to enforce subprocess timeouts and SIGKILL on expiration.
- ✅ Mandate immediate task status checks (`manage_task(list)`) to identify and terminate orphaned processes.

**Why (RCA-82):** PowerShell parent shell variable interpolation expands unquoted `$variables` before spawning child processes, corrupting parameters and producing silent failures. Unbounded background tasks consume system resources indefinitely and block downstream agent orchestration.

---

---

## Direct Test/Build Execution Mid-Queue & Redundant LF Verification Loops — TOTAL BAN

🔴 **NEVER execute raw `cargo test`, `cargo clippy`, `cargo fmt --check`, `cargo build`, `npm run build`, `npx tsc --noEmit`, `node --import tsx`, inline tests in source files, or standalone LF-check loops between queued prompts when `agm test` / `agm deploy` orchestration is active.**

Forbidden:
- ❌ Running direct `cargo test` / `cargo clippy` / `cargo build` / `npm run build` / `npx tsc --noEmit` / `node --import tsx` mid-queue when other tasks are queued on the project.
- ❌ Running standalone LF line-ending check/scan loops during test, build, or pre-flight steps (write files cleanly with UNIX LF `\n`, without wasting CPU/tokens verifying LF repeatedly).
- ❌ Placing tests inline inside production source files (`agm test enqueue` rejects non-separate test files).
- ❌ Enqueuing duplicate E2E/Deploy runner prompts when `[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` is already queued on the project.

Allowed work:
- ✅ Follow `.agents/skills/agm-test-and-deploy-orchestration/skill.md`: place tests in separate dedicated test files, pipe manifests with `agm test enqueue --stdin` -> `agm test`, defer mid-queue so E2E/testing/deploy executes **once at the end** (`[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` via `agm test run --consolidated --force --parallel`), fix via structured failure dossiers (`agm test run --failed-only --force --parallel`), and let `agm test` trigger automatic `<CARGO_TARGET_DIR>` disk/cache GC and 1x consolidated deploy on 100% pass.

---
