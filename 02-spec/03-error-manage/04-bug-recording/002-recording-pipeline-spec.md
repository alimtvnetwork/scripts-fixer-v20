# Bug Recording Pipeline Specification

**Version:** 3.3.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Scope:** End-to-End Runtime Pipeline (`Capture -> Persist -> Surface & Export`)

---

## 1. Executive Summary & Pipeline Overview

This specification defines the 3-stage runtime pipeline (`Capture -> Persist -> Surface`) that powers the unified Bug Recorder. The pipeline bridges frontend UI interactions, low-level OS telemetry, 10-step sanitized SVG `<foreignObject>` rasterization, local SQLite Split-DB persistence, V6/V7/Presentation prompt synthesis, standalone `report.html` + ZIP bundling, and 1:1 CLI orchestration.

```mermaid
flowchart LR
    subgraph Stage1["Stage 1: Capture Engine"]
        HUD["Floating HUD"] --> DOM["DOM Event Listener"]
        DOM --> Spring["Spring Ripple & Step Counter"]
        DOM --> Hover["250ms Hover Debouncer"]
        DOM --> ROI["ROI Drag Delta Tracker"]
        DOM --> Raster["10-Step SVG foreignObject Rasterizer"]
        DOM --> Pres["Presentation XPath/Source/Fn Mode"]
    end

    subgraph Stage2["Stage 2: Persistence & Cache"]
        Raster --> SplitDB["SQLite Split-DB (bugs.db)"]
        SplitDB --> LocalCache["Offline Local Storage"]
        LocalCache --> SupaQuota["Supabase Cloud Sync (450MB / 14-Day TTL)"]
    end

    subgraph Stage3["Stage 3: Surface, Bundle & Rerun"]
        SplitDB --> Explorer["4-Tier Event Explorer"]
        Pres --> SmartPrompt["Presentation Smart Fix & report.html"]
        SplitDB --> PromptV6["V6 Tree Swarm Prompt"]
        SplitDB --> PromptV7["V7 Adaptive Prompt"]
        SplitDB --> ZipPack["Autonomous ZIP Packager"]
        ZipPack --> RerunEngine["Deterministic Rerun Engine"]
    end
```

---

## 2. Floating HUD Invariants & Specifications

### 2.1 Visual & Structural Constraints

- **Corner Curvature**: Border-radius is strictly 5–6px (`rounded-md` or `rounded-[6px]`). Any circular or pill-shaped container (`rounded-full`) is banned on HUD shells to maintain desktop enterprise utility.
- **Viewport Boundary Clamping**: HUD dragging and resize clamping are constrained within the browser or desktop window with a mandatory `8px` boundary margin:
  $$\text{minX} = 8, \quad \text{maxX} = \text{windowWidth} - \text{hudWidth} - 8$$
  $$\text{minY} = 8, \quad \text{maxY} = \text{windowHeight} - \text{hudHeight} - 8$$
- **Collapsible Minimized State**: Collapses into a clean 28px height badge (`h-7`, `[06-bug] 01:42 [Expand ^]`), preserving screen real-estate during testing.
- **Dropdown Clipping Prevention**: The parent container must set `overflow-visible` so that internal menus and popovers (`z-[10100]`) project outward cleanly without clipping.
- **Self-Recording Shielding**: All HUD elements carry `data-recorder-hud="true"` and `data-audit-ignore="true"` attributes. The DOM event interception engine strictly ignores nodes matching these attributes, preventing feedback loops.

---

## 3. Event Explorer & 4-Tier Detail Inspector

### 3.1 Splitter Invariant

The vertical splitter dividing the step timeline and detail pane has a permanent fixed width `w-1.5` (`6px`). Dynamic width expansions on hover (e.g., `hover:w-2 -ml-0.5`) are strictly banned to eliminate layout shifts and visual jitter.

### 3.2 Lightbox Focus Preservation

When viewing a step screenshot in full resolution, dismissing the lightbox modal must immediately return keyboard and DOM focus to the active row (`[data-step-row="${stepNumber}"]`) in the step table. Focus loss emits `18259` (`BUG-LIGHTBOX-FOCUS-LOST`); state must never reset or scroll the table to top.

### 3.3 4-Tier Detail Hierarchy

