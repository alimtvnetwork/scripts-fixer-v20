---
name: universal-python-task-automation
description: >-
  Autonomously execute any operating system, configuration, troubleshooting, Playwright browser/form UI automation (NEVER Selenium), Google Drive batch fetch, or maintenance task using a standalone, task-scoped Python execution engine (v3.0.0 — Folder-21 Architecture). Scaffolds sequential folders (XX-<slug>/) with optional external --profile-dir data isolation, cross-platform launchers (run.ps1/run.sh), modular Python scripts (functions <= 15 lines, files <= 200 lines, strongly typed enums, positive booleans, 0 nested ifs), non-swallowed stack-trace AppError/Result[T], DRY json_utils, PlaywrightSession with elementFromPoint occlusion guards, React/readonly input setters & ARIA comboboxes, includeFlow cycle-guarded config/xpath-flows.json, Drive batch downloading, Playwright A4 PDF export & apply-answers, and offline tests/.
---

# Universal Python Task Automation

When an autonomous AI agent is tasked with **ANY** software, browser UI, or system task:
- Account creation, **Playwright (`sync_playwright`, NEVER Selenium/WebDriver)** portal/form automation, public Google Drive batch downloading, A4 HTML/PDF packet export, Windows sound/audio device troubleshooting, VMware network adapter repairs, WhatsApp desktop glitches, OS disk space optimization, cache cleanup, debug build artifact removal, software installation, or background service management;
- The AI **MUST NEVER** execute ad-hoc, unstructured shell snippets, Selenium/WebDriver scripts, hardcoded inline XPaths/URLs, swallowed malformed-JSON `except` blocks, or blind `time.sleep()` automation fallbacks;
- The AI **MUST ALWAYS** construct a self-contained, task-scoped folder (`XX-<slug>/`), support external `--profile-dir` isolation, externalize browser/UI selectors, `includeFlow` chains, pages, steps, and wait budgets into `config/xpath-flows.json`, generate cross-platform shell launchers (`run.ps1` and `run.sh`), author modular Python scripts adhering to grounded coding standards with stack-trace-preserving `AppError` / `Result[T]` + `json_utils.py`, provide an ergonomic CLI interface with `--dry-run`, `--profile-dir`, `--headed`, `--flow-config`, `audit-summary` / `apply-answers`, include offline `tests/`, and document the entire change history in `readme.md` and `what-to-read.md`.

## Task Folder Topology

```text
<workspace_root>/
└── XX-<slug>/                    # E.g. 01-os-disk-optimization
    ├── run.ps1                   # Windows PowerShell launcher (loads env.ini & exports $WORK)
    ├── run.sh                    # Linux/macOS POSIX launcher (loads env.ini & exports WORK)
    ├── config/                   # Configuration directory
    │   ├── pipeline.json         # Pluggable execution pipeline configuration
    │   ├── xpath-flows.json      # Config-driven Page -> Flow -> Ordered XPath & wait rules
    │   └── env.ini               # Cross-platform environment variables (workdir, root, logs)
    ├── readme.md                 # Change history, feature stack, breakdown, instructions
    ├── what-to-read.md           # Context ingestion guide & institutional memory for future AIs
    ├── conversation/             # Turn-by-turn prompt & response traces
    │   ├── 01-user-request.md
    │   └── 02-refinement.md
    ├── scripts/                  # Modular Python scripts (each <= 200 lines)
    │   ├── __init__.py
    │   ├── app_errors.py         # Monadic Result[T] & AppError with call-stack capture (zero swallowing)
    │   ├── json_utils.py         # DRY strict load_json_dict, write_json_file & envelope unwrap
    │   ├── core_constants.py     # Immutable constants including XPathFlowConstants & Playwright defaults
    │   ├── core_enums.py         # Strong typed enums (ActionType, FlowStepActionType, VerificationModeType, etc.)
    │   ├── env_config.py         # Cross-platform INI parser, --profile-dir & ${WORK} os.environ loader
    │   ├── pipeline_engine.py    # Pipeline runner loading steps from config/pipeline.json
    │   ├── step_protocol.py      # IPipelineStep and StepContext protocol
    │   ├── steps/                # Modular repair & XPath step classes (sample_fix_step.py, xpath_flow_step.py)
    │   ├── sql_types.py          # PascalCase SQL statements encapsulated in enums
    │   ├── task_repository.py    # SQL Repository Pattern (ITaskRepository & SqliteTaskRepository)
    │   ├── task_logger.py        # Structured dual console/file logging with stackTrace capture
    │   ├── terminal_ui.py        # VMware-grade tree, 2-space left padding & box-drawing telemetry
    │   ├── playwright_session.py # Playwright Chromium/Chrome launcher with channel fallback
    │   ├── playwright_dom_guards.py # elementFromPoint occlusion, React/readonly setter & comboboxes
    │   ├── xpath_flow_engine.py  # Config-driven Playwright XPath engine (includeFlow + DryRun adapter)
    │   ├── drive_asset_downloader.py # Concurrent public Drive file/folder asset downloader
    │   ├── audit_pdf_exporter.py # Standalone HTML, Playwright A4 PDF & shorthand apply-answers
    │   ├── cli_dispatcher.py     # Argparse CLI (--profile-dir, --headed, --flow-config, --flow-id)
    │   └── task_runner.py        # Functional task implementations (<= 15 lines/func)
    ├── tests/                    # Offline unit tests verifying errors, JSON & includeFlow rules
    └── logs/                     # Execution logs with timestamps
        └── task.log
```

