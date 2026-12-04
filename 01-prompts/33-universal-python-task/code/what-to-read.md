# Context Ingestion Guide: Universal Python Task Automation Reference

> **Subsystem:** `01-prompts/33-universal-python-task/code/`
> **Target Audience:** Autonomous AI Agents, Developers, CI/CD Runners

---

## What to Ingest Before Modifying or Executing

1. **`readme.md` (Root Reference):**
   - High-level architectural overview, replication instructions, CLI arguments, and examples.
2. **`scripts/app_errors.py` (Error Sovereignty Contract):**
   - Dataclass `AppError` and generic container `Result[T]`. All leaf handlers MUST return `Result[T]`.
3. **`scripts/core_enums.py` (Domain Enums):**
   - Strongly-typed enums ending in `Type`: `ActionType`, `TaskCategoryType`, `ExitCodeType`, `AppErrorCodeType`, `FlowStepActionType`, `VerificationModeType`, `SelectorStrategyType`, `OverlayStrategyType`.
4. **`scripts/core_constants.py` (Zero Magic Strings):**
   - Constants classes for paths, packages, badges, protected patterns, `XPathFlowConstants`, and `CdpTimeoutConstants`.
5. **`config/pipeline.json` & `config/xpath-flows.json` (Declarative JSON Contracts):**
   - GitMap `data`/`attributes` lower-camelCase configs for pluggable steps and browser/CDP XPath flows (`orderedXpaths`, `overlayAvoidTexts`, `waitBeforeMs`, `waitAfterMs`, `timeoutMs`, `verificationXpaths`).
6. **`scripts/pipeline_engine.py`, `scripts/step_protocol.py` & `scripts/steps/xpath_flow_step.py`:**
   - Pluggable `IPipelineStep` execution engine and declarative XPath flow step adapter.
7. **`scripts/xpath_cdp_helpers.py` & `scripts/xpath_flow_engine.py` (Browser/CDP XPath Engine):**
   - Hydration gate, `document.elementFromPoint` occlusion avoidance, React prototype descriptor input setter + `_valueTracker`, post-action verification, `is_valid_http_url`, and ID-correlated `cdp_recv_matching`.
8. **`scripts/task_logger.py` (Dual-Channel Telemetry):**
   - Console ANSI badges (`[  OK  ]`, `[ FAIL ]`, `[ WARN ]`, `[ INFO ]`, `[ SKIP ]`) and structured text/JSON logging to `logs/task.log`.
9. **`scripts/task_runner.py` (Modular Handlers):**
   - Modular execution logic; functions strictly $\le 15$ lines.
10. **`scripts/cli_dispatcher.py` (Argparse & Suggestions):**
    - CLI entrypoint unpacking `Result[T]`, routing `--pipeline-config` / `--flow-config` / `--page-id` / `--flow-id`, and exiting with `ExitCodeType`.
11. **`tests/` (Unit Test Suite):**
    - Automated tests verifying `AppError`, `Result[T]`, `core_enums.py`, `task_logger.py`, and `task_runner.py`. Run via `./run.ps1 test` or `./run.sh test`.