Every recorded step must render in a four-tier vertical inspector:

```mermaid
flowchart TD
    T1["Tier 1: Backend Trace (IPC command, handler, source file, line)"]
    T2["Tier 2: Visual Snapshot (Before/After toggle pill, red locator ring, disk path copy)"]
    T3["Tier 3: DOM Context (CSS selector, deterministic XPath, sanitized HTML snippet)"]
    T4["Tier 4: Raw JSON Telemetry (Full step event payload with copy-to-clipboard)"]

    T1 --> T2 --> T3 --> T4
```

1. **Tier 1: Backend Trace**:
   - IPC Command name (`focus_or_launch_instance`, `db_split::apply_config`).
   - Handler function name and execution time (`interceptedSafeInvoke` attribution).
   - Exact source file and line link (`crates/core/src/db_split.rs#L142`).
2. **Tier 2: Visual Snapshot**:
   - Dual-state toggle pill: `[ Before ]` | `[ After ]`.
   - Visual Locator Ring: Red circular indicator (`#ef4444`, 32px diameter, 2px border) pinpointing click or focus coordinates.
   - One-click copy button for the relative disk path (`screenshots/step_004_before.webp`).
3. **Tier 3: DOM Context**:
   - Element tag, attributes, and sanitized inner text.
   - Full CSS selector and deterministic XPath (`//*[@id="btn-apply-split-db"]` or structural fallback; see [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) §4).
   - Outer HTML snippet limited to 1024 characters.
4. **Tier 4: Raw JSON Telemetry**:
   - Monospace formatted, syntax-highlighted JSON view of `step_event.json`.

---

## 4. DOM & Visual Telemetry Engine

### 4.1 Spring Ripple & Step Counter

On every registered user click, a spring ripple effect renders immediately over the target coordinates:

- Dimensions: 64px $\times$ 64px cyan ring (`#06b6d4`, 2px solid).
- Physics Timing: `cubic-bezier(0.175, 0.885, 0.32, 1.275)` over 600ms.
- Step Number Badge: Monotonic 1-based badge (e.g., `#04`) anchored at center.

```css
/* Magic Spring Click Ripple Animation */
@keyframes recorderSpringPulse {
  0% {
    transform: translate(-50%, -50%) scale(0.2);
    opacity: 0.95;
  }
  35% {
    transform: translate(-50%, -50%) scale(1.35);
    opacity: 0.85;
    box-shadow: 0 0 24px rgba(6, 182, 212, 0.7), inset 0 0 12px rgba(6, 182, 212, 0.4);
  }
  65% {
    transform: translate(-50%, -50%) scale(1.0);
    opacity: 0.65;
  }
  100% {
    transform: translate(-50%, -50%) scale(1.2);
    opacity: 0;
  }
}

@keyframes recorderBadgePop {
  0% {
    transform: scale(0.6);
    opacity: 0;
  }
  30% {
    transform: scale(1.15);
    opacity: 1;
  }
  60% {
    transform: scale(1.0);
    opacity: 0.95;
  }
  85% {
    transform: scale(1.0);
    opacity: 0.85;
  }
  100% {
    transform: scale(0.9);
    opacity: 0;
  }
}

.recorder-spring-container {
  pointer-events: none;
  position: fixed;
  inset: 0;
  z-index: 999999;
  overflow: hidden;
  user-select: none;
}

.recorder-spring-pulse {
  position: absolute;
  width: 64px;
  height: 64px;
  border-radius: 9999px;
  border: 2px solid #06b6d4;
  background-color: rgba(6, 182, 212, 0.15);
  animation: recorderSpringPulse 600ms cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
  pointer-events: none;
}

.recorder-step-badge {
  position: absolute;
  transform: translate(-50%, -50%);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 2px 8px;
  border-radius: 9999px;
  background-color: rgba(15, 23, 42, 0.95);
  border: 1px solid rgba(6, 182, 212, 0.8);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5), 0 0 10px rgba(6, 182, 212, 0.5);
  color: #22d3ee;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.05em;
  white-space: nowrap;
  animation: recorderBadgePop 600ms ease-out forwards;
  pointer-events: none;
}

@media (prefers-reduced-motion: reduce) {
  .recorder-spring-pulse,
  .recorder-step-badge {
    animation: none !important;
    transition: none !important;
  }
}
```

