# Error Management — Acceptance Criteria

**Version:** 3.3.0
**Updated:** 2026-11-29

---

## AC-01: Structured Error Response

**GIVEN** any CLI backend encounters an error during request processing
**WHEN** the error response is generated
**THEN** it contains: `Code` (numeric), `Message` (human-readable), `Details` (technical), and `Stack` (up to 40 frames)
**AND** the error code falls within the tool's assigned range per the Error Code Registry

**Edge Cases:**

- **GIVEN** the error originates from a third-party library **WHEN** the stack trace is captured **THEN** both the library frames and the application frames are included with clear delineation
- **GIVEN** the error code is not registered in the Error Code Registry **WHEN** it is returned **THEN** a fallback generic code within the tool's range is used and a warning is logged
- **GIVEN** the error `Details` field contains sensitive data (file paths, credentials) **WHEN** the response is generated **THEN** sensitive values are redacted before sending to the client

---

## AC-02: Frontend-Backend Verification Protocol

**GIVEN** the frontend receives an error response from the backend
**WHEN** the error is displayed in the error modal
**THEN** the user can see the backend error code, the frontend component that triggered the request, and the timestamp
**AND** "Copy All" copies both frontend and backend context

**Edge Cases:**

- **GIVEN** the clipboard API is unavailable **WHEN** "Copy All" is clicked **THEN** a fallback textarea is shown with the content pre-selected
- **GIVEN** the backend returns an error with no `Code` field **WHEN** the frontend processes it **THEN** a synthetic code `GEN-1000` is assigned and a parsing warning is logged

---

## AC-03: Retrospective Document Structure

**GIVEN** a production bug has been resolved
**WHEN** a retrospective document is created
**THEN** it contains: Root Cause, Timeline, Resolution Steps, Prevention Measures, and Related Error Codes

---

## AC-04: Verification Pattern Application

**GIVEN** a developer implements a fix for a known error pattern
**WHEN** they consult the verification patterns documentation
**THEN** they find step-by-step verification instructions specific to the error category

---

## AC-05: Debugging Guide Coverage

**GIVEN** a developer encounters a backend error
**WHEN** they follow the language-specific debugging guide
**THEN** they can identify common issues and each issue links to the relevant specification

---

## AC-06: Quick Resolution

**GIVEN** a common error scenario
**WHEN** the developer consults the cheat sheet
**THEN** they find a 3-step resolution procedure: Identify -> Diagnose -> Fix
**AND** each step includes the exact command or code to run

---

## AC-BUG-001: Bug-recording spec folder standardized (`001`–`008` + `error-codes.json`) & SQLite DDL unified

**GIVEN** the canonical bug-recording subsystem in `02-spec/03-error-manage/04-bug-recording/`
**WHEN** the folder and schema specification are inspected
**THEN** it contains `001-bug-record-schema-spec.md` through `008-bug-recording-checklists-and-gates.md`, `readme.md`, and schema-compliant `error-codes.json`
**AND** `bugs.db` and `steps.db` enforce identical `CHECK` constraints (including `'hover'` and `'note'` event types and canonical `'in_progress'` status) under `WAL` + `foreign_keys = ON` + `busy_timeout = 5000`

---

## AC-BUG-002: PII & secret redaction contract enforced prior to persistence

**GIVEN** recorded DOM interactions, console errors, and stop-time hydrated backend logs
**WHEN** telemetry passes through the redaction pipeline
**THEN** password inputs, `[data-sensitive="true"]`, Bearer headers, JWTs, API keys, query secrets, DB connection URIs, and default export emails are scrubbed to `[REDACTED*]`
**AND** `manifest.json` and `steps.db.bundle_metadata` set `isRedacted = true` (`1`) only after redaction completes

---

## AC-BUG-003: Nine-dimensional blind-readiness audit & G1–G9 convergence

**GIVEN** the blind-readiness rubric in `04-bug-recording/003-blind-readiness-audit-spec.md`
**WHEN** an implementation is audited against D1–D9 and G1–G9
**THEN** it scores `>= 95 / 100` with zero critical fail conditions (no self-recording loop, no `getDisplayMedia`, no secret leaks, no absolute paths, no swallowed errors, no fabricated line numbers)

---

## AC-BUG-004: 100% CLI/UI parity (`record`, `triage`, `rerun`, `export --zip`, `export --html`, `verify`)

**GIVEN** the CLI parity contract in `04-bug-recording/002-recording-pipeline-spec.md` and `005-cli-and-cross-stack-adapters-spec.md`
**WHEN** any UI action is executed via `agm bug` or `gitmap bug`
**THEN** CLI list/show/steps/export/rerun ID sets and payloads match the UI (`ID_CLI === ID_UI`), including `AI_BUG_REPORT.md` + `reproduce.ps1` + `reproduce.sh` inside ZIP bundles and standalone `report.html` via `--html`

---

## AC-BUG-005: Floating HUD invariants & 10-step `<foreignObject>` sanitization