## Cross-Platform Launchers

### `run.ps1` (PowerShell)
```powershell
[CmdletBinding()]
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$RemainingArgs)
$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -LiteralPath $ScriptDir

# Cross-platform environment & $WORK navigation setup
$workDir = (Resolve-Path (Join-Path $ScriptDir "..")).Path
$envIni = Join-Path $ScriptDir "config\env.ini"
if (-not (Test-Path $envIni)) { $envIni = Join-Path $workDir "ini-env\env.ini" }
if (Test-Path $envIni) {
    Get-Content $envIni | ForEach-Object {
        $line = $_.Trim()
        if ($line -and -not $line.StartsWith("#") -and -not $line.StartsWith(";") -and $line -match '^([^=]+)=(.*)$') {
            Set-Item "Env:$($Matches[1].Trim())" $Matches[2].Trim()
            Set-Variable -Scope Global -Name $Matches[1].Trim() -Value $Matches[2].Trim()
        }
    }
}
if (-not [Environment]::GetEnvironmentVariable("WORK", "Process")) {
    Set-Item "Env:WORK" $workDir
    Set-Variable -Scope Global -Name WORK -Value $workDir
}

$python = (Get-Command python.exe -ErrorAction SilentlyContinue).Source
if (-not $python) { $python = (Get-Command py.exe -ErrorAction SilentlyContinue).Source }
if (-not $python) { Write-Error "Python 3 is required but not found in PATH."; exit 1 }

$scriptPath = Join-Path $ScriptDir "scripts\cli_dispatcher.py"
& $python $scriptPath @RemainingArgs
exit $LASTEXITCODE
```

### `run.sh` (POSIX)
```bash
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

WORK="$(cd "$SCRIPT_DIR/.." && pwd)"
export WORK

ENV_INI="$SCRIPT_DIR/config/env.ini"
if [ ! -f "$ENV_INI" ] && [ -f "$WORK/ini-env/env.ini" ]; then
    ENV_INI="$WORK/ini-env/env.ini"
fi
if [ -f "$ENV_INI" ]; then
    while IFS='=' read -r key val || [ -n "$key" ]; do
        key="$(echo "$key" | tr -d ' \r\t')"
        val="$(echo "$val" | tr -d '\r')"
        if [ -n "$key" ] && [[ ! "$key" =~ ^[#;] ]]; then
            export "$key"="$val"
        fi
    done < "$ENV_INI"
fi

PYTHON_BIN="$(command -v python3 || command -v python || true)"
if [ -z "$PYTHON_BIN" ]; then
    echo "Error: Python 3 is required but not found in PATH." >&2
    exit 1
fi

SCRIPT_PATH="$SCRIPT_DIR/scripts/cli_dispatcher.py"
exec "$PYTHON_BIN" "$SCRIPT_PATH" "$@"
```