### 4.2 Hover Event Deduplication

To prevent log explosion from mouse movements:

- Deduplication Key: `${route}:${xpath}`.
- Debounce Period: 250 milliseconds.
- Element Filtering: Restrict hover telemetry to interactive elements only (`BUTTON`, `A`, `INPUT`, `SELECT`, `[role="button"]`, or elements with `cursor: pointer`), ascending inner SVG/text nodes via `el.closest(...)`.

### 4.3 ROI Drag Delta Tracking

When users drag bounding boxes or sliders:

- Track four deltas: $\Delta x = x_2 - x_1$, $\Delta y = y_2 - y_1$, $\Delta w = w_2 - w_1$, $\Delta h = h_2 - h_1$.
- Synthesize human-readable movement text (e.g., `Shifted right 120px, expanded height 45px`).
- Enforce 350ms click suppression guard (`lastRoiDragEndTime`) to prevent accidental click registrations on drag release.

### 4.4 Navigation Observer Pattern (`navigation-observer.ts`)

To capture client-side single-page app (SPA) routing:

1. Intercept `window.history.pushState`, `window.history.replaceState`, and `popstate` events.
2. Capture a synchronous "Before Navigation" screenshot prior to route alteration.
3. Debounce route settlement by 150ms (`pendingNavigationTimer`).
4. Capture an "After Navigation" screenshot once target route DOM mounts and stabilizes.
5. Record synthetic event `navigation` with `fromRoute`, `toRoute`, `screenName`, and before/after screenshot IDs.

### 4.5 Diagnostic Stack Trace Parser (`error-stack-parser.ts`)

When unhandled errors or console exceptions occur during recording:

1. Clean raw URLs removing dev-server prefixes (`/@fs/`, `webpack:///`, query tokens).
2. Filter internal framework frames (`node_modules`, `@vite`, `chunk-`, `@tanstack`).
3. Extract authentic, non-fabricated source locations (`primarySourceLocation: "StandardCanvas.tsx:316"`, or `line: 0` with `isInferred: true` per [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md)).
4. Output strongly-typed `ParsedStackTraceResult` attaching directly to `bug_telemetry_events.backend_trace`.

---

## 5. In-Memory SVG `<foreignObject>` Rasterization (10-Step Sanitization & Fallback)

### 5.1 Elimination of `getDisplayMedia` & 10-Step Sanitization Pipeline

Traditional screenshot capture triggers intrusive browser permission dialogs (`navigator.mediaDevices.getDisplayMedia`). The unified recorder strictly bans `getDisplayMedia` and executes a deterministic **10-step `<foreignObject>` sanitization and fallback pipeline**:

1. **Document Cloning**: `clone = document.documentElement.cloneNode(true)` with explicit XHTML namespace (`http://www.w3.org/1999/xhtml`), scaled bounding dimensions capped at `MAX_CAPTURE_SIDE = 3840`, and deterministic dark backdrop.
2. **Shield Removal & Sensitive Input Masking**: Remove `[data-recorder-hud="true"]`, `[data-recorder-modal="true"]`, `<script>`, `<noscript>`, `<iframe>`, and external `<link rel="stylesheet">` tags. Mask `input[type="password"]` values as `"••••••••"` and blur `[data-sensitive="true"]` subtrees (`filter: blur(6px)`).
3. **Heavy Offscreen Subtree Pruning (`pruneHeavyOffscreenSubtrees`)**: Strip hidden or collapsed offscreen subtrees and giant inline `<svg>` node trees that stall `XMLSerializer`.
4. **Viewport-Relative Height Stabilization (`replaceViewportRelativeHeights`)**: Replace `.h-screen`, `.min-h-screen`, `#root`, `header`, `main`, and `section` viewport-relative heights with explicit pixel measurements to prevent flexbox collapse inside `<foreignObject>`.
5. **Same-Origin Stylesheet Inlining (`inlineDocumentStyles`)**: Iterate same-origin `document.styleSheets`, strip `@font-face` blocks and non-`data:` `url(...)` references, and inline sanitized `cssRules` into a cloned `<style>` tag.
6. **Canvas Bitmap Substitution (`substituteCanvasBitmaps`)**: Replace live `<canvas>` elements with `<img>` snapshots loaded from `liveCanvas.toDataURL("image/png")`.
7. **Form Element State Mirroring (`syncFormElements`)**: Mirror live `<input>`, `<textarea>`, `checked`, and `<select>` selected states into cloned DOM attributes.
8. **Cross-Origin Image Sanitization (`sanitizeImagesForSvg`)**: Convert same-origin `<img>` assets to base64 `data:` URIs and replace unreachable cross-origin `<img>` sources with transparent placeholders so the offscreen canvas is never tainted.
9. **Bounded XML & `<foreignObject>` Rasterization**: Serialize via `new XMLSerializer().serializeToString(clone)`, wrap inside `<svg xmlns="http://www.w3.org/2000/svg"><foreignObject ...>`, load into an offscreen `Image` bounded by `RASTER_TIMEOUT_MS` (`5000ms`–`10000ms`), and draw to `<canvas>` with the `#ef4444` locator ring.
10. **Pixel Integrity Check & Honest Fallback**: Sample a `10x10` pixel grid below the header (`hasRenderedContent`). If non-background pixels fall below `2%` (layout collapse), timeout occurs, or rasterization throws, fall back gracefully via `captureViewportCanvasFallback` emitting honest `"diagram"` / `"viewport"` metadata and recording `18260` (`BUG-SVG-RASTERIZATION-FAILED`) via `trackWarning` (never silent failure).

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
  <foreignObject width="100%" height="100%">
    <div xmlns="http://www.w3.org/1999/xhtml">
      <!-- Sanitized, style-inlined DOM clone -->
    </div>
  </foreignObject>
</svg>
```

### 5.2 Honest Screenshot Kinds

Synthetic canvas captures must never claim to be operating system full-screen captures (`"fullscreen"` is banned). The system enforces strict enum values:

- `"fullpage"`: Complete scrollable document height capture via sanitized SVG `<foreignObject>`.
- `"diagram"`: Specific canvas, chart, graph, or deterministic schematic fallback capture.
- `"viewport"`: Currently visible browser or webview window area.
- `"crop"`: Bounded rectangular region of interest.

---

## 6. Storage & Cloud Synchronization Architecture

### 6.1 Split-DB Architecture

To guarantee thread safety and prevent lock contention with core application data, bug recording utilizes an isolated SQLite database:

- Path: `.logs/recorded-bugs/bugs.db`.
- Mode: WAL mode (`PRAGMA journal_mode = WAL; PRAGMA foreign_keys = ON; PRAGMA busy_timeout = 5000;`).

### 6.2 Offline-First Sync & Cloud Quota Management

- Offline Cache: Serialized into local IndexedDB/localStorage key `cat:recorder:offline_sessions`.
- Auto-Flush: Network listener flushes pending records on `window.addEventListener('online')`.
- Supabase Quota Enforcer:
  - Maximum storage quota per workspace: **450 MB** (overflow emits `18254` `BUG-STORAGE-QUOTA-EXCEEDED`).
  - Eviction Policy: Automated 14-day Time-To-Live (TTL). Records older than 14 days with status `closed` are purged locally and remotely.

---

## 7. Prompt Synthesis, Presentation Mode & Autonomous ZIP Packaging

### 7.1 V6 Prompt Output (Tree Swarm & Brain Roadmap)

Generates high-precision markdown instructions adhering to the V6 agent prompt format:

- Tree Swarm Hierarchy with coordinator and worker responsibilities.
- Granular roadmap linking reproduction steps directly to codebase files.
- Atomic GitMap commit standards (`gitmap cbf`).
- Embedded reproduction POSIX and PowerShell commands.

### 7.2 V7 Prompt Output & Presentation Lightweight Smart Mode

- **V7 Prompt**: Generates context-aware adaptive prompt instructions tailored for constrained reasoning windows.
- **Presentation / HTML Smart Mode** ([`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md)): When SQLite/ZIP telemetry is unnecessary, emits a compact smart fix prompt containing strictly `file:line` (`isInferred` flag when `line === 0`), `methodName`, deterministic `xpath`, and standalone single-file `report.html` output.

### 7.2.1 Exact Sample Generated Prompt Templates (`AI_BUG_REPORT.md`, V6, V7 & Per-Step)