**GIVEN** active browser/desktop DOM recording
**WHEN** the HUD renders and screenshots capture
**THEN** the HUD enforces `rounded-[6px]`, `overflow-visible`, `8px` viewport clamping, bounded note bar, auto-flipping export menu, monotonic `MM:SS` timer, and self-recording shield (`data-recorder-hud="true"`, `data-audit-ignore="true"`)
**AND** screenshots run the 10-step SVG `<foreignObject>` sanitization pipeline with canvas fallback and honest `ScreenshotKindType` (`fullpage | diagram | viewport | crop`), banning `getDisplayMedia`

---

## AC-BUG-006: Zero absolute filesystem paths & strict UNIX LF

**GIVEN** all specification documents, manifests, prompts, and replay scripts
**WHEN** scanned by `linter-scripts/check-relative-paths.py` and `git ls-files --eol`
**THEN** zero OS drive prefixes or `file:` URIs appear, all references use repo-relative paths, and all files use UNIX LF (`\n`)

---

## AC-BUG-007: Bug-recording error codes (`18250`–`18260`) registered & collision-free

**GIVEN** `04-bug-recording/error-codes.json` and `001-bug-record-schema-spec.md` §7
**WHEN** validated against `03-error-code-registry/07-schemas/error-codes-index.schema.json` and `detect-collisions.mjs`
**THEN** all 11 `BUG` codes (`18250`–`18260` within allocated `18250`–`18299`) pass with zero code collisions and zero duplicate constants

---

## AC-BUG-008: Event Explorer 4-tier hierarchy, lightbox focus & replay speeds (`0.5x/1x/2x/4x`)

**GIVEN** `EventExplorerModal` and `BugReplayOverlay` in `04-bug-recording/004-ui-hud-and-explorer-spec.md`
**WHEN** steps are inspected or replayed
**THEN** the splitter stays fixed at `w-1.5`, Lightbox close restores focus to `[data-step-row]`, and replay supports `0.5x`, `1x`, `2x`, and `4x` speeds with a `3000ms` missing-element fallback

---

## AC-BUG-009: `interceptedSafeInvoke` caller attribution & dual IPC/REST transport

**GIVEN** `interceptedSafeInvoke` and `BACKEND_COMMAND_MAP` across `004` and `005`
**WHEN** frontend actions invoke backend commands and stop recording
**THEN** Tier 1 records `command`, `handler`, `sourceFile`, `lineNumber`, `callerSource`, and `durationMs`, and `bug:stop` hydrates `±2000ms` backend logs into redacted `backend_context_json`

---

## AC-BUG-010: Presentation / HTML Lightweight Smart Mode

**GIVEN** `04-bug-recording/006-presentation-lightweight-mode-spec.md`
**WHEN** lightweight presentation capture runs without full SQLite/ZIP overhead
**THEN** it resolves `file:line` via the 4-tier non-fabrication ladder (`isInferred: true` when `line === 0`), `methodName` via the 6-tier resolver, `xpath` via the 7-tier ladder rejecting dynamic IDs (`radix-`, `:r`, `headlessui-`) and generic containers (`root`, `app`, `__next`), and produces a compact smart prompt plus standalone single-file `report.html`

---

## AC-BUG-011: Granular 400-step Blind-AI execution roadmap

**GIVEN** `04-bug-recording/007-blind-ai-400-step-bug-recording-roadmap.md`
**WHEN** inspected by an autonomous agent
**THEN** it defines `Step 001` through `Step 400` contiguously across 9 phases with explicit spec links and phase gates

---

## AC-BUG-012: Cross-stack adapter parity (TypeScript, Go, Python, PHP/HTML)

**GIVEN** `04-bug-recording/005-cli-and-cross-stack-adapters-spec.md` §6
**WHEN** adapters execute in TypeScript, Go, Python, or PHP/HTML
**THEN** all adapters use `WAL` + `FK ON` + `busy_timeout = 5000`, `<= 15`-line functions, positive `is*`/`has*` booleans, and `No Silent Errors` propagation

---

## AC-NOTIF-001: Unified dark-glass `--ui-*` tokens & WCAG AA/AAA contrast parity

**GIVEN** `05-notifications/001-notification-color-tokens-and-contrast.md` and `02-error-architecture/04-notification-colors.md`
**WHEN** toast cards, segmented capsules, and `NotificationsModal` render in either dark or light host themes
**THEN** surfaces consume `--ui-*` tokens (`#0c0d12`, `#101218`, `#121214/[0.98]`, `#19191d`, `#1e2430`), 5 severities (`success`, `error`, `warning`, `info`, `critical`), and 8 category pill palettes with WCAG AA/AAA (`>= 4.5:1`) contrast, zero `richColors`, and borderless inline `<select>` styling (`bg-transparent border-0`)

---

## AC-NOTIF-002: Stacked toast deck physics & hover focus dimming

