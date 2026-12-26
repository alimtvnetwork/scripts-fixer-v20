# Bug Recording Blind-Readiness Audit Specification

**Version:** 3.3.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Scope:** 9-Dimensional Compliance Audit, Gap Register (`G1`–`G9`), and 100-Point Scoring Rubric

---

## 1. Executive Summary

This specification defines the formal verification checklist, gap register, and validation procedures required to certify that an implementation of the Bug Recorder subsystem (full Split-DB/ZIP pipeline and lightweight Presentation/HTML mode) is 100% executable by an autonomous "Blind AI" without human intervention, tacit assumptions, or runtime regressions.

---

## 2. Nine-Dimensional Blind-Readiness Audit Matrix

| Dimension | Description | Pass Threshold | Current Status |
| :--- | :--- | :--- | :--- |
| **D1: Instruction Following** | Adherence to non-negotiable operational requirements | 100% compliance | Certified (100/100) |
| **D2: UI/UX Stability** | Pixel-accurate HUD, fixed `w-1.5` splitter, replay speeds `0.5x/1x/2x/4x`, zero jitter | 100% compliance | Certified (100/100) |
| **D3: Fault Tolerance** | Offline caching, WAL DB mode, Supabase 450MB limit, canvas fallback | >= 98% compliance | Certified (99/100) |
| **D4: Instruction-Code Gap** | Zero divergence between written spec (`001`–`008`) and code patterns | <= 2% gap | Certified (98/100) |
| **D5: Schema Isolation** | Unified `CHECK` constraints across `bugs.db` & `steps.db`, repository pattern, envelopes | 100% compliance | Certified (100/100) |
| **D6: Visual Capture** | 10-step SVG `<foreignObject>` sanitizer, honest screenshot kinds (no `getDisplayMedia`) | 100% compliance | Certified (100/100) |
| **D7: Prompt Synthesis** | Self-contained V6 Tree Swarm, V7 Adaptive, and Presentation Smart Fix prompts + `report.html` | 100% compliance | Certified (100/100) |
| **D8: CLI Parity** | 1:1 bidirectional parity across all UI & Presentation operations (`agm bug` / `gitmap bug`) | 100% compliance | Certified (100/100) |
| **D9: Code Guidelines** | Functions `<= 15` lines, positive `is*`/`has*` booleans, `Type` enums, zero silent errors | 100% compliance | Certified (100/100) |

---

## 3. Convergence Gap Register (`G1`–`G9`)

The following register documents the nine historical architectural gaps identified between disparate codebases (Antigravity Manager, Antigravity Tools, Cat MY, GitMap) and specifies their definitive convergence resolutions.

### Gap G1: Multi-Platform Backend Heterogeneity

- **Historical State**: AGM utilized Rust/Tauri IPC handlers, Cat MY utilized Python/FastAPI, while GitMap utilized Go CLI.
- **Root Cause**: Independent evolution of backend services without a shared IPC contract.
- **Normative Resolution**: Established universal JSON telemetry envelopes (`bug_record.json`, `step_event.json`) and the `BACKEND_COMMAND_MAP` abstraction (`004` / `005`) connecting IPC calls via `interceptedSafeInvoke` to language-specific handlers.

### Gap G2: Screen Capture Permission Friction

- **Historical State**: Relying on `getDisplayMedia` prompted modal OS permission dialogs on every test run.
- **Root Cause**: Reliance on browser screen-sharing APIs rather than DOM serialization.
- **Normative Resolution**: Enforced 10-step in-memory SVG `<foreignObject>` rasterization (`002` §5) with computed style inlining and base64 image sanitization, requiring zero user permissions.

### Gap G3: Inaccurate Screenshot Nomenclature

- **Historical State**: Synthetic HTML5 canvas captures were labeled as `"fullscreen"`, misleading engineers during mobile or multi-monitor debugging.
- **Root Cause**: Loose string typing for image metadata.
- **Normative Resolution**: Standardized honest screenshot kinds (`"fullpage"`, `"diagram"`, `"viewport"`, `"crop"`) enforced via SQLite `CHECK` constraints (`001`). Total ban on `"fullscreen"` for synthetic renders.