```text

# UI Bug: Failed to persist split-db configuration

Work on the current repository.

## Overview

- **Session ID**: `ses_20261117_004512_891`
- **Duration**: 14s
- **Initial Route**: `/settings/database`
- **Final Route**: `/settings/database`
- **Total Recorded Steps**: 4
- **Screenshots Attached**: 2

## Sequential Reproduction Steps

1. [14:05:12] [CLICK] Clicked 'Apply Split-DB' on Apply Split-DB [XPath: `//*[@id="btn-apply-split-db"]`]
   - **Backend IPC**: `apply_split_db_config` (Status: `Error`, 48ms)
   - **Backend Error**: [18251] sqlite3_open_v2 failed: read-only database

## Attachments

1. [Screenshot | Sequence 01](file;.logs/recorded-bugs/ses_20261117_004512_891/screenshots/step-01-shot-1.png)

## Execution Directives

1. Git pull BEFORE starting any work and author spec in `02-spec/21-app/XX-<slug>/`.
2. Search codebase exclusively via GitMap (`gitmap aum search`, `gitmap find`, `gitmap cat`).
3. Keep functions <= 15 lines, zero nested ifs, positive is*/has* booleans, Type enums, No Silent Errors.

```

> **Per-Step Blast Radius Template (`generateStepFixPrompt`):** Includes `Previous Step (-1)`, `Current Step (0)`, `Next Step (+1)`, resolved `Frontend Component & Source` (`file:line -> methodName`), `Backend Command & Handler`, non-piped CLI inspection commands (`agm bug event <id> <step> --blast-radius 2`), and step attachments pointing strictly to `.logs/recorded-bugs/<id>/AI_BUG_REPORT.md` (never hardcoded legacy plan IDs).

### 7.3 Dynamic Middle Text Variation Rotation

To prevent repetitive prompt saturation during iterative testing cycles, the rerun engine dynamically cycles through 10 distinct middle text variations:

$$\text{Index} = (\text{startIdx} + \text{round} - 1) \pmod{10}$$

1. `"Rerunning step sequence with strict error tracking..."`
2. `"Re-executing captured interaction flow with telemetry verification..."`
3. `"Reproducing defect steps under active process inspection..."`
4. `"Validating system state against recorded event timeline..."`
5. `"Executing automated replay sequence for regression analysis..."`
6. `"Re-triggering recorded user workflow with backend logging..."`
7. `"Performing deterministic step playback and boundary validation..."`
8. `"Tracing execution path through recorded reproduction checkpoints..."`
9. `"Re-evaluating interaction sequence against expected state..."`
10. `"Running targeted regression audit across recorded steps..."`

### 7.4 Human-Action Instruction Synthesis (`formatHumanActionInstruction`)

For clear, natural AI ingestion, raw DOM actions are transformed into concise human directives:

- Clicks: `"click on the '{cleanLabel}' {componentType}"`
- Inputs: `"enter \"{value}\" into the '{cleanLabel}' input field"`
- Drag/ROI: `"drag {handle} of the '{cleanLabel}' region"`
- Hover: `"hover over the '{cleanLabel}' element"`
- Navigations: `"navigate to '{screenName}' (route: {route})"`
- Format: `Step #{seqNumber} (+{elapsedMs}ms): On {screenName} (route: {route}), {actionPhrase} (XPath: {xpath}) [Source: {file} | Backend: {handler}]. Evidence: {link}.`

### 7.5 Autonomous ZIP Package Structure

The export utility packs a fully self-contained artifact matching [`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §4.3 and [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §4:

```text
bug_<id>_reproduce.zip
├── manifest.json                  # Validated against BugBundleManifest JSON Schema
├── AI_BUG_REPORT.md               # Human & Blind-AI summary + V6/V7 prompt block
├── report.html                    # Optional single-file Presentation Mode report (006)
├── steps.db                       # Standalone SQLite slice (001 §3.4)
├── telemetry.json                 # Redacted master record + ordered step_event.json stream
├── reproduce.sh                   # POSIX shell replay & verification script (UNIX LF)
├── reproduce.ps1                  # PowerShell replay & verification script
├── reproduce.bat                  # Optional Windows cmd wrapper calling reproduce.ps1
└── screenshots/                   # WebP/PNG before and after images
    ├── step_001_before.webp
    ├── step_001_after.webp
    └── ...
```

---

## 8. CLI Parity Suite (`agm bug` / `gitmap bug`)

All UI actions map 1:1 to command-line operations (full flag contract in [`005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md) §5):