**GIVEN** active notifications in the bottom-right toast deck (`05-notifications/002-stacked-toast-deck-and-hover-behavior.md`)
**WHEN** multiple toasts render collapsed and on hover/focus
**THEN** at most `MAX_VISIBLE_TOASTS = 3` display collapsed (`-space-y-12`, `scale-100`/`0.985`/`0.97`), hovering/focusing expands with `gap-1.5` and sets `isDeckPaused = true`, the hovered card highlights (`scale-[1.01] z-40 ring-1 ring-white/25`) while siblings dim (`opacity-85`), and the top segmented capsule shows `+N more`

---

## AC-NOTIF-003: Pointer swipe-to-dismiss (`72px`) & keyframe countdown timer

**GIVEN** a rendered toast card in `NotificationDeck`
**WHEN** dragged rightward `>= 72px` via `onPointerDown` -> `onPointerMove` -> `onPointerUp`
**THEN** the card dismisses cleanly (below `72px` snaps back) and the countdown progress bar runs `@keyframes agm-toast-countdown` keyed by `refreshSeq` while pausing on hover/focus

---

## AC-NOTIF-004: Coalescing bursts, colon/dash title parsing & accessibility

**GIVEN** repeated identical notifications or titles containing URLs (`https://`) vs colon/dash delimiters
**WHEN** processed by `parseToastContent` (`MAX_SPLIT_TITLE_LEN = 48`) and coalescing logic
**THEN** duplicate notifications coalesce via `repeatCount` (`×N`) and `refreshSeq`, URLs never split on `: `, and cards emit appropriate `role="alert"` / `role="status"` attributes

---

## AC-NOTIF-005: 8-category Split-DB notification tree & `notification-rules.db`

**GIVEN** `init_notification_dbs()` in `05-notifications/003-notification-tree-split-db-and-rules.md`
**WHEN** persisted to `<data_dir>/notifications/`
**THEN** `notification-rules.db` and all 8 `category-*.db` files (`AccountSwitch`, `LowCredit`, `PromptQueue`, `IdleAlert`, `SystemUpdate`, `EmailConfig`, `ErrorAlert`, `General`) operate in `WAL` mode (`busy_timeout = 5000`) with `NotificationEntry`, `CategorySummaryStat`, `NotificationRule`, and `NotificationRuleTimingAudit`

---

## AC-NOTIF-006: Classifier ladder, cooldown audit FSM & retention limit

**GIVEN** untyped notifications and a rule with `cooldownSeconds > 0`
**WHEN** evaluated by the notification rule engine
**THEN** the regex/token ladder classifies categories deterministically, audits outcomes (`Allowed`, `Coalesced`, `SuppressedCooldown`, `SuppressedDisabled`, `ChannelFiltered`), and prunes category databases to retention limit `50`

---

## AC-NOTIF-007: Notification Center (`NotificationsModal`) & Detail Modal isolation

**GIVEN** navbar segmented capsule `[Debug] | [NotificationCenterBadge] | [ErrorQueueBadge]` (`05-notifications/004-notification-center-and-error-modal-integration.md`)
**WHEN** opened or dismissed
**THEN** `NotificationsModal` (`z-[99999]`, `Feed`/`Errors`/`Rules` tabs) and `NotificationDetailModal` (`z-[100020]`) handle `Escape` cleanly without pill-in-pill defects

---

## AC-NOTIF-008: `5000ms` recent-error `Details` escalation & `Auto IDE` (`15_000ms`)

**GIVEN** a toast within `5000ms` of `captureError` and `Auto IDE` configured
**WHEN** `Details` is clicked or errors fire
**THEN** `Details` escalates directly to the 4-tab `ErrorModal` (`z-[999999]`), `Auto IDE` enforces `15_000ms` cooldown with excluded-source loop guards, and `clearAllNotificationsAndErrors` purges both stores without touching `.logs/recorded-bugs/bugs.db`

---

## AC-NOTIF-009: `No Silent Errors` routing & `NOTIF-18300`–`18310` error codes

**GIVEN** any fallible notification dispatch, rule save, or Split-DB operation across TypeScript, Rust, Go, Python, or PHP
**WHEN** an exception or error envelope occurs
**THEN** TypeScript routes through `captureError` / `trackWarning`, Rust/Go propagate `*appfault.AppError` or `record_ignored` with `// Justification:`, and registered codes map to `NOTIF-18300`–`18310` (`05-notifications/007-notification-error-codes.json`)

---

## AC-NOTIF-010: Cross-stack notification adapters & `agm notifications` CLI parity

**GIVEN** `05-notifications/005-cross-stack-notification-adapters-and-cli.md` and `006-blind-ai-400-step-notification-roadmap.md`
**WHEN** executed via HTTP `/api/notifications*` or CLI `agm notifications ls|categories|rules|clear|show|copy|record`
**THEN** JSON envelopes match UI state 1:1 with exit code `0` on valid runs (and exit `2` on invalid bare `clear`)

---

## Cross-References

- [Overview](./readme.md)
- [Structure Summary](./03-structure.md)
- [Bug Recording Checklists & Gates](./04-bug-recording/008-bug-recording-checklists-and-gates.md)
- [Notifications Subsystem](./05-notifications/readme.md)
- [Notification Colors & Integration](./02-error-architecture/04-notification-colors.md)
