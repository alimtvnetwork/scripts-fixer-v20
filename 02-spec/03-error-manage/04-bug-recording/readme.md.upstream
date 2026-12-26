# Bug Recording & Error Management Specifications (`02-spec/03-error-manage/04-bug-recording/`)

**Version:** 3.3.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**AI Confidence:** Production-Ready
**Ambiguity:** None

---

## 1. Overview

This directory contains the canonical specifications, schemas, state machines, lightweight presentation contracts, 400-step execution roadmap, publishing & email flows, CLI sample outputs, and verification gates for the unified Bug Recorder subsystem. It establishes an unambiguous foundation for autonomous AI agents ("Blind AI") to achieve **100% end-to-end execution** without asking questions or inventing missing details across Antigravity Manager, Antigravity Tools, Cat MY, and GitMap.

### 1.1 NON-NEGOTIABLE BLIND-AI BENCHMARK RULES (100% OR FAIL)

Every Blind AI implementing this specification MUST pass all of the following hard constraints with **zero exceptions**:

1. **Zero Self-Recording Loops:** Stamp `data-recorder-hud="true"`, `data-recorder-modal="true"`, and `data-audit-ignore="true"` on every HUD control, tooltip portal, modal, and standalone `report.html` viewer; drop matching targets before capture.
2. **Zero `getDisplayMedia` Permission Prompts:** Visual capture MUST use the 10-step sanitized SVG `<foreignObject>` pipeline + viewport canvas fallback (`002` §5, `004` §4).
3. **Honest Nomenclature & Non-Fabricated Line Numbers:** Ban `"fullscreen"` on synthetic captures (use `fullpage | diagram | viewport | crop`) and ban synthetic `#L1` links (emit `line: 0, isInferred: true` when exact line resolution is absent).
4. **Secret Scrubbing Before Storage:** Scrub passwords, `[data-sensitive="true"]`, Bearer headers, JWTs, API keys, URL query secrets, connection strings, and raw base64 `data:image/` payloads prior to SQLite write, offline cache, HTML export, email body generation, or ZIP packaging.
5. **Repo-Relative Paths & UNIX LF Only:** Zero OS drive-letter prefixes, home paths, or `file:` URIs in specs, manifests, prompts, or reports; enforce `\n` UNIX LF on every source file, script (`reproduce.sh`), and Markdown file.
6. **Code Discipline & No Silent Errors:** Functions `<= 15` lines, zero nested `if`s, positive `is*`/`has*` booleans, `Type` enums, SQL behind repository interfaces, and every fallible operation typed with `BUG-*` (`18250`–`18260`) or routed through `trackWarning` / `record_ignored_with_vars` + `// Justification:`.
7. **Full CLI + Publishing + Email Parity:** Every UI capture, inspection, ZIP/HTML/CLI export, and SMTP/mailto email publish action maps 1:1 to an executable CLI command with `--json` envelope parity (`005` §4–§5).

---

## 2. Specification Index (`001`–`008` + `error-codes.json`)

| Document | Title | Description |
| :--- | :--- | :--- |
| [001-bug-record-schema-spec.md](./001-bug-record-schema-spec.md) | Schema & State Machine Spec | Unified `CHECK` constraints across `bugs.db` & `steps.db` (incl. `hover` & `note`), 7-state FSM (`in_progress`), `manifest.json` & sub-payload JSON Schemas, PII redaction, and `18250`–`18260` registry table. |
| [002-recording-pipeline-spec.md](./002-recording-pipeline-spec.md) | Recording Pipeline Spec | 3-stage pipeline (`Capture -> Persist -> Surface`), HUD invariants, 4-tier detail inspector, 10-step `<foreignObject>` sanitization/fallback, offline sync, V6/V7/Presentation prompts, `AI_BUG_REPORT.md` + `reproduce.ps1` ZIP layout, and CLI parity table. |
| [003-blind-readiness-audit-spec.md](./003-blind-readiness-audit-spec.md) | Blind-Readiness Audit Spec | 9-dimensional compliance matrix, Convergence Gap Register (`G1`–`G9`), verification gates, `AC-BUG-001..012` cross-references, and 100-point Blind-AI scoring rubric. |
| [004-ui-hud-and-explorer-spec.md](./004-ui-hud-and-explorer-spec.md) | UI HUD & Event Explorer Spec | TypeScript reference contracts for the draggable HUD, `DomEventInterceptor`, `interceptedSafeInvoke` caller attribution, dual-mode screenshot + RAM cache, 4-tier Explorer, Previous Bugs modal, and Replay spotlight speeds (`0.5x/1x/2x/4x`). |
| [005-cli-and-cross-stack-adapters-spec.md](./005-cli-and-cross-stack-adapters-spec.md) | CLI & Cross-Stack Adapters Spec | `BACKEND_COMMAND_MAP` (IPC + HTTP REST), stop-time telemetry hydration, ZIP/`report.html` bundler, full 18-command CLI suite (`record`, `triage`, `rerun`, `export --html`, etc.), and TypeScript, Go, Python, and PHP/HTML adapters. |
| [006-presentation-lightweight-mode-spec.md](./006-presentation-lightweight-mode-spec.md) | Presentation & Lightweight Mode Spec | Zero-backend HTML/Presentation smart fix spec: 4-tier non-fabrication `file:line` (`isInferred`), 6-tier `methodName`, 7-tier deterministic `xpath`, compact Markdown smart prompt template, standalone `report.html`, and copyable TypeScript helpers. |
| [007-blind-ai-400-step-bug-recording-roadmap.md](./007-blind-ai-400-step-bug-recording-roadmap.md) | 400-Step Blind-AI Roadmap | Granular 400-step ordered execution plan (`Step 001`–`Step 400`) across 9 phases with internal spec links and phase gates. |
| [008-bug-recording-checklists-and-gates.md](./008-bug-recording-checklists-and-gates.md) | Checklists & Verification Gates | Master implementation checklist, `AC-BUG-001..012` acceptance criteria, and automated shell, SQLite, TypeScript, and spec linter gates. |
| [error-codes.json](./error-codes.json) | Registered Error Codes (`BUG`) | Machine-readable JSON index conforming to `error-codes-index.schema.json` for `BUG` codes `18250`–`18260` (range `18250`–`18299`). |