## Python Coding Standards & Invariants

1. **File Size Cap:** Strictly $\le 200$ lines per file.
2. **Function Limits:** Median functions 5–8 lines; strictly $\le 15$ lines maximum.
3. **Strongly-Typed Enums:** All actions, categories, exit codes, flow actions, verification modes, and selector strategies derive from `BaseParsableEnum` / `IntEnum`. Zero magic strings or raw exit integers.
4. **Positive Booleans Only:** All boolean variables, parameters, and flags must use `is_*` or `has_*` prefixes (e.g. `is_dry_run`, `has_cache`, `is_critical`). Zero negative booleans.
5. **Zero Nested Ifs:** Flatten all conditionals with guard clauses and early returns. Never invoke functions directly inside `if` headers; bind predicates to `is_*`/`has_*` variables first.
6. **In-Memory Caching Wrapper:** Cache assets, configurations, and schema files via `FileSystemCache` tracking file `stat().st_mtime_ns` and SHA-256 for instant disk-freshness invalidation.
7. **Pluggable Step Injection:** Modularize discrete operations into pluggable classes adhering to `IPipelineStep` and orchestrate via `config/pipeline.json` without modifying the core CLI runner.
8. **Mandatory AI Documentation Header Contract:** Every modular task step file authored by an AI must include a standardized header specifying `USER REQUEST`, `PURPOSE`, `PROCESS`, and a verifiable `CHECKLIST`.
9. **Dual-Channel Logging:** Write timestamped logs to console and `logs/task.log`.
10. **Strict Relative Git Paths:** Zero drive letters or `file:///` URIs.
11. **Terminal Display Standard & Left-Hand Padding Invariant:** All terminal outputs must maintain a minimum 2-space left padding (`LEFT_PAD = "  "`), hierarchical Unicode box-drawing characters (`├──`, `│  `, `└──`), bracketed ANSI status badges (`[PASS]`, `[FAIL]`, `[ACTIVE]`, `[DRY-RUN]`), and zero error swallowing via `scripts/terminal_ui.py`.
12. **Playwright-First Config-Driven Flows (`config/xpath-flows.json`):** ALWAYS use **Playwright (`sync_playwright`, NEVER Selenium/WebDriver)** for browser automation. All target URLs, page readiness signatures (`readyXpaths`, `forbiddenXpaths`), `includeFlow` reusable sub-chains, ordered XPaths (`orderedXpaths`), wait/polling budgets (`waitBeforeMs`, `waitAfterMs`, `timeoutMs`, `pollIntervalMs`), and verification rules MUST reside in `config/xpath-flows.json` adhering to GitMap's `data`/`attributes` lower-camelCase schema.
13. **Overlay Occlusion, React/Readonly Setters & Comboboxes:** Before clicking or typing, wait until `document.readyState === "complete"` and `readyXpaths` are visible; hit-test `document.elementFromPoint(cx, cy)` across 5 probes against `overlayAvoidTexts`. Set inputs via `locator.fill`, readonly keyboard typing, or `HTMLInputElement.prototype` value setter + `_valueTracker` reset; select both native `<select>` and ARIA/Downshift comboboxes.
14. **Zero Swallowed Errors & Stack-Trace Preservation (`json_utils.py` / `app_errors.py`):** Use `AppError.from_exception` and `capture_call_stack()` on every failure, NEVER swallow malformed JSON behind `is_missing_allowed=True`, NEVER swallow SQLite init errors, and ban synthetic fake-True returns.
15. **External Profile Isolation, Drive Batch Fetch & PDF Packets:** Support `--profile-dir` (`PORTAL_PROFILE_DIR`) so engine code stays separated from site/client configs, concurrently download public Google Drive folders/files with magic-byte verification, and export standalone HTML + Playwright A4 `page.pdf()` packets with `apply-answers`.