| CLI Command | Equivalent UI Action |
| :--- | :--- |
| `agm bug record --route /settings` | Click "Start Recording" button in HUD |
| `agm bug list --status recorded` | Open Bug Event Explorer / Previous Bugs Modal |
| `agm bug show <id>` | Open Bug Summary & Status History Header |
| `agm bug steps <id>` | View Step Timeline Table |
| `agm bug logs <id>` | View Tier 1 Backend Hydration Logs |
| `agm bug urls <id>` | View Session Route History |
| `agm bug errors <id>` | Filter Timeline to Captured Errors |
| `agm bug audit <id>` | Run Schema, Redaction & Orphan Asset Audit |
| `agm bug screenshot <id> <step>` | Open Tier 2 Screenshot Lightbox / Copy Path |
| `agm bug md <id> --prompt v6\|v7` | Click "Copy V6/V7 Prompt" |
| `agm bug diff <idA> <idB>` | Compare Two Recorded Sessions |
| `agm bug triage <id> --p1 --high` | Select Priority & Severity dropdowns |
| `agm bug export <id> --zip` | Click "Download ZIP" button |
| `agm bug export <id> --html` | Click "Export Presentation HTML" button |
| `agm bug import <zipPath>` | Import External Bug Bundle |
| `agm bug prune --days 14` | Evict Closed Records Beyond TTL / 450MB |
| `agm bug rerun <id> --speed 2x` | Click "Play" in Replay Spotlight Overlay |
| `agm bug verify <id> --headless` | Click "Verify Rerun" Regression Gate |

---

## 9. Pipeline Verification Checklist

- [ ] Floating HUD maintains `rounded-[6px]`, `overflow-visible`, `8px` boundary clamping, and `data-recorder-hud="true"`.
- [ ] Event Explorer enforces fixed `w-1.5` splitter and restores `[data-step-row]` focus on lightbox close.
- [ ] 10-step SVG `<foreignObject>` rasterization executes without `getDisplayMedia` and degrades cleanly to canvas fallback.
- [ ] `bug_<id>_reproduce.zip` includes `manifest.json`, `AI_BUG_REPORT.md`, `steps.db`, `telemetry.json`, `reproduce.sh`, `reproduce.ps1`, and `screenshots/`.
- [ ] All 18 CLI subcommands (`record`..`verify`, including `export --html` and `rerun`) map 1:1 to UI actions.

---

## 10. Cross-References

| Document | Purpose |
| :--- | :--- |
| [001-bug-record-schema-spec.md](./001-bug-record-schema-spec.md) | SQLite Split-DB DDL, 7-state FSM, redaction contract, `18250`–`18260` |
| [003-blind-readiness-audit-spec.md](./003-blind-readiness-audit-spec.md) | 9-dimensional readiness audit & G1–G9 convergence |
| [004-ui-hud-and-explorer-spec.md](./004-ui-hud-and-explorer-spec.md) | TypeScript HUD, DOM interceptor, `interceptedSafeInvoke`, replay speeds |
| [005-cli-and-cross-stack-adapters-spec.md](./005-cli-and-cross-stack-adapters-spec.md) | Transport map, hydration, ZIP/HTML/CLI suite, cross-stack adapters |
| [006-presentation-lightweight-mode-spec.md](./006-presentation-lightweight-mode-spec.md) | Lightweight Presentation/HTML smart fixes & `report.html` |
| [007-blind-ai-400-step-bug-recording-roadmap.md](./007-blind-ai-400-step-bug-recording-roadmap.md) | Granular 400-step Blind-AI roadmap |
| [008-bug-recording-checklists-and-gates.md](./008-bug-recording-checklists-and-gates.md) | Master checklists, `AC-BUG-001..012`, verification gates |
| [error-codes.json](./error-codes.json) | Registered `BUG` codes (`18250`–`18260`) |
| [Notifications Subsystem](../05-notifications/readme.md) | Toast deck & `ErrorModal` escalation integration |