---

## 3. `error-codes.json` Schema Reference

[`error-codes.json`](./error-codes.json) validates against [`../03-error-code-registry/07-schemas/error-codes-index.schema.json`](../03-error-code-registry/07-schemas/error-codes-index.schema.json) and exposes:

- **Top-Level Fields**: `Title`, `Description`, `Version`, `Generated`, `Source`, `Project` (`"BUG"`), `Range` (`18250`–`18299`), `Format`, `Note`, `Categories`, and `Stats` (`TotalCodes: 11`, `TotalCategories: 5`, `RetryableCodes: 5`, `RangeUtilization: "11/50 (22.0%)"`).
- **Categories (`5`)**: `Capture` (`18250`, `18257`, `18260`), `Persist` (`18251`, `18254`, `18256`), `Lifecycle` (`18255`), `Surface` (`18258`, `18259`), and `Export` (`18252`, `18253`).
- **Entry Fields**: `Code` (integer), `Constant` (`UPPER_SNAKE_CASE`, mapping 1:1 to wire symbol `BUG-*`), `Description`, `Retryable` (boolean), `Http` (status code), and `Exit` (CLI exit code `10`–`20`).

---

## 4. Related Specifications & Cross-References

- **Error Management Root & Siblings**:
  - Parent Overview: [readme.md](../readme.md)
  - Structure Summary: [03-structure.md](../03-structure.md)
  - Acceptance Criteria: [97-acceptance-criteria.md](../97-acceptance-criteria.md)
  - Error Code Registry: [02-registry.md](../03-error-code-registry/02-registry.md)
  - Notifications Subsystem: [Notifications Spec](../05-notifications/readme.md)
  - Notification Color Tokens: [04-notification-colors.md](../02-error-architecture/04-notification-colors.md)
- **Spec 455 (Canonical Enhancement — Rolled Up)**:
  - Domain Master Spec: [07-pipeline-and-diagnostics.md](../../21-app/07-pipeline-and-diagnostics.md)
  - Database Master Spec: [06-database-and-split-db.md](../../21-app/06-database-and-split-db.md)
  - Root Audit Report: [audit-report.md](../../../audit/455-enhance-bug-recorder-from-antigravity-manager-or-antigravity-tools/audit-report.md)
  - Master Plan (Generation 13): [13-generation-13-bug-recorder-errors-and-agy-telemetry.md](../../../.ai-memory/plans/completed/13-generation-13-bug-recorder-errors-and-agy-telemetry.md)
- **Spec 454 (Repocache Migration Foundation — Rolled Up)**:
  - Domain Master Spec: [07-pipeline-and-diagnostics.md](../../21-app/07-pipeline-and-diagnostics.md)
  - UI Master Spec: [10-terminal-windows-and-ui.md](../../21-app/10-terminal-windows-and-ui.md)
  - Root Audit Report: [audit-report.md](../../../audit/454-repocache-to-gitmap-migration-and-bug-recording-enhancement/audit-report.md)
  - Master Plan (Generation 13): [13-generation-13-bug-recorder-errors-and-agy-telemetry.md](../../../.ai-memory/plans/completed/13-generation-13-bug-recorder-errors-and-agy-telemetry.md)