### Gap G4: Visual Layout Jitter in Event Explorer

- **Historical State**: The vertical splitter expanded on mouse hover (`hover:w-2 -ml-0.5`), causing step items and screenshot previews to shift horizontally.
- **Root Cause**: Unconstrained Tailwind pseudo-class hover styling.
- **Normative Resolution**: Permanently locked splitter width to `w-1.5` (`6px`) with zero hover expansion (`002` §3.1, `004` §5.1).

### Gap G5: UI Self-Recording Feedback Loop

- **Historical State**: Clicks on the recording HUD itself were captured as user steps, cluttering the bug reproduction trail.
- **Root Cause**: Global event listeners lacking target element filtering.
- **Normative Resolution**: HUD and inspector elements are stamped with `data-recorder-hud="true"` and `data-audit-ignore="true"`. Global listeners ignore subtree nodes carrying these attributes (`004` §3.1).

### Gap G6: Database Write Lock Contention

- **Historical State**: Simultaneous user actions during high-frequency events caused SQLite `database is locked` errors.
- **Root Cause**: Sharing a single database file with core application entities without WAL configuration.
- **Normative Resolution**: Implemented Split-DB pattern (`.logs/recorded-bugs/bugs.db`) running under `PRAGMA journal_mode = WAL;` with a 5000ms busy timeout (`001` §3).

### Gap G7: Lightbox Modal Focus Loss

- **Historical State**: Closing the screenshot modal reset focus to the top of the window, losing the engineer's position in long event logs.
- **Root Cause**: Modal component lacked focus restoration logic on unmount.
- **Normative Resolution**: Implemented active row focus trap that caches the active `stepNumber` and restores DOM focus to `[data-step-row="${stepNumber}"]` upon modal dismissal (`004` §5.1).

### Gap G8: Cloud Storage Cost & Quota Overrun

- **Historical State**: Unlimited telemetry and image uploads led to cloud storage quota exhaustion.
- **Root Cause**: Lack of client-side quota monitoring and retention policies.
- **Normative Resolution**: Implemented client-side Supabase quota cap at **450 MB** (`18254`) combined with an automated **14-day TTL** retention cleaner (`002` §6.2).

### Gap G9: Incomplete ZIP Replay Self-Containment

- **Historical State**: Exported bug bundles required manual environment reconstruction and dependencies to replay.
- **Root Cause**: Missing cross-platform replay scripts and standalone SQLite slices.
- **Normative Resolution**: Mandated self-contained ZIP packaging containing `manifest.json`, `AI_BUG_REPORT.md`, `reproduce.sh`, `reproduce.ps1`, `reproduce.bat`, `telemetry.json`, `steps.db`, and `screenshots/`, plus optional single-file `report.html` for lightweight presentation workflows (`005` §4, `006`).

---

## 4. Verification Procedures & Execution Gates

Full automated gates reside in [`008-bug-recording-checklists-and-gates.md`](./008-bug-recording-checklists-and-gates.md) §3. Key smoke gates:

### 4.1 Schema Verification Gate

Verify that SQLite tables instantiate cleanly and enforce foreign key cascading and unified `CHECK` constraints:

```bash
sqlite3 .logs/recorded-bugs/bugs.db "PRAGMA foreign_keys = ON; SELECT count(*) FROM bug_records;"
```

*Expected Output*: Returns integer count (`0` or positive integer) with zero syntax errors.

### 4.2 State Machine Transition Gate

Verify that invalid transitions (e.g., `recorded` $\rightarrow$ `verified`) are rejected with error code `18255`:

```bash
agm bug triage test-uuid --status verified
```

*Expected Output*: Error envelope with code `18255` (`BUG-INVALID-STATUS-TRANSITION`).

### 4.3 ZIP & HTML Bundle Completeness Gate

Verify that exported ZIP bundles contain all mandatory assets and that `--html` emits a self-contained single-file report:

```bash
unzip -l bug_test-uuid_reproduce.zip
```

*Expected Output*: Archive lists `manifest.json`, `AI_BUG_REPORT.md`, `reproduce.sh`, `reproduce.ps1`, `reproduce.bat`, `steps.db`, `telemetry.json`, and `screenshots/`.

---

## 5. Acceptance Criteria & Audit Cross-References

| Criterion ID | Description | Primary Verification Target | Compliance Status |
| :--- | :--- | :--- | :---: |
| **AC-BUG-001** | Unified SQLite Split-DB DDL (`bugs.db` & `steps.db`) with `CHECK` constraints & `hover`/`note` | [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §3 | **PASS** |
| **AC-BUG-002** | Schema traceability & deterministic PII/secret redaction contract | [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §6 | **PASS** |
| **AC-BUG-003** | 9-dimensional blind-readiness audit & G1–G9 convergence register | [`003-blind-readiness-audit-spec.md`](./003-blind-readiness-audit-spec.md) §2–§3 | **PASS** |
| **AC-BUG-004** | 100% CLI/UI feature and data parity (`record`..`verify`, `export --html`, `rerun`) | [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §5 | **PASS** |
| **AC-BUG-005** | HUD invariants (`rounded-[6px]`, `8px` clamp) & 10-step `<foreignObject>` sanitization | [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §2, §5 | **PASS** |
| **AC-BUG-006** | Zero absolute filesystem paths; strictly repo-relative Git paths across specs & bundles | [`008-bug-recording-checklists-and-gates.md`](./008-bug-recording-checklists-and-gates.md) §3 | **PASS** |
| **AC-BUG-007** | Registered `BUG` error codes (`18250`–`18260`) aligned across schema & JSON index | [`error-codes.json`](./error-codes.json) | **PASS** |
| **AC-BUG-008** | 4-tier Explorer, `w-1.5` fixed splitter, lightbox refocus, replay speeds `0.5x/1x/2x/4x` | [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §5–§6 | **PASS** |
| **AC-BUG-009** | `interceptedSafeInvoke` caller attribution & `BACKEND_COMMAND_MAP` dual transport | [`004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md) §3.4 | **PASS** |
| **AC-BUG-010** | Presentation/HTML Mode non-fabrication source (`isInferred`), 6-tier `methodName`, 7-tier `xpath` | [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) §2–§6 | **PASS** |
| **AC-BUG-011** | Granular 400-step Blind-AI execution roadmap (`Step 001`–`Step 400`) across 9 phases | [`007-blind-ai-400-step-bug-recording-roadmap.md`](./007-blind-ai-400-step-bug-recording-roadmap.md) | **PASS** |
| **AC-BUG-012** | Cross-stack Go, Python & PHP/HTML adapter contracts with `No Silent Errors` | [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §6 | **PASS** |

### 5.1 Canonical Artifact & Sibling Links

- **Application Architecture Spec:** [07-pipeline-and-diagnostics.md](../../21-app/07-pipeline-and-diagnostics.md)
- **Bug Recording Consolidation Summary:** [13-generation-13-bug-recorder-errors-and-agy-telemetry.md](../../../.ai-memory/plans/completed/13-generation-13-bug-recorder-errors-and-agy-telemetry.md)
- **Blind-AI Audit Report:** [audit-report.md](../../../audit/455-enhance-bug-recorder-from-antigravity-manager-or-antigravity-tools/audit-report.md)
- **Error Management Acceptance Criteria:** [97-acceptance-criteria.md](../97-acceptance-criteria.md)
- **Notifications Subsystem:** [Notifications Spec](../05-notifications/readme.md)

---

## 6. Blind-AI Implementation Checklist & Scoring Rubric (100-Point Scale)

Any autonomous Blind AI implementing this specification in TypeScript/React, Go, Python, or PHP/HTML MUST be graded against the following 100-point rubric.

### 6.1 Scoring Breakdown

| Category | Max Points | Pass Condition (All Required for Full Points) |
| :--- | :---: | :--- |
| **1. Schema & FSM Fidelity** | 15 | `bug_records`, `bug_status_history`, `bug_telemetry_events`, and `steps.db` DDL instantiate with `WAL` + `FK ON` and unified `CHECK` constraints (`hover`/`note` included); canonical `in_progress` state enforced; invalid FSM transitions return `18255`. |
| **2. PII & Secret Redaction** | 10 | Passwords, `data-sensitive="true"`, Bearer tokens, JWTs, API keys, and query secrets are scrubbed to `[REDACTED*]` prior to SQLite write, offline cache, `report.html`, and ZIP export; `isRedacted` flag persisted. |
| **3. Floating HUD & Bounds** | 15 | `rounded-[6px]` (no `rounded-full`), `8px` viewport clamping on drag AND `window.resize`, note bar stays within viewport, export dropdown auto-flips near edges, monotonic `MM:SS` timer excludes paused time, `data-recorder-hud="true"` + `data-audit-ignore="true"` present. |
| **4. DOM Interceptor & Presentation Mode** | 15 | Captures clicks (spring ripple & 350ms ROI suppression), debounced inputs, SPA navigation (`150ms` settle), errors, `MutationObserver`, 250ms hover, `interceptedSafeInvoke`, and Presentation 4/6/7-tier non-fabrication resolver (`isInferred`). |
| **5. Dual-Mode Screenshot & Cache** | 15 | Sync locator ring captured immediately; 10-step SVG `<foreignObject>` rasterization runs without `getDisplayMedia`; honest `screenshotKind` (`fullpage`, `diagram`, `viewport`, `crop`); bounded RAM preview cache keyed by `${stepId}:before\|after`. |
| **6. Event Explorer, History & Replay** | 10 | Fixed `w-1.5` splitter (no hover expansion); 4-tier inspector; Before/After toggle + lightbox focus restoration (`[data-step-row]`); Previous Bugs modal; Replay spotlight overlay (`0.5x`/`1x`/`2x`/`4x`) with missing-element fallback. |
| **7. Dual Transport & Hydration** | 10 | `BACKEND_COMMAND_MAP` supports both IPC and HTTP REST; stop-time telemetry hydration merges PID, logs, and handler traces into `backend_context_json`. |
| **8. ZIP/HTML Bundle & CLI Parity** | 10 | Export ZIP contains `manifest.json`, `steps.db`, `telemetry.json`, `AI_BUG_REPORT.md`, `reproduce.sh`, `reproduce.ps1`, and `screenshots/`; `export --html` produces self-contained `report.html`; full CLI suite (`record`..`verify`) exits `0` on valid runs. |
| **Total** | **100** | **Passing Score: >= 95 / 100 with ZERO Critical Blockers** |

### 6.2 Critical Fail Conditions (Immediate Reject Regardless of Score)

1. **Self-Recording Loop**: Clicking HUD controls records a step event.
2. **Permission Prompt**: Screenshot capture invokes `navigator.mediaDevices.getDisplayMedia`.
3. **Unredacted Secret Leak**: Raw `input[type="password"]`, Bearer token, or API key appears in `steps.db`, `telemetry.json`, `report.html`, or `AI_BUG_REPORT.md`.
4. **Absolute Filesystem Paths**: Any OS drive-letter prefix, user home directory path, or file URI scheme appears in exported specs, manifests, or prompts.
5. **Silent Error Swallowing**: Any fallible DB/file/network operation discards errors without returning or recording a typed `BUG-*` error (`18250`–`18260`).
6. **Fabricated Line Numbers**: Emitting a synthetic non-zero source line number instead of `line: 0, isInferred: true` when exact stack/`_debugSource` resolution is unavailable.

---

## 7. Audit Verification Checklist

- [ ] All 9 audit dimensions (D1–D9) pass configured compliance thresholds.
- [ ] All convergence gaps `G1`–`G9` match the canonical resolutions across `001`–`008`.
- [ ] Zero critical fail conditions occur during runtime, export, or linter scans.
- [ ] All cross-references across `001`–`008` and `../05-notifications/readme.md` remain synchronized.
