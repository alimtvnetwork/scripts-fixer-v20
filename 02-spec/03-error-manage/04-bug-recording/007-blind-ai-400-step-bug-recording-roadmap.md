# Blind-AI 400-Step Bug Recording Implementation Roadmap

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Scope:** Deterministic 400-Step Execution Blueprint (`Step 001`–`Step 400`) Across 9 Implementation Phases

---

## 1. Execution Overview & Phase Map

This roadmap decomposes the complete Bug Recorder subsystem — across full Split-DB/ZIP workflows and Lightweight Presentation/HTML Mode — into **400 atomic, ordered steps** (`Step 001` through `Step 400`). An autonomous Blind AI MUST execute phases sequentially, check every phase gate before advancing, keep every function `<= 15` lines with positive `is*`/`has*` booleans, and cite only repo-relative paths.

| Phase | Step Range | Count | Core Deliverable | Primary Spec Reference |
| :---: | :---: | :---: | :--- | :--- |
| **1** | `001`–`040` | 40 | SQLite Split-DB (`bugs.db` & `steps.db`), unified `CHECK` constraints, 7-state FSM, `18250`–`18260` types | [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) |
| **2** | `041`–`070` | 30 | PII & secret redaction pipeline across DOM inputs, logs, offline cache, HTML, and ZIP | [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §6 |
| **3** | `071`–`125` | 55 | Floating HUD (`rounded-[6px]`, `8px` clamp, note bar, export flip, monotonic timer, shield) | [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §2, [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §2 |
| **4** | `126`–`195` | 70 | DOM Event Interceptor & Presentation XPath/Source/Fn Mode (`006` 4/6/7-tier ladders) | [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §3, [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) |
| **5** | `196`–`240` | 45 | Dual-mode screenshot capture (locator ring + 10-step `<foreignObject>` + LRU RAM cache) | [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §5, [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §4 |
| **6** | `241`–`290` | 50 | Event Explorer (4-tier, `w-1.5` splitter, lightbox refocus), Previous Bugs modal, Replay (`0.5x/1x/2x/4x`) | [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §3, [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §5–§6 |
| **7** | `291`–`335` | 45 | Dual transport (`BACKEND_COMMAND_MAP` IPC + REST), `interceptedSafeInvoke`, stop-time hydration | [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §3.4, [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §2–§3 |
| **8** | `336`–`375` | 40 | ZIP packager, `AI_BUG_REPORT.md`, V6/V7/Smart prompts, `report.html`, and 18 CLI commands | [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §4–§5, [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) §5 |
| **9** | `376`–`400` | 25 | Cross-stack Go, Python, PHP/HTML adapters and automated CI/SQLite/TS verification gates | [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §6, [`008-bug-recording-checklists-and-gates.md`](./008-bug-recording-checklists-and-gates.md) |

---

## Phase 1: Schema & State Machine (`Step 001`–`Step 040`)

Reference: [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) & [`error-codes.json`](./error-codes.json).

- [ ] **Phase 1 Gate:** Both `bugs.db` and `steps.db` pass DDL creation with unified `CHECK` constraints (`hover`/`note` included) and FSM transition guards.

- [ ] **Step 001:** Create isolated storage directory policy targeting `.logs/recorded-bugs/` and ensure `.gitignore` excludes runtime `.db`, `.webp`, and `.zip` artifacts.
- [ ] **Step 002:** Define SQLite connection bootstrap helper applying `PRAGMA journal_mode = WAL;` on connection open.
- [ ] **Step 003:** Enforce `PRAGMA foreign_keys = ON;` on every SQLite connection before executing queries.
- [ ] **Step 004:** Enforce `PRAGMA busy_timeout = 5000;` on every SQLite connection to eliminate lock contention.
- [ ] **Step 005:** Author `BugStatusType` enum (`recorded`, `triaged`, `in_progress`, `fixed`, `verified`, `closed`, `reopened`).
- [ ] **Step 006:** Implement input normalization helper mapping legacy `'in-progress'` strings to `'in_progress'` at adapter ingress.
- [ ] **Step 007:** Author `BugSeverityType` enum (`low`, `medium`, `high`, `critical`) with default `'medium'`.
- [ ] **Step 008:** Author `BugPriorityType` enum (`p0`, `p1`, `p2`, `p3`) with default `'p2'`.
- [ ] **Step 009:** Author `BugEventType` enum (`click`, `input`, `navigation`, `error`, `api`, `roi`, `hover`, `note`).
- [ ] **Step 010:** Author `ScreenshotKindType` enum (`fullpage`, `diagram`, `viewport`, `crop`), rejecting `"fullscreen"`.
- [ ] **Step 011:** Create `bug_records` DDL in `bugs.db` with primary key `id`, `session_id`, `session_ref`, `title`, and `description`.
- [ ] **Step 012:** Add `CHECK (status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened'))` on `bugs.db.bug_records`.
- [ ] **Step 013:** Add `CHECK (severity IN ('low','medium','high','critical'))` and `CHECK (priority IN ('p0','p1','p2','p3'))` on `bugs.db.bug_records`.
- [ ] **Step 014:** Add positive integer boolean columns (`is_reproducible`, `has_network_trace`, `has_visual_snapshot`, `has_backend_trace`, `is_offline`, `is_archived`, `is_synced`) to `bug_records`.
- [ ] **Step 015:** Create indexes `idx_bug_records_status`, `idx_bug_records_session`, and `idx_bug_records_created`.
- [ ] **Step 016:** Create `bug_status_history` DDL in `bugs.db` with `FOREIGN KEY(bug_id) REFERENCES bug_records(id) ON DELETE CASCADE`.
- [ ] **Step 017:** Add unified `CHECK` constraints on `previous_status` and `new_status` in `bug_status_history`.
- [ ] **Step 018:** Create index `idx_bug_status_history_bug` on `bug_status_history(bug_id)`.
- [ ] **Step 019:** Create `bug_telemetry_events` DDL in `bugs.db` with monotonic `step_number` and `FOREIGN KEY(bug_id) ON DELETE CASCADE`.
- [ ] **Step 020:** Add `CHECK (event_type IN ('click','input','navigation','error','api','roi','hover','note'))` to `bugs.db.bug_telemetry_events`.
- [ ] **Step 021:** Add `CHECK (screenshot_kind IN ('fullpage','diagram','viewport','crop'))` to `bugs.db.bug_telemetry_events`.
- [ ] **Step 022:** Create composite index `idx_bug_events_bug_step` on `bug_telemetry_events(bug_id, step_number)`.
- [ ] **Step 023:** Author standalone `steps.db` DDL starting with `bundle_metadata` (`schema_version`, `bug_id`, `exported_at`, `exporter_tool`, `exporter_version`, `is_redacted`, `checksum_sha256`).
- [ ] **Step 024:** Replicate `bug_records`, `bug_status_history`, and `bug_telemetry_events` tables into `steps.db` with identical `CHECK` constraints.
- [ ] **Step 025:** Add `idx_slice_events_step` index on `steps.db.bug_telemetry_events(step_number)`.
- [ ] **Step 026:** Implement strict 7-state FSM transition table (`ALLOWED_BUG_TRANSITIONS`) matching `001` §2.3.
- [ ] **Step 027:** Enforce guard condition validators (`hasValidTelemetry`, `hasStepSequence`, `hasAssignedOwner`, `hasCommitHash`, `hasPassingRerun`, `hasVerificationLogs`, `hasRegressionReason`).
- [ ] **Step 028:** Reject disallowed status mutations with error code `18255` (`BUG-INVALID-STATUS-TRANSITION`).
- [ ] **Step 029:** Guarantee append-only writes to `bug_status_history` inside the same SQLite transaction as `UPDATE bug_records`.
- [ ] **Step 030:** Define `BugRecordDto` camelCase JSON envelope matching `bug_record.json`.
- [ ] **Step 031:** Define `StepEventDto` camelCase JSON envelope matching `step_event.json` with all 8 `eventType` values.
- [ ] **Step 032:** Define `BugBundleManifest` JSON Schema validator supporting optional `reportHtml` alongside `stepsDb`, `telemetryJson`, `aiReport`, `reproduceSh`, `reproducePs1`, and `screenshotsDir`.
- [ ] **Step 033:** Define `StepCoordinates` JSON validator requiring `clientX`, `clientY`, `viewportWidth`, `viewportHeight`, and optional `elementRect`.
- [ ] **Step 034:** Define `UserEnvironment` JSON validator requiring `screenWidth`, `screenHeight`, `pixelRatio`, and `locale`.
- [ ] **Step 035:** Define `BackendContext` JSON validator requiring `processId` and `transport` (`ipc`, `http`, `cli`).
- [ ] **Step 036:** Register all 11 error constants (`18250`–`18260`) as strongly-typed enum values synchronized with [`error-codes.json`](./error-codes.json).
- [ ] **Step 037:** Implement typed error constructor mapping `BUG_*` constants to wire symbols (`BUG-*`), HTTP statuses, and CLI exit codes `10`–`20`.
- [ ] **Step 038:** Enforce repository interface encapsulation so zero raw SQL strings appear outside repository modules.
- [ ] **Step 039:** Verify all leaf functions in schema/repository modules stay `<= 15` lines with zero nested `if` statements and no `os.Exit`.
- [ ] **Step 040:** Add unit test proving `bugs.db` and `steps.db` reject invalid `status`, `event_type`, and `screenshot_kind` values via SQLite `CHECK`.

---

## Phase 2: PII & Secret Redaction (`Step 041`–`Step 070`)

Reference: [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §6.

- [ ] **Phase 2 Gate:** Zero raw passwords, Bearer headers, JWTs, API keys, DB credentials, or unredacted emails leak into SQLite, offline cache, `report.html`, or ZIP bundles.

- [ ] **Step 041:** Implement `isSensitiveElement(el)` checking `[data-sensitive="true"]`, `input[type="password"]`, and `[autocomplete*="password"]`.
- [ ] **Step 042:** Suppress raw keystroke capture on sensitive inputs, substituting fixed placeholder `"[REDACTED_INPUT]"`.
- [ ] **Step 043:** Replace sensitive element `targetText` and `domContext` during draft construction before leaving the interceptor.
- [ ] **Step 044:** Implement ordered regex rule #1 scrubbing Bearer authorization headers to `$1[REDACTED_BEARER]`.
- [ ] **Step 045:** Implement ordered regex rule #2 scrubbing JWT tokens (`eyJ...`) to `[REDACTED_JWT]`.
- [ ] **Step 046:** Implement ordered regex rule #3 scrubbing API keys and PATs (`sk-`, `ghp_`, `gho_`, `AIza`, `xox*`) to `[REDACTED_KEY]`.
- [ ] **Step 047:** Implement ordered regex rule #4 scrubbing URL query parameters (`token`, `key`, `secret`, `password`, `apikey`, `access_token`, `auth`) to `$1[REDACTED]`.
- [ ] **Step 048:** Implement ordered regex rule #5 scrubbing DB/cache connection URI passwords (`postgres`, `mysql`, `mongodb`, `redis`) to `$1[REDACTED]$2`.
- [ ] **Step 049:** Implement configurable email address masking (`$1***$2`) enabled by default whenever `isRedacted = true`.
- [ ] **Step 050:** Create recursive deep-object scrubber (`redactSecretsDeep`) handling arbitrary object/array nesting depth (`> 8` levels) without stack overflow.
- [ ] **Step 051:** Implement `stripInlineBase64Deep` removing `data:image/` strings from persisted JSON envelopes and prompt strings.
- [ ] **Step 052:** Strip all 6 raw base64 image keys (`dataUrl`, `beforeDataUrl`, `afterDataUrl`, `fullScreenDataUrl`, `elementDataUrl`, `viewportDataUrl`) before persistence.
- [ ] **Step 053:** Preserve relative screenshot paths (`screenshots/step_NNN_*.webp`) intact during `stripInlineBase64Deep`.
- [ ] **Step 054:** Apply redaction pipeline to `target_text`, `dom_context`, `delta_data`, and `error_message` prior to SQLite insertion.
- [ ] **Step 055:** Apply redaction pipeline to `backend_trace` and `backend_context_json` during stop-time hydration.
- [ ] **Step 056:** Apply redaction pipeline to `user_environment` and `route` URL strings prior to persistence.
- [ ] **Step 057:** Apply redaction pipeline before writing `cat:recorder:offline_sessions` in browser storage.
- [ ] **Step 058:** Apply DOM visual masking (`value = '••••••••'` on password inputs; `filter: blur(6px)` on `[data-sensitive="true"]`) inside SVG clone builds.
- [ ] **Step 059:** Verify redaction executes before embedding `presentation-bug-data` JSON into standalone `report.html`.
- [ ] **Step 060:** Verify redaction executes before writing `telemetry.json`, `AI_BUG_REPORT.md`, and `steps.db` into ZIP archives.
- [ ] **Step 061:** Enforce `isRedacted = true` (`1`) provenance flag in `manifest.json` and `bundle_metadata` only after redaction completes.
- [ ] **Step 062:** Support explicit `--no-redact` opt-out strictly for authenticated local CLI diagnostics, marking `isRedacted = false` (`0`).
- [ ] **Step 063:** Compute SHA-256 digest of redacted `telemetry.json` and store into `steps.db.bundle_metadata.checksum_sha256`.
- [ ] **Step 064:** Sanitize filesystem paths across all redacted outputs to strip OS drive prefixes and enforce repo-relative paths.
- [ ] **Step 065:** Add localStorage `QuotaExceededError` pruning fallback capping retained sessions (`20` full metadata / `10` compact) without losing error states.
- [ ] **Step 066:** Guard against corrupted `cat:recorder:offline_sessions` JSON payloads by emitting `18256` (`BUG-OFFLINE-CACHE-CORRUPT`).
- [ ] **Step 067:** Add automated test injecting deep nested secrets (> 10 levels) and asserting zero secret tokens survive `redactSecretsDeep`.
- [ ] **Step 068:** Add automated test asserting short `data:image/png;base64,...` strings inside strings and all 6 keys are stripped cleanly.
- [ ] **Step 069:** Add automated test verifying `manifest.json` and `steps.db` record `isRedacted = true` and valid SHA-256 checksums.
- [ ] **Step 070:** Run PII/secret scanner over sample exported `report.html` and ZIP contents confirming zero unredacted leaks.

---

## Phase 3: Floating HUD (`Step 071`–`Step 125`)

Reference: [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §2 & [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §2.

- [ ] **Phase 3 Gate:** HUD renders with `rounded-[6px]`, `overflow-visible`, `8px` drag/resize clamping, bounded note bar, auto-flipping export menu, monotonic timer, and self-recording shield.

- [ ] **Step 071:** Scaffold `RecorderFloatingHud` root container with `data-recorder-hud="true"` and `data-audit-ignore="true"`.
- [ ] **Step 072:** Enforce strict `rounded-[6px]` corner radius on the HUD outer container, eliminating any `rounded-full` pill styling.
- [ ] **Step 073:** Set `overflow-visible` on the HUD root container so child dropdowns and popovers (`z-[10100]`) never clip.
- [ ] **Step 074:** Apply dark-glass HUD surface tokens (`bg-neutral-900/95`, `backdrop-blur-md`, hairline border, elevation shadow).
- [ ] **Step 075:** Add explicit drag handle element with `cursor-grab active:cursor-grabbing` and `aria-label`.
- [ ] **Step 076:** Implement `HudPosition` state (`{ x, y }`) initialized within viewport safe bounds.
- [ ] **Step 077:** Implement `clampHudPosition` pure helper enforcing mandatory `marginPx = 8` on all four viewport edges.
- [ ] **Step 078:** Handle edge case where viewport shrinks below HUD dimensions using `Math.max(minX, ...)` clamp safety.
- [ ] **Step 079:** Wire pointer drag lifecycle (`pointerdown`, `pointermove`, `pointerup`) updating clamped HUD coordinates smoothly.
- [ ] **Step 080:** Implement `bindHudResizeClamp` attaching passive `window.resize` listener to re-clamp HUD coordinates immediately.
- [ ] **Step 081:** Ensure `bindHudResizeClamp` returns cleanup callback invoked on component unmount.
- [ ] **Step 082:** Implement `MonotonicRecordingTimer` using `performance.now()` rather than wall-clock `Date.now()` drift.
- [ ] **Step 083:** Implement `MonotonicRecordingTimer.start()` resetting `startedAtMs`, `accumulatedMs`, and `pausedAtMs`.
- [ ] **Step 084:** Implement `MonotonicRecordingTimer.pause()` accumulating active elapsed ms and locking `pausedAtMs`.
- [ ] **Step 085:** Implement `MonotonicRecordingTimer.resume()` resetting segment start while preserving prior accumulated ms.
- [ ] **Step 086:** Implement `MonotonicRecordingTimer.getElapsedMs()` excluding paused duration intervals accurately.
- [ ] **Step 087:** Implement `MonotonicRecordingTimer.formatMMSS()` outputting zero-padded `MM:SS` with `tabular-nums`.
- [ ] **Step 088:** Render live active/paused recording indicator dot (`● REC` / `⏸ PAUSED`) beside the timer.
- [ ] **Step 089:** Render live `stepCount` badge updated atomically on every persisted step event.
- [ ] **Step 090:** Render live `errorCount` badge highlighting captured runtime/IPC errors (`> 0`).
- [ ] **Step 091:** Implement Pause / Resume toggle button (`isPaused`) wired to both timer and DOM interceptor suspension.
- [ ] **Step 092:** Implement Manual Snap button (`📸 Snap`) capturing an immediate high-priority viewport/fullpage screenshot.
- [ ] **Step 093:** Implement Note toggle button (`isNoteBarOpen`) opening an inline annotation bar directly attached to the HUD.
- [ ] **Step 094:** Implement `computeNoteBarBounds` computing `hasUpwardPlacement`, `hasRightAlignment`, and `maxWidthPx` (`200..360`).
- [ ] **Step 095:** Render inline note bar anchored above or below HUD based on `hasUpwardPlacement` without clipping offscreen.
- [ ] **Step 096:** Wire Note submit (`Enter` or button click) emitting a redacted `eventType: 'note'` step with monotonic `stepNumber`.
- [ ] **Step 097:** Implement Minimize / Expand chevron button (`isMinimized`) toggling between `42px` full bar and `28px` (`h-7`) compact badge.
- [ ] **Step 098:** Render minimized state strictly as `[06-bug] MM:SS [Expand ^]` with `rounded-[6px]` (no pill container).
- [ ] **Step 099:** Re-run `clampHudPosition` automatically after toggling minimize/expand so expanded HUD stays inside `8px` bounds.
- [ ] **Step 100:** Render Stop & Export dropdown trigger (`isExportMenuOpen`) at `z-[10100]`.
- [ ] **Step 101:** Implement `computeExportDropdownPlacement` auto-flipping vertical (`top`/`bottom`) and horizontal (`left`/`right`) orientation.
- [ ] **Step 102:** Populate Export dropdown actions: **Save & Inspect**, **Download ZIP**, **Export Presentation HTML (`report.html`)**, **Copy Smart Fix Prompt**, and **Copy V6 / V7 Prompt**.
- [ ] **Step 103:** Add optional Hover Capture toggle (`hasHoverCapture`) inside HUD settings popover (default `false`).
- [ ] **Step 104:** Add Presentation Lightweight Mode toggle (`isPresentationMode`) inside HUD settings popover.
- [ ] **Step 105:** Propagate `data-recorder-hud="true"` and `data-audit-ignore="true"` to all HUD portals, tooltips, and dropdown menus.
- [ ] **Step 106:** Add `data-recorder-modal="true"` and `data-audit-ignore="true"` to `EventExplorerModal`, `PreviousBugsModal`, and `BugReplayOverlay`.
- [ ] **Step 107:** Implement `isRecorderOwnedNode(target)` checking `[data-recorder-hud="true"], [data-recorder-modal="true"], [data-audit-ignore="true"]`.
- [ ] **Step 108:** Guard `RecorderFloatingHud` keyboard shortcuts (`Escape` closes note/export popovers without dismissing whole session).
- [ ] **Step 109:** Implement session start bookend step (`#01: Recording started`) capturing initial route and viewport snapshot.
- [ ] **Step 110:** Implement session stop bookend step (`#N: Recording stopped`) capturing final route and snapshot before hydration.
- [ ] **Step 111:** Add HUD integration with `MegaRecorderCol` / navbar menu trigger without creating duplicate start paths.
- [ ] **Step 112:** Persist HUD position preference safely across reloads via error-tracked storage helper (`trackWarning` on failure).
- [ ] **Step 113:** Ensure zero `captureException` modal popups occur from HUD rendering unless an explicit `BUG-*` failure triggers.
- [ ] **Step 114:** Verify accessibility attributes (`role="toolbar"`, `aria-label`, focus-visible outlines) across HUD controls.
- [ ] **Step 115:** Verify `@media (prefers-reduced-motion: reduce)` suppresses HUD pulse animations.
- [ ] **Step 116:** Write unit test for `clampHudPosition` covering top-left, bottom-right, and undersized viewports.
- [ ] **Step 117:** Write unit test for `computeNoteBarBounds` verifying upward flip near bottom edge and right align near right edge.
- [ ] **Step 118:** Write unit test for `computeExportDropdownPlacement` verifying all 4 corner flips.
- [ ] **Step 119:** Write unit test for `MonotonicRecordingTimer` proving paused intervals are excluded from `getElapsedMs()` and `formatMMSS()`.
- [ ] **Step 120:** Write unit test for `isRecorderOwnedNode` verifying clicks on HUD buttons, dropdown items, and modal children are ignored.
- [ ] **Step 121:** Write visual/DOM test asserting zero `rounded-full` classes exist on the HUD root shell.
- [ ] **Step 122:** Write visual/DOM test asserting `overflow-visible` is applied on the HUD root shell.
- [ ] **Step 123:** Write unit test verifying minimized HUD renders exact `h-7` (`28px`) compact badge layout.
- [ ] **Step 124:** Write integration test confirming window resize event triggers immediate HUD coordinate re-clamping.
- [ ] **Step 125:** Verify zero HUD controls register phantom steps during rapid Start -> Note -> Minimize -> Pause -> Resume -> Stop sequences.

---

## Phase 4: DOM Interceptor & Presentation XPath/Source/Fn Mode (`Step 126`–`Step 195`)

Reference: [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §3 & [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md).

- [ ] **Phase 4 Gate:** DOM interceptor captures all 8 event types with zero self-recording loops, and Presentation Mode resolves non-fabricated `file:line`, 6-tier `methodName`, and 7-tier `xpath`.

- [ ] **Step 126:** Implement `DomEventInterceptor` class lifecycle (`mount()` and `unmount()`) with clean listener teardown registry.
- [ ] **Step 127:** Implement capture-phase `click` listener ignoring `isRecorderOwnedNode(e.target)` and suppressed ROI drags (`< 350ms`).
- [ ] **Step 128:** Compute strictly monotonic step numbers (`getNextMonotonicStepNumber(events)`) preventing resets after sparse/pruned steps.
- [ ] **Step 129:** Render 64x64px cyan spring click ripple (`#06b6d4`, `600ms cubic-bezier(0.175, 0.885, 0.32, 1.275)`) and `Step #NN` badge at `z-[999999]`.
- [ ] **Step 130:** Implement `input` debounced listener (`300ms`) keyed per element via `WeakMap<Element, number>`.
- [ ] **Step 131:** Mask sensitive input values via `isSensitiveElement(el)` returning `"[REDACTED_INPUT]"` before draft emission.
- [ ] **Step 132:** Implement SPA `NavigationObserver` wrapping `history.pushState`, `history.replaceState`, and `window.popstate`.
- [ ] **Step 133:** Capture synchronous pre-navigation snapshot before route mutation and debounce post-navigation settle by `150ms`.
- [ ] **Step 134:** Restore original `history.pushState` and `history.replaceState` cleanly inside `unmount()`.
- [ ] **Step 135:** Mount `window.addEventListener('error', ...)` capturing `message`, `filename`, `lineno`, and `colno`.
- [ ] **Step 136:** Mount `window.addEventListener('unhandledrejection', ...)` normalizing Error and primitive rejection reasons.
- [ ] **Step 137:** Implement `error-stack-parser.ts` stripping `/@fs/`, `webpack:///`, origin URLs, and query cache-busters.
- [ ] **Step 138:** Filter internal frames (`node_modules`, `@vite`, `chunk-`, `@tanstack`) in `error-stack-parser.ts`.
- [ ] **Step 139:** Mount `MutationObserver` on `document.body` flagging `hasRecentMutation = true` only when `!isRecorderOwnedNode(record.target)`.
- [ ] **Step 140:** Implement optional `250ms` hover debouncer keyed by `${route}:${xpath}` restricted to interactive elements (`button, a, input, select, [role="button"]`).
- [ ] **Step 141:** Implement `resolveInteractiveTarget` ascending inner SVG/span nodes via `el.closest(...)` to semantic interactive targets.
- [ ] **Step 142:** Implement `RoiDragTracker` computing $\Delta x$, $\Delta y$, $\Delta w$, and $\Delta h$ with readable movement summary.
- [ ] **Step 143:** Record `lastRoiDragEndMs = performance.now()` on drag completion to suppress phantom trailing clicks within `350ms`.
- [ ] **Step 144:** Implement `ElementGeometry` extractor capturing bounding rect, padding, computed colors, and viewport edge distances.
- [ ] **Step 145:** Implement 8-tier `resolveCleanElementLabel` formatter (`formatAutomationIdToTitle`, `toTitleCase`, `sanitizeText`, `isValidLabel`).
- [ ] **Step 146:** Define `DYNAMIC_ID_PATTERN = /^(radix-|_radix|:r|headlessui-)/i` in `element-xpath-resolver.ts`.
- [ ] **Step 147:** Define `GENERIC_CONTAINER_IDS = new Set(['root', 'app', '__next', 'main-content', 'app-root'])`.
- [ ] **Step 148:** Implement `isDynamicId(id)` and `hasStaticDomId(el)` rejecting empty, dynamic, and generic container IDs.
- [ ] **Step 149:** Implement XPath Tier 1 (`data-automation-id` on element or closest ancestor).
- [ ] **Step 150:** Implement XPath Tier 2 (`data-instance-id` / `id^="instance-card-"` combined with child `data-action` or concise text).
- [ ] **Step 151:** Implement XPath Tier 3 (static DOM `id` on element or interactive ancestor `button[id], a[id], input[id], select[id], textarea[id], [role="button"][id]`).
- [ ] **Step 152:** Implement XPath Tier 4 (`data-action` on element or closest ancestor).
- [ ] **Step 153:** Implement XPath Tier 5 (`data-tour`, `data-testid`, plus `data-ui-name` / `data-ui-id` sub-tier).
- [ ] **Step 154:** Implement XPath Tier 6 (semantic interactive text on `button`, `a`, `span`, `label`, `[role="button"]`, `[role="tab"]`).
- [ ] **Step 155:** Implement XPath Tier 7 (structural fallback walking upward to nearest non-generic static-ID ancestor or `document.body`).
- [ ] **Step 156:** Implement `resolveXPathStrategy(el)` returning diagnostic strategy tag (`automation-id | id | action | tour | testid | structural`).
- [ ] **Step 157:** Define `ResolvedSourceInfo` (`file`, `line`, `fnName`, `isInferred`) in `source-context-helpers.ts`.
- [ ] **Step 158:** Define `IGNORED_STACK_PATTERNS` filtering recorder hooks, state stores, and bundled chunk paths.
- [ ] **Step 159:** Implement `normalizeStackSourcePath` normalizing slashes, stripping origins/queries, and returning repo-relative `src/...` paths.
- [ ] **Step 160:** Implement Source Tier 1 (`extractSourceLocationFromStack` / `parseStackLineLocation`) skipping `src/App.tsx` wrapper frames.
- [ ] **Step 161:** Implement Source Tier 2a (`walkFiberForSource` / `readFiberEntry`) inspecting `_debugSource.fileName` and `_debugSource.lineNumber`.
- [ ] **Step 162:** Implement Source Tier 2b inspecting static HTML `data-source-file` and `data-source-line` / `data-tsd-source` attributes.
- [ ] **Step 163:** Implement Source Tier 2c (`COMPONENT_FILE_MAP`) resolving mapped component file paths with strict `line: 0, isInferred: true`.
- [ ] **Step 164:** Implement Source Tier 3 (`resolveDomContainerSource` / `DOM_SELECTOR_MAP`) resolving container selectors with strict `line: 0, isInferred: true`.
- [ ] **Step 165:** Implement Source Tier 4 (`resolveRouteSource` / `ROUTE_FILE_MAP`) returning mapped route file or `{ file: '', line: 0, fnName: '', isInferred: true }`.
- [ ] **Step 166:** Verify zero non-zero line numbers are ever fabricated when stack frames and `_debugSource` are absent.
- [ ] **Step 167:** Implement `resolveMethodName` Tier 1 (`data-audit-method` attribute on element or closest ancestor).
- [ ] **Step 168:** Implement `resolveMethodName` Tier 2 (explicit `fallbackMethodName` argument).
- [ ] **Step 169:** Implement `resolveMethodName` Tier 3 (`stackInfo.fnName` filtering `'anonymous'` and extractor self-frames).
- [ ] **Step 170:** Implement `resolveMethodName` Tier 4 (`data-action` -> `${trigger}:${explicitAction}`).
- [ ] **Step 171:** Implement `resolveMethodName` Tier 5 (clean label -> `${trigger}:${kebabLabel}`).
- [ ] **Step 172:** Implement `resolveMethodName` Tier 6 (element tag fallback -> `${trigger}:${tagName}`).
- [ ] **Step 173:** Implement `buildComponentHierarchy` combining Route, Modal/Dialog, Instance Card, `data-audit-component`, and element label.
- [ ] **Step 174:** Implement `extractPresentationFixTarget` assembling `route`, `file`, `line`, `isInferred`, `methodName`, `xpath`, `componentHierarchy`, `tagName`, and `cleanLabel`.
- [ ] **Step 175:** Implement `formatPresentationSourceLine` formatting `[file:line](file#Lline)` only when `line > 0 && !isInferred`.
- [ ] **Step 176:** Implement `buildPresentationSmartPrompt` emitting compact Markdown prompt with zero base64 data URIs.
- [ ] **Step 177:** Wire Presentation Mode quick-copy action into HUD, Tier 3 Explorer, and static HTML embed script.
- [ ] **Step 178:** Track non-fatal Fiber/DOM inspection exceptions through `useErrorStore.getState().trackWarning(...)` (zero silent catches).
- [ ] **Step 179:** Truncate captured `domContext` strictly at `<= 1024` characters after sensitive masking.
- [ ] **Step 180:** Capture `coordinatesJson` (`clientX`, `clientY`, `viewportWidth`, `viewportHeight`, `elementRect`) on every pointer event.
- [ ] **Step 181:** Write unit tests asserting `isDynamicId` rejects `radix-:r1:`, `_radix_content_1`, `:r25:`, and `headlessui-dialog-panel-1`.
- [ ] **Step 182:** Write unit tests asserting `hasStaticDomId` rejects `root`, `app`, `__next`, `main-content`, and `app-root`.
- [ ] **Step 183:** Write unit tests exercising all 7 tiers of `computeDeterministicXPath`.
- [ ] **Step 184:** Write unit tests exercising all 4 tiers of `resolveAuthenticSourceLocation` and verifying `isInferred: true` when `line === 0`.
- [ ] **Step 185:** Write unit tests exercising all 6 tiers of `resolveMethodName`.
- [ ] **Step 186:** Write unit tests for `extractPresentationFixTarget` and `buildPresentationSmartPrompt` asserting zero fabricated `#L1` links.
- [ ] **Step 187:** Write unit tests for `DomEventInterceptor` click/input/ROI suppression (`< 350ms` suppressed, `>= 350ms` captured).
- [ ] **Step 188:** Write unit tests for `NavigationObserver` verifying `150ms` debounce and route history preservation.
- [ ] **Step 189:** Write unit tests for `250ms` hover deduplication (`${route}:${xpath}`).
- [ ] **Step 190:** Write unit tests for `MutationObserver` ignoring recorder-owned DOM mutations.
- [ ] **Step 191:** Write unit tests for `error-stack-parser.ts` verifying cleaning of `/@fs/` and `webpack:///` prefixes.
- [ ] **Step 192:** Write unit tests for `resolveCleanElementLabel` formatting `account-refresh-btn` -> `Account Refresh`.
- [ ] **Step 193:** Verify static HTML presentation fixture (`data-source-file` + `data-source-line`) resolves exact link without React runtime.
- [ ] **Step 194:** Verify static HTML element without `data-source-line` resolves `line: 0, isInferred: true`.
- [ ] **Step 195:** Confirm `DomEventInterceptor` unmounts cleanly with zero leaked global listeners or timers.

---

## Phase 5: Dual-Mode Screenshot & Cache (`Step 196`–`Step 240`)

Reference: [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §5 & [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §4.

- [ ] **Phase 5 Gate:** Screenshots capture without `getDisplayMedia`, execute all 10 `<foreignObject>` sanitization/fallback steps, tag honest `ScreenshotKindType`, and bound RAM cache at `100` entries.

- [ ] **Step 196:** Ban `navigator.mediaDevices.getDisplayMedia` across the entire recorder codebase (enforced by linter gate).
- [ ] **Step 197:** Capture synchronous Phase 0ms click/element coordinates (`clientX`, `clientY`, `elementRect`) before DOM mutation.
- [ ] **Step 198:** Implement `drawRedLocatorRing` rendering `#ef4444` 32px locator circle with 2px stroke at scaled target coordinates.
- [ ] **Step 199:** Implement Step 1 of `<foreignObject>` pipeline: clone `document.documentElement`, apply XHTML namespace, scale to `MAX_CAPTURE_SIDE = 3840`.
- [ ] **Step 200:** Implement Step 2: remove `[data-recorder-hud="true"]`, `[data-recorder-modal="true"]`, `<script>`, `<noscript>`, `<iframe>`, and external `<link rel="stylesheet">`.
- [ ] **Step 201:** Mask `input[type="password"]` (`••••••••`) and `[data-sensitive="true"]` (`filter: blur(6px)`) inside the clone.
- [ ] **Step 202:** Implement Step 3: `pruneHeavyOffscreenSubtrees` removing collapsed/hidden nodes that bloat `XMLSerializer`.
- [ ] **Step 203:** Implement Step 4: `replaceViewportRelativeHeights` freezing `.h-screen`, `.min-h-screen`, `#root`, `header`, `main`, and `section` pixel heights.
- [ ] **Step 204:** Implement Step 5: `inlineDocumentStyles` reading same-origin `cssRules`, stripping `@font-face` and external `url(...)`, and caching stylesheet text by sheet count.
- [ ] **Step 205:** Route cross-origin stylesheet `SecurityError` catches through `trackWarning` (never silent empty catches).
- [ ] **Step 206:** Implement Step 6: `substituteCanvasBitmaps` replacing live `<canvas>` elements with `<img>` PNG data URLs.
- [ ] **Step 207:** Implement Step 7: `syncFormElements` copying current `<input>`, `<textarea>`, `checked`, and `<select>` values into DOM attributes.
- [ ] **Step 208:** Implement Step 8: `sanitizeImagesForSvg` inlining same-origin `<img>` assets and replacing cross-origin `<img>` tags to avoid canvas tainting.
- [ ] **Step 209:** Implement Step 9: serialize XML, wrap in `<svg><foreignObject>`, and load into `Image` bounded by `RASTER_TIMEOUT_MS` (`5000ms`–`10000ms`).
- [ ] **Step 210:** Implement Step 10: `hasRenderedContent` sampling 10x10 pixel grid below header (`>= 2%` non-background threshold).
- [ ] **Step 211:** Implement `captureViewportCanvasFallback` rendering honest `"diagram"` / `"viewport"` canvas fallback on collapse, timeout, or error.
- [ ] **Step 212:** Emit `18260` (`BUG-SVG-RASTERIZATION-FAILED`) via `trackWarning` whenever rasterization falls back.
- [ ] **Step 213:** Enforce strict `ScreenshotKindType` (`fullpage`, `diagram`, `viewport`, `crop`), banning `"fullscreen"` on synthetic outputs.
- [ ] **Step 214:** Support paired `before` and `after` screenshot capture around clicks, ROI drags, and SPA navigations.
- [ ] **Step 215:** Implement `resolveEventShotId(stepNumber, explicitId, fallbackToken)` preventing static `"snap"` ID collisions across steps.
- [ ] **Step 216:** Implement `RamScreenshotCache` LRU store bounded at `maxEntries = 100`.
- [ ] **Step 217:** Key `RamScreenshotCache` entries strictly by `${stepId}:before` and `${stepId}:after`.
- [ ] **Step 218:** Implement `get()` recency promotion and `set()` oldest-entry eviction in `RamScreenshotCache`.
- [ ] **Step 219:** Implement `clear()` freeing all cached object URLs / data strings on session reset.
- [ ] **Step 220:** Implement `resolveSnapshotUrlFromSources` honoring `hasScreenshot === false` guard (skipping disk reads cleanly).
- [ ] **Step 221:** Order snapshot loading fallback: RAM cache -> binary disk read (`readBytes`) -> base64 IPC (`readBase64`) -> `isUnavailable: true` + `trackWarning`.
- [ ] **Step 222:** Ban `convertFileSrc` URLs in `EventSnapshotPreview`, keeping image loading portable across desktop and web.
- [ ] **Step 223:** Persist screenshot files to `.logs/recorded-bugs/<session-id>/screenshots/step-NN-before.webp` (or `.png`) with repo-relative paths.
- [ ] **Step 224:** Implement binary-adjacent fallback path (`bug-reports/<sequence>-<date>/screenshots/`) when running outside a Git repository.
- [ ] **Step 225:** Guarantee more than 10 screenshot metadata entries persist without truncation (`persistStoredPreviousSessions` retains all screenshot refs).
- [ ] **Step 226:** Cap oversized screenshot inline buffers during storage serialization without losing step path links.
- [ ] **Step 227:** Add unit test verifying `RamScreenshotCache` evicts entry #1 when entry #101 is inserted.
- [ ] **Step 228:** Add unit test verifying `resolveEventShotId` produces distinct `shot-{stepNumber}-{token}` IDs.
- [ ] **Step 229:** Add unit test verifying `resolveSnapshotUrlFromSources` makes zero disk calls when `hasScreenshot` is `false`.
- [ ] **Step 230:** Add unit test verifying `resolveSnapshotUrlFromSources` calls `trackWarning` and returns `isUnavailable: true` when disk and base64 both fail.
- [ ] **Step 231:** Add unit test verifying `sanitizeCssRulesForSvg` strips `@font-face` and external `url(...)` while keeping `data:` URIs.
- [ ] **Step 232:** Add unit test verifying `<script>`, `<iframe>`, and `[data-recorder-hud="true"]` are absent from serialized `<foreignObject>` XML.
- [ ] **Step 233:** Add unit test verifying `hasRenderedContent` detects blank/collapsed `< 2%` renders and triggers fallback.
- [ ] **Step 234:** Add unit test verifying `full-page-capture.ts` never calls `getDisplayMedia`.
- [ ] **Step 235:** Add unit test verifying `persistStoredPreviousSessions` retains `14+` screenshot metadata records with zero `data:image/` strings.
- [ ] **Step 236:** Verify `step_004_before.webp` and `step_004_after.webp` path formatting matches `001` §4.2.
- [ ] **Step 237:** Verify locator ring coordinates scale proportionally when page dimensions exceed `MAX_CAPTURE_SIDE = 3840`.
- [ ] **Step 238:** Verify `@media (prefers-reduced-motion: reduce)` does not suppress authentic snapshot capture.
- [ ] **Step 239:** Verify `has_visual_snapshot` and `has_visual_diff` flags update accurately on `bug_records` and `bug_telemetry_events`.
- [ ] **Step 240:** Run E2E screenshot capture & cache test suite confirming 100% pass.

---

## Phase 6: Event Explorer & Replay (`Step 241`–`Step 290`)

Reference: [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §3 & [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §5–§6.

- [ ] **Phase 6 Gate:** `EventExplorerModal` enforces `w-1.5` splitter, 4-tier layout, lightbox focus restoration, `PreviousBugsModal` filtering, and `BugReplayOverlay` at `0.5x/1x/2x/4x` speeds.

- [ ] **Step 241:** Scaffold `EventExplorerModal` with `data-recorder-modal="true"` and `data-audit-ignore="true"`.
- [ ] **Step 242:** Render left-pane step timeline table with explicit row attribute `[data-step-row="${stepNumber}"]` and `tabIndex={-1}`.
- [ ] **Step 243:** Enforce permanent fixed vertical splitter width `w-1.5` (`6px`) between timeline and inspector panes.
- [ ] **Step 244:** Ban any dynamic hover width classes (`hover:w-2`, `-ml-0.5`) on the splitter to guarantee zero layout jitter.
- [ ] **Step 245:** Render right-pane Tier 1 (Backend Trace): IPC/HTTP command, `interceptedSafeInvoke` handler, `sourceFile:lineNumber`, caller source, `durationMs`, and status badge.
- [ ] **Step 246:** Render right-pane Tier 2 (Visual Snapshot): `[ Before ]` | `[ After ]` toggle pill, `#ef4444` 32px locator ring overlay, and relative path copy button.
- [ ] **Step 247:** Render footer label `"Snap #N"` without misleading `"X / Y"` slash truncation.
- [ ] **Step 248:** Add `[◀ Prev]` and `[Next ▶]` buttons inside Tier 2 for sequential visual walkthroughs.
- [ ] **Step 249:** Implement full-screen `FullPreviewModal` (Lightbox) triggered by clicking the snapshot preview.
- [ ] **Step 250:** Handle `onError` gracefully on lightbox `<img>` via `hasLoadError` fallback card (no broken icon).
- [ ] **Step 251:** Cache `activeStepNumber` before opening Lightbox and focus `[data-step-row="${activeStepNumber}"]` via `requestAnimationFrame` on close.
- [ ] **Step 252:** Emit `18259` (`BUG-LIGHTBOX-FOCUS-LOST`) via `trackWarning` if target step row cannot receive focus after Lightbox unmount.
- [ ] **Step 253:** Render right-pane Tier 3 (DOM Context): tag name, `targetSelector`, `targetXpath`, `methodName`, `componentHierarchy`, and sanitized `domContext` (`<= 1024` chars).
- [ ] **Step 254:** Add one-click **Copy Presentation Smart Fix** button directly inside Tier 3 using `buildPresentationSmartPrompt`.
- [ ] **Step 255:** Render right-pane Tier 4 (Raw JSON Telemetry): monospace syntax-highlighted `step_event.json` with one-click copy button.
- [ ] **Step 256:** Implement per-step Copy Surgical AI Prompt button generating targeted fix prompt with 2-step blast radius and pipe-free `agm bug event <id> <step>`.
- [ ] **Step 257:** Scaffold `PreviousBugsModal` reading local SQLite `bugs.db` merged synchronously with `cat:recorder:offline_sessions`.
- [ ] **Step 258:** Implement 3-stage local-first loader (Stage 1 local paint -> Stage 2 deduped facade merge -> Stage 3 async backend enrichment).
- [ ] **Step 259:** Add status filter (`recorded`, `triaged`, `in_progress`, `fixed`, `verified`, `closed`, `reopened`) and severity filter (`low`, `medium`, `high`, `critical`) to `PreviousBugsModal`.
- [ ] **Step 260:** Add real-time search across session ID, slug, title, and active route in `PreviousBugsModal`.
- [ ] **Step 261:** Add inline session `slug` editing persisted locally and synchronized via triage/update API.
- [ ] **Step 262:** Add row actions: **Inspect**, **Export ZIP**, **Export HTML (`report.html`)**, **Copy Prompt (V6 / V7 / Smart)**, and **Replay**.
- [ ] **Step 263:** Implement `BugReplayOverlay` at fixed `z-[10050]` with semi-transparent backdrop (`rgba(2, 6, 23, 0.72)`) and target spotlight cutout.
- [ ] **Step 264:** Define `ReplaySpeedType = 0.5 | 1 | 2 | 4` and `REPLAY_SPEED_OPTIONS` (`0.5x`, `1x`, `2x`, `4x`).
- [ ] **Step 265:** Implement `computeReplayStepDelayMs(rawDurationMs, speed)` clamped to minimum `50ms`.
- [ ] **Step 266:** Render replay toolbar (`[◀ Prev]`, `[▶ Play / ⏸ Pause]`, `[Next ▶]`, `[✕ Abort]`) and speed dropdown (`0.5x`, `1x`, `2x`, `4x`).
- [ ] **Step 267:** Display active step badge (`Step K / N`) and human-readable directive (`formatHumanActionInstruction`) inside replay banner.
- [ ] **Step 268:** Position synthetic red animated target ring at `(clientX, clientY)` during active step highlight.
- [ ] **Step 269:** Implement element lookup cascade during replay: `document.querySelector(targetSelector)` followed by XPath evaluation (`document.evaluate`).
- [ ] **Step 270:** Enforce `3000ms` bounded wait polling for dynamic target elements during replay.
- [ ] **Step 271:** Implement Missing Element Fallback: if target remains `null` after `3000ms`, pause replay, show non-blocking warning banner with selector/XPath, and offer **Skip Step** or **Abort**.
- [ ] **Step 272:** Record divergence diagnostic and return `18253` (`BUG-RERUN-FAILED`) when headless verification replay fails.
- [ ] **Step 273:** Implement `selectedConversation.instance_id` strict target scoping for Prompt Tree rerun nudges (banning fallback to `'default'`).
- [ ] **Step 274:** Implement 10-variation dynamic middle text rotation (`(startIdx + round - 1) % 10`) in rerun prompt builder.
- [ ] **Step 275:** Ensure UI/CLI ID sets remain identical (`ID_UI === ID_CLI`) between `PreviousBugsModal` and `agm bug list` / `gitmap bug list`.
- [ ] **Step 276:** Ensure timestamps format consistently in ISO-8601 UTC on storage while localizing strictly in UI display helpers.
- [ ] **Step 277:** Connect `ErrorAlert` escalations to `ErrorModal` (`../05-notifications/readme.md`) when replay or explorer actions emit `AppError`.
- [ ] **Step 278:** Verify keyboard navigation (`ArrowUp`/`ArrowDown` between steps, `Escape` closing lightbox/modal cleanly).
- [ ] **Step 279:** Write test asserting `EventExplorerModal` vertical splitter has `w-1.5` and zero `hover:w-2` classes.
- [ ] **Step 280:** Write test asserting Lightbox dismissal restores focus to `[data-step-row="${stepNumber}"]` rather than resetting to Step 1.
- [ ] **Step 281:** Write test asserting `PreviousBugsModal` renders local records immediately even when backend enrichment fails.
- [ ] **Step 282:** Write test verifying `computeReplayStepDelayMs` returns `800`, `400`, `200`, `100` for `400ms` across `0.5x`, `1x`, `2x`, `4x` speeds.
- [ ] **Step 283:** Write test verifying Missing Element Fallback pauses at `3000ms` and exposes **Skip Step** / **Abort** without throwing uncaught error.
- [ ] **Step 284:** Write test verifying dynamic middle text rotation cycles smoothly across rounds `1..11`.
- [ ] **Step 285:** Write test verifying per-step copy prompt contains `agm bug event <id> <step>` with zero shell pipe characters.
- [ ] **Step 286:** Write test verifying `EventExplorerModal` renders all 4 inspector tiers in exact top-to-bottom order.
- [ ] **Step 287:** Write test verifying `[ Before ]` | `[ After ]` toggle reads `${stepId}:before` and `${stepId}:after` cleanly.
- [ ] **Step 288:** Write test verifying `PreviousBugsModal` status and severity filters match SQLite `CHECK` enum values.
- [ ] **Step 289:** Write test verifying `BugReplayOverlay` renders at `z-[10050]` and carries `data-recorder-modal="true"`.
- [ ] **Step 290:** Run UI Explorer and Replay test suite confirming 100% green execution.

---

## Phase 7: Dual Transport IPC/REST & Backend Hydration (`Step 291`–`Step 335`)

Reference: [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §3.4 & [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §2–§3.

- [ ] **Phase 7 Gate:** `BACKEND_COMMAND_MAP` routes identically over IPC and HTTP REST, `interceptedSafeInvoke` captures caller attribution, and `bug:stop` hydrates windowed backend logs.

- [ ] **Step 291:** Implement `BACKEND_COMMAND_MAP` registry covering all 10 logical commands (`bug:start` through `bug:verify`).
- [ ] **Step 292:** Implement runtime transport selector choosing Desktop IPC when Tauri/Electron bridge is present, else HTTP REST `/api/v1/bugs/...`.
- [ ] **Step 293:** Implement `BACKEND_COMMAND_ATTRIBUTION` mapping IPC/HTTP commands to exact backend function, repo-relative source file, and line number.
- [ ] **Step 294:** Implement `interceptedSafeInvoke<T>` wrapping `rawInvoke` with `performance.now()` timing and caller context attribution.
- [ ] **Step 295:** Sanitize request payloads (`sanitizePayload`) inside `interceptedSafeInvoke` prior to tracing to prevent secret leakage.
- [ ] **Step 296:** Route `interceptedSafeInvoke` failures to `onError` (`captureException` / `trackWarning`) and return typed `{ isSuccess: false, statusCode }` envelope.
- [ ] **Step 297:** Implement backend `POST /api/v1/bugs/sessions` (`bug_record_start`) creating initial `bug_records` and `bug_status_history` rows transactionally.
- [ ] **Step 298:** Implement backend `POST /api/v1/bugs/{bugId}/steps` (`bug_record_append_step`) validating `event_type` and `screenshot_kind` enums.
- [ ] **Step 299:** Decode optional base64 step snapshots on the backend and write `.webp`/`.png` files under `.logs/recorded-bugs/<id>/screenshots/`.
- [ ] **Step 300:** Increment `bug_records.step_count` and update `has_visual_snapshot` atomically on step append.
- [ ] **Step 301:** Implement backend `POST /api/v1/bugs/{bugId}/stop` (`bug_record_stop`) initiating stop-time telemetry hydration.
- [ ] **Step 302:** Query backend structured log ring-buffer / session log file within `[created_at - 2000ms, stopTime + 2000ms]` window.
- [ ] **Step 303:** Match log entries and IPC/HTTP traces to each recorded step by timestamp overlap and `route`.
- [ ] **Step 304:** Populate `bug_telemetry_events.backend_context_json` (`processId`, `instanceId`, `projectPath`, `transport`, `commandName`, `httpMethod`, `httpStatus`, `durationMs`, `recentLogs`, `activePromptSummary`).
- [ ] **Step 305:** Set `has_backend_trace = 1` on `bug_records` when one or more steps receive hydrated backend logs or traces.
- [ ] **Step 306:** Execute PII/secret redactor (`001` §6) across all newly hydrated `backend_context_json` and `backend_trace` payloads before commit.
- [ ] **Step 307:** Return `{ isSuccess: true, data: { bugRecord, hydratedCount } }` from `bug:stop`.
- [ ] **Step 308:** Implement `GET /api/v1/bugs` (`bug_record_list`) filtering by `status`, `severity`, and `limit` ordered by `created_at DESC`.
- [ ] **Step 309:** Implement `GET /api/v1/bugs/{bugId}` (`bug_record_get`) returning `{ record, steps, history }` with `steps` ordered `ASC`.
- [ ] **Step 310:** Implement `PATCH /api/v1/bugs/{bugId}/status` (`bug_record_triage`) normalizing `in-progress` -> `in_progress` and enforcing FSM transition rules.
- [ ] **Step 311:** Return HTTP 409 + code `18255` (`BUG-INVALID-STATUS-TRANSITION`) on illegal FSM transitions.
- [ ] **Step 312:** Implement `POST /api/v1/bugs/{bugId}/export` (`bug_record_export_zip`) invoking redacted ZIP bundler.
- [ ] **Step 313:** Implement `POST /api/v1/bugs/{bugId}/export/html` (`bug_record_export_html`) invoking standalone `report.html` builder.
- [ ] **Step 314:** Implement `POST /api/v1/bugs/{bugId}/rerun` (`bug_record_rerun`) executing deterministic replay at requested `speed`.
- [ ] **Step 315:** Implement `POST /api/v1/bugs/{bugId}/verify` (`bug_record_verify`) asserting zero reproduction and returning `{ isPassed, failedStep? }`.
- [ ] **Step 316:** Implement `online` window event listener flushing `cat:recorder:offline_sessions` to `POST /api/v1/bugs/sessions` while retaining `is_offline = 1`.
- [ ] **Step 317:** Handle offline sync errors by emitting `18251` / `18256` without deleting un-synced local offline records.
- [ ] **Step 318:** Enforce 450MB workspace quota check prior to Supabase upload, returning `18254` (`BUG-STORAGE-QUOTA-EXCEEDED`) on overflow.
- [ ] **Step 319:** Enforce automated 14-day TTL eviction for `closed` records in both local storage and remote Supabase sync.
- [ ] **Step 320:** Ensure every HTTP response conforms to the Universal Response Envelope (`02-error-architecture/05-response-envelope/`).
- [ ] **Step 321:** Write unit tests verifying `BACKEND_COMMAND_MAP` resolves all 10 keys for both IPC and REST modes.
- [ ] **Step 322:** Write unit tests verifying `interceptedSafeInvoke` records `handler`, `sourceFile`, `lineNumber`, `durationMs`, and `callerSource` on both success and failure.
- [ ] **Step 323:** Write integration test verifying `bug:stop` hydrates `±2000ms` log window entries into `backend_context_json`.
- [ ] **Step 324:** Write integration test verifying hydrated `backend_context_json` masks Bearer tokens and API keys before SQLite commit.
- [ ] **Step 325:** Write integration test verifying `bug:triage` rejects `recorded -> verified` with code `18255`.
- [ ] **Step 326:** Write integration test verifying `bug:triage` normalizes `in-progress` to `in_progress` and logs `bug_status_history`.
- [ ] **Step 327:** Write test verifying offline reconnect sync preserves `is_offline = 1` in SQLite.
- [ ] **Step 328:** Write test verifying 450MB quota overflow rejects cloud sync cleanly with `18254` without dropping local SQLite rows.
- [ ] **Step 329:** Write test verifying 14-day TTL prune deletes only `closed` bugs older than 14 days.
- [ ] **Step 330:** Write test verifying `bug_record_append_step` rejects invalid `eventType` values cleanly.
- [ ] **Step 331:** Write test verifying `bug_record_append_step` emits `18257` if stream channel aborts mid-recording.
- [ ] **Step 332:** Write test verifying backend endpoints return JSON errors (never raw HTML error pages) on validation errors.
- [ ] **Step 333:** Verify `safeInvoke` and HTTP client transport share identical DTO serialization contracts.
- [ ] **Step 334:** Verify zero SQLite write lock (`SQLITE_BUSY`) errors under concurrent step append bursts.
- [ ] **Step 335:** Run backend transport and hydration integration tests confirming 100% pass.

---

## Phase 8: ZIP/MD/HTML Bundle & CLI (`Step 336`–`Step 375`)

Reference: [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §4–§5 & [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) §5.

- [ ] **Phase 8 Gate:** Exported ZIP bundles, `AI_BUG_REPORT.md`, standalone `report.html`, and all 18 `agm bug` / `gitmap bug` CLI commands pass schema, redaction, and parity checks.

- [ ] **Step 336:** Implement PKZIP 2.0 archive builder (`createZipArchive`) generating valid local headers (`0x04034b50`), CRC32, and central directory.
- [ ] **Step 337:** Generate redacted `steps.db` slice containing only `bundle_metadata` and target `bug_id` rows across all 3 core tables.
- [ ] **Step 338:** Generate redacted `telemetry.json` containing master `BugRecord` plus ordered `StepEvent` array.
- [ ] **Step 339:** Generate `manifest.json` validated against `BugBundleManifest` JSON Schema Draft 2020-12 (`001` §4.3).
- [ ] **Step 340:** Generate `AI_BUG_REPORT.md` including metadata table, human directives (`formatHumanActionInstruction`), errors, and V6/V7 prompt block.
- [ ] **Step 341:** Generate `reproduce.sh` with strict UNIX LF (`\n`) line endings running `sqlite3 steps.db` and `agm bug verify`.
- [ ] **Step 342:** Generate `reproduce.ps1` running cross-platform PowerShell verification against `steps.db` and `manifest.json`.
- [ ] **Step 343:** Generate `reproduce.bat` wrapper invoking `powershell -ExecutionPolicy Bypass -File reproduce.ps1`.
- [ ] **Step 344:** Include all step `before` / `after` `.webp`/`.png` files under `screenshots/` inside the ZIP archive with matching relative links.
- [ ] **Step 345:** Implement standalone `report.html` generator (`006` §5.2) with inline `--ui-*` dark-glass CSS and zero external resources.
- [ ] **Step 346:** Embed redacted `presentation-bug-data` JSON safely inside `report.html` escaping `</script>` tokens (`<\/`).
- [ ] **Step 347:** Implement interactive "Copy Smart Fix Prompt" and step filter script inside `report.html`.
- [ ] **Step 348:** Implement V6 (`generateV6LetterlyPrompt`), V7 (`generateV7LetterlyPrompt`), and per-step (`generateStepFixPrompt`) prompt builders.
- [ ] **Step 349:** Enforce canonical 3-tier attachment links, clean single divider `------######------`, zero base64 strings, and zero pipe chars in CLI hints.
- [ ] **Step 350:** Implement CLI subcommand `record` (`--route`, `--title`, `--severity`, `--json`).
- [ ] **Step 351:** Implement CLI subcommand `list` (`--status`, `--severity`, `--limit`, `--json`) sorted by `created_at DESC`.
- [ ] **Step 352:** Implement CLI subcommand `show` (`<bugId>`, `--json`) supporting flexible session resolution (`latest`, ID suffix, slug, sequence number).
- [ ] **Step 353:** Implement CLI subcommand `steps` (`<bugId>`, `--from`, `--to`, `--json`) ordered by `step_number ASC`.
- [ ] **Step 354:** Implement CLI subcommand `logs` (`<bugId>`, `--step`, `--level`, `--json`) rendering hydrated `recentLogs`.
- [ ] **Step 355:** Implement CLI subcommand `urls` (`<bugId>`, `--json`) emitting unique visited routes chronologically.
- [ ] **Step 356:** Implement CLI subcommand `errors` (`<bugId>`, `--json`) filtering steps with errors or error codes.
- [ ] **Step 357:** Implement CLI subcommand `audit` (`<bugId>`, `--json`) checking schema conformance, redaction, and orphan screenshots.
- [ ] **Step 358:** Implement CLI subcommand `screenshot` (`<bugId> <stepNumber>`, `--variant before|after`, `--base64`, `--open`).
- [ ] **Step 359:** Implement CLI subcommand `md` (`<bugId>`, `--prompt v6|v7|smart`, `--out`) emitting Markdown report or Smart Fix prompt.
- [ ] **Step 360:** Implement CLI subcommand `diff` (`<bugIdA> <bugIdB>`, `--json`) comparing steps, routes, and error codes.
- [ ] **Step 361:** Implement CLI subcommand `triage` (`<bugId>`, `--status`, `--priority`, `--severity`, `--reason`) enforcing FSM transitions.
- [ ] **Step 362:** Implement CLI subcommand `export` (`<bugId>`, `--zip | --html`, `--out`, `--no-redact`).
- [ ] **Step 363:** Implement CLI subcommand `import` (`<zipPath>`, `--json`) validating `manifest.json` + `steps.db` before ingesting into `bugs.db`.
- [ ] **Step 364:** Implement CLI subcommand `prune` (`--days 14`, `--status closed`, `--dry-run`).
- [ ] **Step 365:** Implement CLI subcommand `rerun` (`<bugId>`, `--speed 0.5x|1x|2x|4x`, `--headless`, `--json`).
- [ ] **Step 366:** Implement CLI subcommand `verify` (`<bugId | --bundle manifest.json>`, `--headless`, `--json`) returning exit `0` or `18253`.
- [ ] **Step 367:** Ensure every CLI command emits machine-readable `--json` output and maps failures to codes `18250`–`18260`.
- [ ] **Step 368:** Write unit test verifying `createZipArchive` outputs valid PKZIP header `0x04034b50` containing all mandatory files.
- [ ] **Step 369:** Write unit test verifying `reproduce.sh` uses UNIX LF (`\n`) with zero `\r\n` bytes.
- [ ] **Step 370:** Write unit test verifying `export --html` emits valid HTML5 containing zero external `http://` or `https://` `<script>`/`<link>` tags.
- [ ] **Step 371:** Write test verifying `md --prompt smart` matches `buildPresentationSmartPrompt` output identically.
- [ ] **Step 372:** Write test verifying `import` rejects tampered ZIP bundles missing `manifest.json` or `steps.db` with `18252`.
- [ ] **Step 373:** Write test verifying `list --json` and UI `PreviousBugsModal` return identical bug ID sets.
- [ ] **Step 374:** Write test verifying `rerun --speed 2x` executes scaled step delays and reports exact `failedStep` on divergence.
- [ ] **Step 375:** Run CLI and bundle packaging test suite confirming 100% pass.

---

## Phase 9: Cross-Stack Go/Python/PHP & Gates (`Step 376`–`Step 400`)

Reference: [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §6 & [`008-bug-recording-checklists-and-gates.md`](./008-bug-recording-checklists-and-gates.md).

- [ ] **Phase 9 Gate:** Go, Python, and PHP/HTML adapters pass conformance checks and all repository verification gates exit `0`.

- [ ] **Step 376:** Implement Go `BugRepository` interface (`CreateRecord`, `AppendStep`, `TransitionStatus`, `HydrateBackendContext`, `ExportSliceDB`, `ExportHTMLReport`).
- [ ] **Step 377:** Ensure every Go repository and handler function returns `*apperror.AppError` / `result.Wrap[T]` (`18250`–`18260`) without calling `os.Exit`.
- [ ] **Step 378:** Implement Go enum-driven `BugRecordActionType` exhaustive switch dispatcher with discrete handlers `<= 15` lines.
- [ ] **Step 379:** Implement Python FastAPI adapter with `open_bugs_db()` context manager applying `WAL`, `foreign_keys = ON`, and `busy_timeout = 5000`.
- [ ] **Step 380:** Implement Python rollback-on-exception and typed error envelope serialization (`No Silent Errors`).
- [ ] **Step 381:** Implement PHP `BugRecorderStore` PDO SQLite adapter applying `WAL`, `foreign_keys = ON`, and `busy_timeout = 5000`.
- [ ] **Step 382:** Implement vanilla JS embed script (`DomEventInterceptor` + `extractPresentationFixTarget` + HUD) for static PHP/HTML pages.
- [ ] **Step 383:** Verify PHP/HTML embed carries `data-recorder-hud="true"` and `data-audit-ignore="true"` on root controls.
- [ ] **Step 384:** Verify PHP/HTML endpoints emit structured JSON envelopes (`isSuccess`, `code`, `message`) rather than raw HTML error pages.
- [ ] **Step 385:** Audit all new/modified TypeScript, Go, Python, and PHP files for function length `<= 15` lines and zero nested `if`s.
- [ ] **Step 386:** Audit all boolean identifiers across adapters confirming strictly `is*` or `has*` positive prefixes.
- [ ] **Step 387:** Audit all discriminated enums confirming `Type` suffix compliance and zero magic string literals.
- [ ] **Step 388:** Audit all catch/error sites across stacks confirming zero swallowed errors or bare `.catch(() => {})` calls.
- [ ] **Step 389:** Audit all generated files, manifests, prompts, and specs for strictly UNIX LF (`\n`) line endings.
- [ ] **Step 390:** Audit all generated files, manifests, prompts, and specs for zero absolute filesystem paths (`check-relative-paths.py`).
- [ ] **Step 391:** Validate `error-codes.json` against `../03-error-code-registry/07-schemas/error-codes-index.schema.json` and run `detect-collisions.mjs`.
- [ ] **Step 392:** Run SQLite DDL + `CHECK` constraint verification gate against temporary in-memory `bugs.db` and `steps.db`.
- [ ] **Step 393:** Run TypeScript/Node E2E suite verifying XPath 7-tier resolution, Presentation 4/6-tier resolution, ZIP header, and redaction.
- [ ] **Step 394:** Run Go unit tests (`go test ./cli/store/bugstore/...`) if Go backend code was modified in target repo.
- [ ] **Step 395:** Run Python `pytest` or FastAPI route verification tests if Python backend code was modified.
- [ ] **Step 396:** Run `python linter-scripts/check-spec-cross-links.py --root 02-spec/03-error-manage` confirming valid internal cross-links.
- [ ] **Step 397:** Run `python linter-scripts/check-markdown-headings.py 02-spec/03-error-manage/04-bug-recording` confirming zero `MD-H001` heading spacing errors.
- [ ] **Step 398:** Run `python linter-scripts/check-forbidden-spec-paths.py` confirming lowercase kebab-case compliance across `02-spec/`.
- [ ] **Step 399:** Complete Blind-AI 100-point rubric verification in [`003-blind-readiness-audit-spec.md`](./003-blind-readiness-audit-spec.md) §6 and confirm `>= 95/100` with zero critical fail conditions.
- [ ] **Step 400:** Execute all gates in [`008-bug-recording-checklists-and-gates.md`](./008-bug-recording-checklists-and-gates.md) §3 and mark `AC-BUG-001`–`AC-BUG-012` verified.

---

## Cross-References

| Document | Purpose |
| :--- | :--- |
| [001-bug-record-schema-spec.md](./001-bug-record-schema-spec.md) | SQLite Split-DB DDL, FSM, redaction, `18250`–`18260` |
| [002-recording-pipeline-spec.md](./002-recording-pipeline-spec.md) | 3-stage pipeline, `<foreignObject>` 10-step sanitizer, ZIP layout |
| [003-blind-readiness-audit-spec.md](./003-blind-readiness-audit-spec.md) | 9-dimensional audit & 100-point Blind-AI rubric |
| [004-ui-hud-and-explorer-spec.md](./004-ui-hud-and-explorer-spec.md) | HUD, DOM interceptor, `interceptedSafeInvoke`, Explorer, Replay `0.5x/1x/2x/4x` |
| [005-cli-and-cross-stack-adapters-spec.md](./005-cli-and-cross-stack-adapters-spec.md) | `BACKEND_COMMAND_MAP`, hydration, CLI suite, Go/Python/PHP adapters |
| [006-presentation-lightweight-mode-spec.md](./006-presentation-lightweight-mode-spec.md) | Presentation/HTML Mode (`file:line`, `methodName`, `xpath`, `report.html`) |
| [008-bug-recording-checklists-and-gates.md](./008-bug-recording-checklists-and-gates.md) | Master checklists, `AC-BUG-001..012`, automated verification gates |
| [Notifications Subsystem](../05-notifications/readme.md) | Toast deck & `ErrorModal` escalation |
