# Universal Python Task Automation Prompts (`33-universal-python-task`)

This directory hosts the canonical, standalone execution prompt for accomplishing any software, operating system, configuration, troubleshooting, Playwright browser/form UI automation, or maintenance task via structured, task-scoped Python execution engines.

## Prompt Index

- [`01-universal-python-task-automation-prompt.md`](01-universal-python-task-automation-prompt.md) — Master Standalone Prompt (v3.0.0 — Playwright-First & Folder-21 Architecture). Scaffolds task-scoped sequential folders (`XX-<slug>/`), cross-platform launchers (`run.ps1` with `cd $WORK` and `run.sh`), external `--profile-dir` isolation, pluggable pipeline architecture (`config/pipeline.json`), Playwright (`sync_playwright`, NEVER Selenium) declarative XPath/CSS flows (`config/xpath-flows.json` with `includeFlow` cycle guards and GitMap `data`/`attributes` schema), DRY `json_utils.py`, non-swallowed call-stack `AppError` / `Result[T]`, Google Drive batch asset downloader, A4 Playwright PDF packet export & `apply-answers`, dynamic `config/env.ini`, modular functions ($\le 15$ lines), strongly-typed enums (`BaseParsableEnum`), dual console/file logging, and offline `tests/`.

## Reference Implementation & Fixtures

- [`code/`](code/) — Production-grade executable blueprint and reference architecture. Includes complete implementation of `app_errors.py` (monadic `Result[T]` & `AppError`), `core_enums.py` (with `FlowStepActionType`, `VerificationModeType`, `SelectorStrategyType`, `OverlayStrategyType`), `core_constants.py` (`XPathFlowConstants`, `CdpTimeoutConstants`), `config/xpath-flows.json`, `xpath_flow_engine.py`, `steps/xpath_flow_step.py`, `task_logger.py`, `cli_dispatcher.py`, and `task_runner.py` with cross-platform launchers (`run.ps1`, `run.sh`) and root `readme.md`.
- [`fixture/01-os-disk-optimization/`](fixture/01-os-disk-optimization/) — Complete, tested runnable reference implementation featuring working launchers (`run.ps1`, `run.sh`), modular scripts, disk space gauge, and conversation traces.

## Key Capabilities & Architecture

1. **100% Standalone Portability:** Can be copy-pasted directly to GitHub Gists, GitLab Snippets, or IDE chat sessions (Antigravity, Cursor, Claude, ChatGPT, Muse) with zero unstated dependencies.
2. **Task-Scoped Workspace & `--profile-dir` Isolation:** Every execution creates a self-contained sequential folder (`XX-<slug>/`) housing launchers, `config/`, `scripts/`, `logs/`, `tests/`, `readme.md`, and `conversation/` traces, with optional external client `--profile-dir` switching.
3. **Playwright-First Config-Driven XPath Flows:** Uses **Playwright (`sync_playwright`, NEVER Selenium/WebDriver)** and externalizes page URLs, `includeFlow` sub-chains (cycle-checked), ready/forbidden XPaths, ordered step actions, `overlayAvoidTexts`, wait/polling budgets, and post-action verification XPaths into `config/xpath-flows.json`.
4. **Overlay-Safe & Zero Swallowed Errors:** Enforces `document.readyState === "complete"`, `document.elementFromPoint` 5-point hit-testing, readonly/React prototype setters + `_valueTracker` reset, ARIA/Downshift combobox selection, strict `load_json_dict` (never swallowing malformed JSON), and `capture_call_stack()` / `traceback.format_exception()` preservation.
5. **Strict Coding Guidelines:** Enforces functions $\le 15$ lines, files $\le 200$ lines, strongly typed enums, positive booleans (`is_*`, `has_*`), zero nested `if` statements, and early-return guard clauses.
6. **Memory & Traceability:** Maintains institutional memory via `readme.md`, `what-to-read.md`, and turn traces under `conversation/`.
