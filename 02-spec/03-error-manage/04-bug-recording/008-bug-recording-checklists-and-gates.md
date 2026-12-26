# Bug Recording Master Checklists, Acceptance Criteria & Verification Gates

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Scope:** Master Implementation Checklist, `AC-BUG-001..012` Acceptance Criteria, and Executable Shell/SQLite/TypeScript Gates

---

## 0. NON-NEGOTIABLE PRE-FLIGHT & COMPLETION CHECKLIST (ZERO EXCEPTIONS)

Before claiming ANY implementation of `04-bug-recording/` is complete, an autonomous Blind AI MUST confirm **every** gate below:

- [ ] **No Self-Recording Loop:** Every HUD node, dropdown portal, explorer modal, replay overlay, and `report.html` root stamps `data-recorder-hud="true"` / `data-recorder-modal="true"` + `data-audit-ignore="true"`.
- [ ] **No Permission Dialogs & No Fake `"fullscreen"`:** Zero calls to `navigator.mediaDevices.getDisplayMedia`; synthetic rasterization emits strictly `fullpage | diagram | viewport | crop`.
- [ ] **No Fabricated Lines or Secret Leaks:** Unresolved source frames emit `line: 0, isInferred: true` (never `#L1`); PII/secret scrubber + `stripInlineBase64Deep` run BEFORE SQLite, offline cache, HTML, email, or ZIP serialization.
- [ ] **Strict Path, Line-Ending & Code Hygiene:** Zero OS drive/home paths or `file:` URIs; strict UNIX LF (`\n`); functions `<= 15L` with zero nested `if`s, positive `is*`/`has*` booleans, `Type` enums, and zero silent errors (`18250`–`18260`).
- [ ] **100% Publishing, Email & CLI Parity:** UI export ZIP, CLI `export --zip` / `import`, standalone `export --html`, `Send to IDE`, and `mailto:`/SMTP failover email delivery ALL work end-to-end with `--json` parity.

---

## 1. Master Implementation Checklist

### 1.1 Schema, FSM & Redaction (`001`, `error-codes.json`)

- [ ] Both `.logs/recorded-bugs/bugs.db` and export `steps.db` enable `WAL`, `foreign_keys = ON`, and `busy_timeout = 5000`.
- [ ] `bug_records`, `bug_status_history`, and `bug_telemetry_events` enforce identical `CHECK` constraints across `bugs.db` and `steps.db`.
- [ ] `bug_telemetry_events.event_type` includes `'click'`, `'input'`, `'navigation'`, `'error'`, `'api'`, `'roi'`, `'hover'`, and `'note'`.
- [ ] `bug_records.status` enforces the 7 canonical states (`recorded`, `triaged`, `in_progress`, `fixed`, `verified`, `closed`, `reopened`) with `'in-progress'` normalized to `'in_progress'` on ingress.
- [ ] Disallowed FSM transitions fail cleanly with error code `18255` (`BUG-INVALID-STATUS-TRANSITION`).
- [ ] All 11 error codes (`18250`–`18260`) align identically across [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §7 and [`error-codes.json`](./error-codes.json).
- [ ] PII/secret redactor masks passwords, `[data-sensitive="true"]`, Bearer headers, JWTs, API keys, query secrets, connection URIs, and default emails before SQLite, cache, HTML, or ZIP writes.

### 1.2 HUD, DOM Interceptor & Presentation Mode (`002`, `004`, `006`)

- [ ] Floating HUD uses `rounded-[6px]` (no `rounded-full`), `overflow-visible`, `8px` drag/resize clamping, bounded note bar, auto-flipping export menu, and `h-7` minimized badge.
- [ ] All HUD and modal nodes carry `data-recorder-hud="true"` / `data-recorder-modal="true"` and `data-audit-ignore="true"`, and `isRecorderOwnedNode` drops self-events immediately.
- [ ] `MonotonicRecordingTimer` excludes paused intervals and renders `MM:SS`.
- [ ] `DomEventInterceptor` tracks click spring ripple, debounced inputs, SPA `navigation` (`150ms` settle), `error`/`unhandledrejection`, `MutationObserver`, ROI drag (`350ms` click suppression), `250ms` interactive hover, and inline `note` events.
- [ ] Presentation / Lightweight Mode ([`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md)) resolves:
  - 4-tier non-fabrication source (`file:line` with strict `isInferred: true` when `line === 0`).
  - 6-tier `methodName` (`data-audit-method` -> fallback -> stack `fnName` -> `data-action` -> clean label -> tag).
  - 7-tier deterministic `xpath` rejecting dynamic IDs (`radix-`, `_radix`, `:r`, `headlessui-`) and generic containers (`root`, `app`, `__next`, `main-content`, `app-root`).
  - Compact Markdown smart prompt (`buildPresentationSmartPrompt`) and standalone single-file `report.html`.

### 1.3 Screenshots, Explorer, Replay, Transport, CLI & Cross-Stack (`002`, `004`, `005`)

- [ ] 10-step SVG `<foreignObject>` rasterization avoids `getDisplayMedia`, enforces pixel integrity (`>= 2%` threshold), tags honest `ScreenshotKindType` (`fullpage | diagram | viewport | crop`), and bounds RAM preview cache (`maxEntries = 100`).
- [ ] `EventExplorerModal` locks vertical splitter to `w-1.5` (`6px`), renders 4 vertical tiers, and restores focus to `[data-step-row="${stepNumber}"]` on Lightbox close (`18259` on failure).
- [ ] `BugReplayOverlay` supports `0.5x`, `1x`, `2x`, and `4x` speeds and pauses with **Skip Step** / **Abort** on missing elements after `3000ms`.
- [ ] `interceptedSafeInvoke` and `BACKEND_COMMAND_MAP` share identical IPC + HTTP REST envelopes and hydrate `±2000ms` backend logs on `bug:stop`.
- [ ] `export --zip` outputs `manifest.json`, `AI_BUG_REPORT.md`, `steps.db`, `telemetry.json`, `reproduce.sh` (UNIX LF), `reproduce.ps1`, `reproduce.bat`, and `screenshots/`; `export --html` outputs standalone `report.html`.
- [ ] CLI (`agm bug` / `gitmap bug`) exposes all 18 commands (`record`..`verify`, including `triage`, `rerun`, `export --html`) with `--json` and 1:1 UI parity.
- [ ] TypeScript, Go, Python, and PHP/HTML adapters enforce `<= 15`-line functions, zero nested `if`s, positive `is*`/`has*` booleans, `Type` enums, repo-relative paths, and `No Silent Errors`.

---

## 2. Acceptance Criteria (`AC-BUG-001`–`AC-BUG-012`)

| ID | Criterion | Verification Target | Gate Type |
| :--- | :--- | :--- | :--- |
| **AC-BUG-001** | Unified SQLite Split-DB DDL (`bugs.db` & `steps.db`) with `WAL`, `FK ON`, unified `CHECK` constraints (`hover`/`note` included), and 7-state FSM (`in_progress`). | [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §2–§3 | SQLite Gate |
| **AC-BUG-002** | Deterministic PII & secret redaction scrubs sensitive inputs, Bearer tokens, JWTs, API keys, query secrets, connection URIs, and emails prior to persistence/export. | [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §6 | TS / Regex Gate |
| **AC-BUG-003** | Nine-dimensional blind-readiness audit (`>= 95/100`), zero critical blockers, and G1–G9 convergence dispositions documented. | [`003-blind-readiness-audit-spec.md`](./003-blind-readiness-audit-spec.md) §2–§6 | Audit Gate |
| **AC-BUG-004** | 100% CLI/UI parity across `record`, `list`, `show`, `steps`, `logs`, `urls`, `errors`, `audit`, `screenshot`, `md`, `diff`, `triage`, `export --zip`, `export --html`, `import`, `prune`, `rerun`, and `verify`. | [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §8, [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §5 | CLI / Parity Gate |
| **AC-BUG-005** | Floating HUD (`rounded-[6px]`, `8px` clamp, `overflow-visible`, self-shield) and 10-step `<foreignObject>` sanitization/fallback operate with zero `getDisplayMedia`. | [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §2, §5 | DOM / Capture Gate |
| **AC-BUG-006** | Zero absolute filesystem paths or `file:` URIs across specs, manifests, prompts, `report.html`, and ZIP exports; strict UNIX LF (`\n`). | [`008-bug-recording-checklists-and-gates.md`](./008-bug-recording-checklists-and-gates.md) §3.4 | Linter Gate |
| **AC-BUG-007** | Registered `BUG` error codes (`18250`–`18260`) conform to `error-codes-index.schema.json`, align with `001` §7, and pass collision checks. | [`error-codes.json`](./error-codes.json), [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §7 | Registry Gate |
| **AC-BUG-008** | `EventExplorerModal` enforces fixed `w-1.5` splitter, 4-tier inspector, lightbox focus restoration (`[data-step-row]`), and `BugReplayOverlay` speeds `0.5x/1x/2x/4x`. | [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §5–§6 | UI / Replay Gate |
| **AC-BUG-009** | `interceptedSafeInvoke` records caller attribution & handler traces while `BACKEND_COMMAND_MAP` keeps IPC and HTTP REST parity with `±2000ms` hydration. | [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §3.4, [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §2–§3 | Transport Gate |
| **AC-BUG-010** | Presentation / Lightweight Mode captures non-fabricated `file:line` (`isInferred` when `line === 0`), 6-tier `methodName`, 7-tier `xpath`, compact smart prompt, and single-file `report.html`. | [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) §2–§6 | TS / HTML Gate |
| **AC-BUG-011** | Granular 400-step Blind-AI roadmap (`Step 001`–`Step 400`) covers all 9 phases with explicit spec links and phase gates. | [`007-blind-ai-400-step-bug-recording-roadmap.md`](./007-blind-ai-400-step-bug-recording-roadmap.md) | Roadmap Gate |
| **AC-BUG-012** | Go, Python, and PHP/HTML cross-stack adapters enforce `WAL`, repository isolation, and `No Silent Errors`. | [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §6 | Multi-Stack Gate |

---

## 3. Automated Verification Gates

### 3.1 SQLite Schema & `CHECK` Constraint Gate

Verifies that `bugs.db` and `steps.db` instantiate cleanly, enforce foreign key cascades, accept `'hover'` and `'note'` event types, and reject invalid enum literals:

```bash
sqlite3 :memory: <<'SQL'
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;
PRAGMA busy_timeout = 5000;
CREATE TABLE bug_records (
    id TEXT PRIMARY KEY NOT NULL,
    session_id TEXT NOT NULL,
    title TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'recorded' CHECK (status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened')),
    severity TEXT NOT NULL DEFAULT 'medium' CHECK (severity IN ('low','medium','high','critical')),
    priority TEXT NOT NULL DEFAULT 'p2' CHECK (priority IN ('p0','p1','p2','p3')),
    route TEXT NOT NULL,
    operating_system TEXT NOT NULL,
    app_version TEXT NOT NULL,
    user_environment TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE bug_telemetry_events (
    id TEXT PRIMARY KEY NOT NULL,
    bug_id TEXT NOT NULL REFERENCES bug_records(id) ON DELETE CASCADE,
    step_number INTEGER NOT NULL,
    event_type TEXT NOT NULL CHECK (event_type IN ('click','input','navigation','error','api','roi','hover','note')),
    route TEXT NOT NULL,
    screenshot_kind TEXT NOT NULL DEFAULT 'viewport' CHECK (screenshot_kind IN ('fullpage','diagram','viewport','crop')),
    created_at TEXT NOT NULL
);
INSERT INTO bug_records (id, session_id, title, status, severity, priority, route, operating_system, app_version, user_environment, created_at, updated_at)
VALUES ('b1', 's1', 'Sample', 'in_progress', 'high', 'p1', '/settings', 'linux', '1.0.0', '{}', '2026-11-29T00:00:00Z', '2026-11-29T00:00:00Z');
INSERT INTO bug_telemetry_events (id, bug_id, step_number, event_type, route, screenshot_kind, created_at)
VALUES ('e1', 'b1', 1, 'hover', '/settings', 'viewport', '2026-11-29T00:00:01Z'),
       ('e2', 'b1', 2, 'note', '/settings', 'diagram', '2026-11-29T00:00:02Z');
SELECT count(*) FROM bug_telemetry_events;
SQL
```

Expected: returns `2` with exit code `0`. Attempting `INSERT` with `'in-progress'` or `'fullscreen'` MUST fail with `CHECK constraint failed`.

### 3.2 Error Registry Schema & Collision Gate

```bash
node 02-spec/03-error-manage/03-error-code-registry/08-linter-scripts/detect-collisions.mjs
node 02-spec/03-error-manage/03-error-code-registry/08-linter-scripts/validate-master-stats.mjs
```

Expected: exit `0`, reporting `BUG` with `11 codes` (`18250`–`18260`), zero code collisions, and zero duplicate constants.

### 3.3 TypeScript & Presentation Mode Verification Gate

```bash
node --input-type=module -e '
const DYNAMIC = /^(radix-|_radix|:r|headlessui-)/i;
const GENERIC = new Set(["root", "app", "__next", "main-content", "app-root"]);
if (!DYNAMIC.test("radix-:r1:") || !DYNAMIC.test("headlessui-panel-1") || DYNAMIC.test("btn-save")) process.exit(1);
if (!GENERIC.has("__next") || GENERIC.has("btn-save")) process.exit(1);
const delay = (ms, speed) => Math.max(50, Math.round((ms > 0 ? ms : 400) / speed));
if (delay(400, 0.5) !== 800 || delay(400, 1) !== 400 || delay(400, 2) !== 200 || delay(400, 4) !== 100) process.exit(1);
console.log("Presentation XPath/Speed gates PASS");
'
```

Expected: prints `Presentation XPath/Speed gates PASS` with exit `0`. In full app repositories, also execute TypeScript unit tests covering `DomEventInterceptor`, `extractPresentationFixTarget`, `buildPresentationSmartPrompt`, `interceptedSafeInvoke`, and `RamScreenshotCache`.

### 3.4 Spec Hygiene, Naming, Line-Ending & Link Gates

```bash
python linter-scripts/check-forbidden-spec-paths.py
python linter-scripts/check-markdown-headings.py 02-spec/03-error-manage/04-bug-recording
python linter-scripts/check-spec-cross-links.py --root 02-spec/03-error-manage
git ls-files --eol 02-spec/03-error-manage/04-bug-recording
```

Expected:
- Lowercase kebab-case `.md` filenames across `02-spec/` (exit `0`).
- Zero `[MD-H001]` heading spacing errors in `04-bug-recording/` (exit `0`).
- All internal cross-links resolve cleanly (once sibling `../05-notifications/` lands, exit `0`).
- Every file reports `w/lf` (UNIX LF `\n`, zero CRLF).

---

## 4. Cross-References

| Document | Purpose |
| :--- | :--- |
| [001-bug-record-schema-spec.md](./001-bug-record-schema-spec.md) | SQLite Split-DB & `steps.db` DDL, FSM, redaction, `18250`–`18260` |
| [002-recording-pipeline-spec.md](./002-recording-pipeline-spec.md) | 3-stage pipeline, 10-step `<foreignObject>` sanitizer, ZIP layout |
| [003-blind-readiness-audit-spec.md](./003-blind-readiness-audit-spec.md) | 9-dimensional audit & 100-point Blind-AI rubric |
| [004-ui-hud-and-explorer-spec.md](./004-ui-hud-and-explorer-spec.md) | HUD, DOM interceptor, `interceptedSafeInvoke`, Explorer, Replay speeds |
| [005-cli-and-cross-stack-adapters-spec.md](./005-cli-and-cross-stack-adapters-spec.md) | Transport map, hydration, ZIP/HTML/CLI suite, cross-stack adapters |
| [006-presentation-lightweight-mode-spec.md](./006-presentation-lightweight-mode-spec.md) | Presentation/HTML smart fixes & standalone `report.html` |
| [007-blind-ai-400-step-bug-recording-roadmap.md](./007-blind-ai-400-step-bug-recording-roadmap.md) | Granular 400-step Blind-AI execution roadmap |
| [error-codes.json](./error-codes.json) | Registered `BUG` codes (`18250`–`18260`) |
| [Root Acceptance Criteria](../97-acceptance-criteria.md) | Consolidated `AC-BUG-*` and `AC-NOTIF-*` gates |
| [Notifications Subsystem](../05-notifications/readme.md) | Toast deck & `ErrorModal` escalation |
