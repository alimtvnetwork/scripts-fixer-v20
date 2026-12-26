# CLI Parity, Dual Transport, ZIP/HTML Bundler & Cross-Stack Adapters Specification

**Version:** 3.3.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Scope:** Dual Transport (`BACKEND_COMMAND_MAP`), Hydration, ZIP & `report.html` Packaging, CLI Suite (`record`, `triage`, `rerun`, `export --html`), and Cross-Stack Adapters

---

## 1. Executive Summary

This specification defines the backend transport contract (`BACKEND_COMMAND_MAP`), stop-time telemetry hydration, autonomous ZIP and standalone HTML packaging (`AI_BUG_REPORT.md`, V6/V7 markdown, `report.html`, `reproduce.sh`, `reproduce.ps1`), the complete CLI command suite (`agm bug` / `gitmap bug`), and concrete adapter contracts for **TypeScript**, **Go**, **Python**, and **PHP/HTML**.

---

## 2. `BACKEND_COMMAND_MAP` (IPC + HTTP REST Dual Transport)

Every frontend or CLI operation resolves through a single logical command map supporting both Desktop IPC (Tauri / Electron) and HTTP REST (`/api/v1/bugs/...`).

| Logical Key | IPC Command | HTTP Method & Route | Request Payload | Response Envelope |
| :--- | :--- | :--- | :--- | :--- |
| `bug:start` | `bug_record_start` | `POST /api/v1/bugs/sessions` | `{ route, title?, userEnvironment }` | `{ isSuccess, data: { bugId, sessionId } }` |
| `bug:append_step` | `bug_record_append_step` | `POST /api/v1/bugs/{bugId}/steps` | `StepEventDto` + optional base64 images | `{ isSuccess, data: { stepId, stepNumber } }` |
| `bug:stop` | `bug_record_stop` | `POST /api/v1/bugs/{bugId}/stop` | `{ durationMs, stepCount }` | `{ isSuccess, data: { bugRecord, hydratedCount } }` |
| `bug:list` | `bug_record_list` | `GET /api/v1/bugs` | `?status=&severity=&limit=` | `{ isSuccess, data: BugRecordDto[] }` |
| `bug:get` | `bug_record_get` | `GET /api/v1/bugs/{bugId}` | `{ bugId }` | `{ isSuccess, data: { record, steps, history } }` |
| `bug:triage` | `bug_record_triage` | `PATCH /api/v1/bugs/{bugId}/status` | `{ status, priority?, severity?, reason?, changedBy }` | `{ isSuccess, data: BugRecordDto }` |
| `bug:export_zip` | `bug_record_export_zip` | `POST /api/v1/bugs/{bugId}/export` | `{ outputDir?, isRedacted }` | `{ isSuccess, data: { zipPath, sizeBytes } }` |
| `bug:export_html` | `bug_record_export_html` | `POST /api/v1/bugs/{bugId}/export/html` | `{ outputPath?, isRedacted }` | `{ isSuccess, data: { htmlPath, sizeBytes } }` |
| `bug:rerun` | `bug_record_rerun` | `POST /api/v1/bugs/{bugId}/rerun` | `{ speed, hasHeadlessRerun }` | `{ isSuccess, data: { isPassed, failedStep? } }` |
| `bug:verify` | `bug_record_verify` | `POST /api/v1/bugs/{bugId}/verify` | `{ hasHeadlessRerun }` | `{ isSuccess, data: { isPassed, failedStep? } }` |

### 2.1 TypeScript Dual-Transport Resolver

```typescript
export const BACKEND_COMMAND_MAP = {
  'bug:start': { ipc: 'bug_record_start', method: 'POST', path: '/api/v1/bugs/sessions' },
  'bug:append_step': { ipc: 'bug_record_append_step', method: 'POST', path: '/api/v1/bugs/{bugId}/steps' },
  'bug:stop': { ipc: 'bug_record_stop', method: 'POST', path: '/api/v1/bugs/{bugId}/stop' },
  'bug:list': { ipc: 'bug_record_list', method: 'GET', path: '/api/v1/bugs' },
  'bug:get': { ipc: 'bug_record_get', method: 'GET', path: '/api/v1/bugs/{bugId}' },
  'bug:triage': { ipc: 'bug_record_triage', method: 'PATCH', path: '/api/v1/bugs/{bugId}/status' },
  'bug:export_zip': { ipc: 'bug_record_export_zip', method: 'POST', path: '/api/v1/bugs/{bugId}/export' },
  'bug:export_html': { ipc: 'bug_record_export_html', method: 'POST', path: '/api/v1/bugs/{bugId}/export/html' },
  'bug:rerun': { ipc: 'bug_record_rerun', method: 'POST', path: '/api/v1/bugs/{bugId}/rerun' },
  'bug:verify': { ipc: 'bug_record_verify', method: 'POST', path: '/api/v1/bugs/{bugId}/verify' },
} as const;
```

---

## 3. Stop-Time Backend Telemetry Hydration

When `bug:stop` is invoked, the backend executes deterministic hydration before finalizing `bug_records.updated_at`:

1. **Windowed Log Correlation**: Query the backend ring-buffer / structured log file for entries between `bug_records.created_at` and `stopTime` (`±2000ms` skew window).
2. **Step Enrichment**: For each step in `bug_telemetry_events`, match overlapping IPC/HTTP traces by timestamp and `route`, populating `backend_context_json` (`processId`, `instanceId`, `transport`, `commandName`, `httpStatus`, `durationMs`, `recentLogs`) and `has_backend_trace = 1`.
3. **Redaction Pass**: Run the PII/secret redactor ([`001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md) §6) over all newly hydrated `backend_context_json` and `backend_trace` fields before committing to SQLite.

---

## 4. ZIP Bundler, `AI_BUG_REPORT.md`, `report.html` & Replay Scripts

### 4.1 Archive Layout (`bug_<id>_reproduce.zip`)

```text
bug_<id>_reproduce.zip
├── manifest.json          # Validated against BugBundleManifest JSON Schema (001 §4.3)
├── AI_BUG_REPORT.md       # Human & Blind-AI readable summary + V6/V7 prompt block
├── report.html            # Optional standalone single-file HTML report (006 §5.2)
├── steps.db               # Standalone SQLite slice (001 §3.4)
├── telemetry.json         # Redacted master record + ordered step_event.json array
├── reproduce.sh           # POSIX shell replay & verification script (UNIX LF)
├── reproduce.ps1          # PowerShell replay & verification script
├── reproduce.bat          # Optional Windows cmd wrapper calling reproduce.ps1
└── screenshots/
    ├── step_001_before.webp
    ├── step_001_after.webp
    └── ...
```

### 4.2 `AI_BUG_REPORT.md`, `report.html`, `reproduce.sh` & `reproduce.ps1` Contract

- **`AI_BUG_REPORT.md`**: Contains metadata table (`bugId`, `status`, `severity`, `priority`, `route`, `isRedacted`), ordered reproduction steps using `formatHumanActionInstruction`, extracted console/backend errors, and embedded V6 (Tree Swarm + atomic `gitmap cbf` commit template) or V7 (lightweight adaptive) prompt section.
- **`report.html` (`export --html`)**: Self-contained presentation artifact adhering to [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) §5.2 with embedded redacted telemetry JSON and one-click Presentation Smart Fix prompt copy.
- **`reproduce.sh` (UNIX LF)**:

  ```bash
  #!/usr/bin/env bash
  set -euo pipefail
  sqlite3 steps.db "PRAGMA foreign_keys = ON; SELECT step_number, event_type, route FROM bug_telemetry_events ORDER BY step_number;"
  if command -v agm >/dev/null 2>&1; then
    agm bug verify --bundle ./manifest.json
  fi
  ```

- **`reproduce.ps1`**:

  ```powershell
  $ErrorActionPreference = 'Stop'
  if (Get-Command sqlite3 -ErrorAction SilentlyContinue) {
    sqlite3 steps.db "PRAGMA foreign_keys = ON; SELECT step_number, event_type, route FROM bug_telemetry_events ORDER BY step_number;"
  }
  if (Get-Command agm -ErrorAction SilentlyContinue) {
    agm bug verify --bundle ./manifest.json
  }
  ```

### 4.3 Complete Copyable Pure TypeScript PKZIP 2.0 & SHA-256 Manifest Builder

Implement deterministic PKZIP 2.0 bundling (`src/lib/recorder/zip-builder.ts`, `zip-manifest.ts`) with ZERO third-party archive dependencies so AI agents and offline desktops can extract verified bundles natively:

```typescript
// src/lib/recorder/zip-builder.ts (modular CRC32 + PKZIP 2.0 Writer)
const CRC_TABLE = (() => {
  const tbl = new Uint32Array(256);
  for (let i = 0; i < 256; i++) {
    let c = i;
    for (let k = 0; k < 8; k++) c = (c & 1) !== 0 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    tbl[i] = c >>> 0;
  }
  return tbl;
})();

export function computeCrc32(bytes: Uint8Array): number {
  let crc = 0xffffffff;
  for (let i = 0; i < bytes.length; i++) crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}

export interface ZipEntryInput { path: string; data: Uint8Array; mtime?: Date; }

function encodeDosTimeAndDate(date: Date): { dosTime: number; dosDate: number } {
  const year = Math.max(1980, date.getFullYear()) - 1980;
  const dosDate = (year << 9) | ((date.getMonth() + 1) << 5) | date.getDate();
  const dosTime = (date.getHours() << 11) | (date.getMinutes() << 5) | Math.floor(date.getSeconds() / 2);
  return { dosTime, dosDate };
}

function buildLocalHeader(nameBytes: Uint8Array, crc: number, size: number, dosTime: number, dosDate: number): Uint8Array {
  const buf = new ArrayBuffer(30 + nameBytes.length);
  const view = new DataView(buf);
  view.setUint32(0, 0x04034b50, true);
  view.setUint16(4, 20, true);
  view.setUint16(6, 0x0800, true);
  view.setUint16(8, 0, true);
  view.setUint16(10, dosTime, true);
  view.setUint16(12, dosDate, true);
  view.setUint32(14, crc, true);
  view.setUint32(18, size, true);
  view.setUint32(22, size, true);
  view.setUint16(26, nameBytes.length, true);
  new Uint8Array(buf, 30).set(nameBytes);
  return new Uint8Array(buf);
}

function buildCentralHeader(nameBytes: Uint8Array, crc: number, size: number, offset: number, dosTime: number, dosDate: number): Uint8Array {
  const buf = new ArrayBuffer(46 + nameBytes.length);
  const view = new DataView(buf);
  view.setUint32(0, 0x02014b50, true);
  view.setUint16(4, 20, true);
  view.setUint16(6, 20, true);
  view.setUint16(8, 0x0800, true);
  view.setUint16(10, 0, true);
  view.setUint16(12, dosTime, true);
  view.setUint16(14, dosDate, true);
  view.setUint32(16, crc, true);
  view.setUint32(20, size, true);
  view.setUint32(24, size, true);
  view.setUint16(28, nameBytes.length, true);
  view.setUint32(42, offset, true);
  new Uint8Array(buf, 46).set(nameBytes);
  return new Uint8Array(buf);
}

export function createZipArchive(entries: ZipEntryInput[]): Uint8Array {
  const encoder = new TextEncoder();
  const localParts: Uint8Array[] = [];
  const centralParts: Uint8Array[] = [];
  let offset = 0;

  entries.forEach((entry) => {
    const cleanName = entry.path.replace(/^\/+/, '');
    const nameBytes = encoder.encode(cleanName);
    const crc = computeCrc32(entry.data);
    const { dosTime, dosDate } = encodeDosTimeAndDate(entry.mtime ?? new Date());
    const localHeader = buildLocalHeader(nameBytes, crc, entry.data.length, dosTime, dosDate);
    centralParts.push(buildCentralHeader(nameBytes, crc, entry.data.length, offset, dosTime, dosDate));
    localParts.push(localHeader, entry.data);
    offset += localHeader.length + entry.data.length;
  });

  const centralSize = centralParts.reduce((sum, p) => sum + p.length, 0);
  const eocd = new ArrayBuffer(22);
  const eocdView = new DataView(eocd);
  eocdView.setUint32(0, 0x06054b50, true);
  eocdView.setUint16(8, entries.length, true);
  eocdView.setUint16(10, entries.length, true);
  eocdView.setUint32(12, centralSize, true);
  eocdView.setUint32(16, offset, true);
  return concatBytes([...localParts, ...centralParts, new Uint8Array(eocd)]);
}

function concatBytes(parts: Uint8Array[]): Uint8Array {
  const total = parts.reduce((sum, p) => sum + p.length, 0);
  const out = new Uint8Array(total);
  let cursor = 0;
  parts.forEach((p) => { out.set(p, cursor); cursor += p.length; });
  return out;
}
```

- **Mandatory `manifest.json` (`schemaVersion: "2.0"`):** Compute per-entry lowercase `sha256Hex` over UTF-8/PNG `Uint8Array` payloads (plus overall archive SHA-256 in clipboard directive) and fail with `BUG-EXPORT-ZIP-FAILED` (`18257`) if any required artifact (`AI_BUG_REPORT.md`, `session.json`, `errors.json`) is omitted.

### 4.4 How to Publish & Share Bug Reports End-to-End (All 7 Channels)

| Publish Channel | Entrypoint (`UI` / `CLI`) | Step-by-Step Wire Flow & Output Artifacts | Failure Routing |
| :--- | :--- | :--- | :--- |
| **1. Disk & Split-DB Persist** | Auto on stop or `[ Save Bundle ]` | `flushCachedSessionScreenshotsToDisk(session)` -> `flushPendingScreenshotWrites(session.id)` -> `sanitizePathOnlyValue(session)` -> `invoke('save_recorded_bug_session', { session })` -> writes `.logs/recorded-bugs/<id>/{session.json,AI_BUG_REPORT.md,screenshots/}`. | `captureError` (`BUG-18251`) + toast |
| **2. `.zip` Bundle + Clipboard** | `[ Export ZIP ]` or `agm bug export --zip` | `buildBugBundleZipArtifacts(session)` builds all 12 files -> `createZipArchive(entries)` -> downloads `agm-bug-report-<id>.zip` -> copies PowerShell `Expand-Archive -Path "$env:USERPROFILE\Downloads\agm-bug-report-<id>.zip" ...` + V6 fix prompt to clipboard. | `captureError` (`BUG-18257`) + warning fallback |
| **3. Direct `Send to IDE`** | HUD / Explorer / Previous Bugs `[ Send to IDE ]` | `generateV6LetterlyPrompt(session)` -> flush cached PNGs -> collect repo-relative screenshot paths -> `dispatchToIde({ promptContent, actionLabel: 'Bug report', mediaPaths, isCopyToClipboard: true })` (CDP target inject + clipboard backup). | `captureError` (`BUG-18260`) + toast |
| **4. Standalone `report.html`** | `[ Export HTML ]` / Presentation mode | `buildPresentationHtmlReport(payload)` escapes JSON via `escapeJsonForHtmlScript` (`<` -> `\u003c`), inlines interactive step table + before/after image toggle + `file:line`, `methodName`, `xpath`, writes `report.html` (`006 §5.3`). | `BUG-18257` |
| **5. Email Bug Report** | `[ Email Bug ]` (`mailto:` / backend SMTP) | Client: `buildBugEmailContent(session)` opens `mailto:?subject=...&body=...` (capped `1800` chars) AND copies complete `Subject + V6 Prompt` to clipboard (`trackWarning` on popup block). Server/CLI: `dispatch_email_with_failover` delivers rich HTML summary card via configured SMTP vault (`05-notifications/005 §3.1`). | `trackWarning` / `NOTIF-18307` |
| **6. CLI Cross-Repo Share** | `agm bug export <id>` / `agm bug import <dir\|zip>` | `export` writes portable directory or `.zip` with `manifest.json`; `import` validates schema + `sha256` checksums, rewrites workspace root cleanly, and inserts into `.logs/recorded-bugs/` + `steps.db`. | `BUG-18251` / `18257` |
| **7. Supabase Cloud Audit Sync** | Optional fleet cloud sync | Enforces **`450 MB` bucket quota** and **`14-day` FIFO TTL purge** before upload -> uploads redacted `.zip` + thumbnails to `recorded-bugs/<machineId>/<id>/` -> returns signed expiring link with zero credentials. | `trackWarning` + local disk retention preserved |

---

## 5. Full CLI Suite (`agm bug` / `gitmap bug`)

All commands support `--json` for machine-readable output and return `0` on success or the mapped `BUG-*` error code (`18250`–`18260`) on failure.

| Command | Flags & Arguments | Behavior |
| :--- | :--- | :--- |
| `record` | `--route <path> [--title <str>] [--severity <sev>] [--json]` | Starts or programmatically records a bug session into `.logs/recorded-bugs/bugs.db`. |
| `list` | `[--status <s>] [--severity <sev>] [--limit <n>] [--json]` | Lists bug records ordered by `created_at DESC`. |
| `show` | `<bugId\|seq\|bug-NN\|04-bug\|--latest> [--json]` | Resolves session across merged stores by ID, sequence/alias (`04`, `#04`, `bug-04`, `04-bug`), slug, or `--latest` and prints summary counts. |
| `steps` | `<bugId> [--from <n>] [--to <n>] [--json]` | Lists ordered `bug_telemetry_events` (`ORDER BY step_number ASC`). |
| `logs` | `<bugId> [--step <n>] [--level <lvl>] [--json]` | Prints hydrated `backend_context_json.recentLogs` across steps. |
| `urls` | `<bugId> [--json]` | Lists unique visited `route` / URL transitions in chronological order. |
| `errors` | `<bugId> [--json]` | Lists all steps where `error_message IS NOT NULL` or `error_code IS NOT NULL`. |
| `audit` | `<bugId> [--json]` | Runs schema, redaction, and orphan-screenshot checks against the record. |
| `screenshot` | `<bugId> <stepNumber> --variant before\|after [--base64] [--open]` | Outputs relative path, base64 data URI (`--base64`), or opens in OS viewer (`--open`). |
| `md` | `<bugId> [--prompt v6\|v7\|smart] [--mode lightweight\|presentation] [--out <file>]` | Synthesizes `AI_BUG_REPORT.md` (V6/V7) or Presentation Smart Fix markdown (`006`). |
| `diff` | `<bugIdA> <bugIdB> [--json]` | Compares step sequences, routes, and error codes between two recordings. |
| `triage` | `<bugId> --status <s> [--priority p0..p3] [--severity <sev>] [--reason <str>]` | Validates FSM transition (rejecting invalid jumps with `18255`), updates record, and appends `bug_status_history`. |
| `export` | `<bugId> (--zip \| --html) [--out <path>] [--no-redact]` | Generates self-contained `bug_<id>_reproduce.zip` (`--zip`) or standalone single-file `report.html` (`--html`). |
| `import` | `<zipPath> [--json]` | Validates `manifest.json` + `steps.db` and imports into local `.logs/recorded-bugs/bugs.db`. |
| `prune` | `[--days 14] [--status closed] [--dry-run]` | Enforces 450 MB quota and 14-day TTL eviction policy. |
| `rerun` | `<bugId> [--speed 0.5x\|1x\|2x\|4x] [--headless] [--json]` | Replays recorded interactions at selected speed multiplier and outputs divergence diff or `18253`. |
| `verify` | `<bugId \| --bundle manifest.json> [--headless] [--json]` | Runs deterministic replay/assertion gate; exits `0` on pass, `18253` on failure. |

### 5.1 Complete CLI Cookbook & Worked Sample Outputs (All 18 Subcommands)

Every `agm bug` subcommand outputs ANSI color tables to TTY and normalized `CliEnvelope` JSON when `--json` is passed. Standard error exit codes: `1` = runtime / missing artifact (`18251..18260`), `2` = CLI usage error (`E1000` / `E1001`).

1. **`agm bug record` (start / stop / attach session telemetry):**

   ```bash
   agm bug record --start --slug "modal-focus-drift" --route "/settings" --json
   ```

   ```json
   { "status": "ok", "command": "bug record", "target": "rec-1795935372", "data": { "state": "recording", "outputDir": ".logs/recorded-bugs/rec-1795935372" } }
   ```

2. **`agm bug list` (`ls` / `history` — inspect recent bug sessions):**

   ```bash
   agm bug ls --limit 3
   ```

   ```text
   Recorded Bug Sessions (latest 3)
   +------------------+--------+----------------------------+-------+--------+------------+
   | Session ID       | BugSeq | Slug / Title               | Steps | Errors | Route      |
   +------------------+--------+----------------------------+-------+--------+------------+
   | rec-1795935372   | 01-bug | modal-focus-drift          |    14 |      1 | /settings  |
   | rec-1795811044   | 02-bug | toast-swipe-snapback       |     9 |      0 | /dashboard |
   | rec-cli-91a4f2   | 03-bug | cli-bundle-crc-mismatch    |     4 |      2 | /cli       |
   +------------------+--------+----------------------------+-------+--------+------------+
   ```

3. **`agm bug show` (`inspect` / `view` / `get` / `--latest`):**

   ```bash
   agm bug show --latest --json
   ```

   ```json
   {
     "status": "ok",
     "command": "bug show",
     "target": "rec-1795935372",
     "data": { "bugSeq": "01-bug", "eventsCount": 14, "errorsCount": 1, "screenshotsCount": 6, "finalRoute": "/settings" }
   }
   ```

4. **`agm bug steps` (`events` / `list-steps` — filter recorded user/network/error steps):**

   ```bash
   agm bug steps rec-1795935372 --limit 2
   ```

   ```text
   Step   Type        Method / Action               Source Location                            Route
   #1     click       handleOpenNotificationModal   src/components/notifications/Badge.tsx:44  /dashboard
   #2     ipc_call    mark_notifications_read       src-tauri/crates/agm-shell/src/cmd.rs:71   /settings
   ```

5. **`agm bug step` (`event` — inspect one step with full XPath & DOM context):**

   ```bash
   agm bug step --latest 1 --json
   ```

   ```json
   {
     "status": "ok",
     "command": "bug step",
     "target": "rec-1795935372",
     "data": {
       "stepNumber": 1,
       "type": "click",
       "source": "src/components/notifications/Badge.tsx:44",
       "xpath": "/html/body/div[1]/header/div[2]/button[2]"
     }
   }
   ```

6. **`agm bug screenshot` (`snap` / `image` — resolve Before/After PNG paths):**

   ```bash
   agm bug screenshot rec-1795935372 --step 1 --phase before --json
   ```

   ```json
   { "status": "ok", "command": "bug screenshot", "target": "rec-1795935372", "data": { "phase": "before", "path": ".logs/recorded-bugs/rec-1795935372/screenshots/step_001_before.png" } }
   ```

7. **`agm bug errors` (`err` — correlate caught exceptions & backend `AppError` records):**

   ```bash
   agm bug errors --latest --json
   ```

   ```json
   { "status": "ok", "command": "bug errors", "target": "rec-1795935372", "data": { "count": 1, "errors": [{ "code": "BUG-18259", "source": "EventExplorerModal.tsx:71", "message": "Focus restoration missed [data-step-row=\"1\"]" }] } }
   ```

8. **`agm bug logs` (`log` / `console` — tail browser console + `logs/app.log`):**

   ```bash
   agm bug logs rec-1795935372 --limit 2
   ```

   ```text
   [Console Logs (last 2)]
   2026-11-29T13:16:12Z WARN  [EventSnapshotPreview] Snapshot image fallback triggered
   [App Log Tail (last 2)]
   2026-11-29T13:16:13Z INFO  agm_modules::audit::bug_saver: Persisted AI_BUG_REPORT.md
   ```

9. **`agm bug urls` (`url` / `network` — inspect captured HTTP requests, status, latency):**

   ```bash
   agm bug urls rec-1795935372 --json
   ```

   ```json
   { "status": "ok", "command": "bug urls", "target": "rec-1795935372", "data": { "count": 1, "urls": [{ "method": "POST", "url": "http://localhost:8045/api/notifications/read", "status": 200, "durationMs": 4 }] } }
   ```

10. **`agm bug system` (`ops` / `sys` — inspect OS/file/process ops executed during recording):**

    ```bash
    agm bug system rec-1795935372 --json
    ```

    ```json
    { "status": "ok", "command": "bug system", "target": "rec-1795935372", "data": { "count": 1, "ops": [{ "op": "persist_session_disk", "path": ".logs/recorded-bugs/rec-1795935372", "status": "ok" }] } }
    ```

11. **`agm bug audit` (`telemetry` — tail raw UI audit interaction SQLite store):**

    ```bash
    agm bug audit --limit 2 --json
    ```

    ```json
    { "status": "ok", "command": "bug audit", "target": null, "data": { "count": 2, "entries": [{ "trigger": "click", "action": "handleOpenNotificationModal", "sourceFile": "src/components/notifications/Badge.tsx" }] } }
    ```

12. **`agm bug switches` (`ff` — inspect fast-forward / instance switch events captured near failure):**

    ```bash
    agm bug switches --limit 2 --json
    ```

    ```json
    { "status": "ok", "command": "bug switches", "target": null, "data": { "count": 1, "switches": [{ "fromInstance": "default", "toInstance": "3-1881", "durationMs": 840, "outcome": "ok" }] } }
    ```

13. **`agm bug md` (`markdown` — emit V6/V7 or Presentation Smart `[--mode lightweight | --prompt smart]` + `--out`):**

    ```bash
    agm bug md --latest --prompt smart --out .logs/presentation-fix.md --json
    ```

    ```json
    { "status": "ok", "command": "bug md", "target": "rec-1795935372", "data": { "path": ".logs/presentation-fix.md", "markdown": "# Presentation Fix: modal-focus-drift\n\n- **Mode:** `lightweight` (TS/HTML Source Link + Method + XPath)..." } }
    ```

14. **`agm bug report` (file non-interactive CLI bug envelope v2.0 with `--variables` and `--stack`):**

    ```bash
    agm bug report --title "DevTools JSON timeout" --session rec-1795935372 --variables '{"port":9222}' --stack "scan.rs:511" --json
    ```

    ```json
    { "schemaVersion": "2.0", "status": "ok", "command": "bug report", "data": { "sessionId": "rec-cli-91a4f2", "title": "DevTools JSON timeout", "reportPath": ".logs/recorded-bugs/rec-cli-91a4f2/AI_BUG_REPORT.md" } }
    ```

15. **`agm bug diff` (`compare` — compare two bug sessions for regressions & delta steps):**

    ```bash
    agm bug diff rec-1795811044 rec-1795935372 --json
    ```

    ```json
    { "status": "ok", "command": "bug diff", "target": "rec-1795811044..rec-1795935372", "data": { "addedErrors": 1, "stepDelta": 5, "changedRoutes": ["/settings"] } }
    ```

16. **`agm bug export` (export portable directory, `--zip`, `--md`, or `--html` presentation report):**

    ```bash
    agm bug export rec-1795935372 --zip --out ./exports/bug-1795935372.zip --json
    ```

    ```json
    { "status": "ok", "command": "bug export", "target": "rec-1795935372", "data": { "format": "zip", "path": "./exports/bug-1795935372.zip", "sha256": "8b7d4e1f..." } }
    ```

17. **`agm bug import` (ingest portable ZIP or extracted bug bundle folder with SHA-256 verification):**

    ```bash
    agm bug import ./exports/bug-1795935372.zip --json
    ```

    ```json
    { "status": "ok", "command": "bug import", "target": "rec-1795935372", "data": { "importedSteps": 14, "verifiedSha256": true, "destDir": ".logs/recorded-bugs/rec-1795935372" } }
    ```

18. **`agm bug verify` (deterministic headless replay / schema gate + error envelope sample):**

    ```bash
    agm bug verify --bundle .logs/recorded-bugs/rec-1795935372/manifest.json --headless --json
    ```

    Error sample when a session ID does not exist (exit `1`, code `18251`):

    ```json
    { "status": "error", "command": "bug show", "target": "missing-id", "error": { "code": "BUG-18251", "message": "Bug session 'missing-id' not found in .logs/recorded-bugs" } }
    ```

### 5.2 Deterministic Session & Sequence Alias Resolution (`resolve_bug_session_dir_by_target`)

Both CLI (`agm bug show|steps|step|md|urls|logs|errors`) and repository lookup merge recorded-bug directories across the local repository `.logs/recorded-bugs/` and application data directory fallback (retaining newest `mtime` per session ID, sorted newest-first) and resolve targets deterministically:

1. **Latest Alias:** Empty string, `latest`, or `--latest` selects the newest session (`list.first()`).
2. **Exact Session ID:** Case-insensitive exact folder/session ID (`rec-*`).
3. **Sequence / Alias Token (`parse_seq_target_num`):** Normalizes lowercase, strips leading `#`, strips trailing `-bug` / `_bug`, strips leading `bug-` / `bug_` / `bug`, and requires purely ASCII digits `>= 1`. Matches `session.json` fields `sessionSeq` or `bugSeq` (`04`, `4`, `#04`, `04-bug`, `bug-04`, `BUG04` -> sequence `4`).
4. **Guarded Positional Fallback:** Only when no explicit `sessionSeq` / `bugSeq` exists on a folder at legacy inverted offset `list[list.len() - num]`, preventing newer un-migrated metadata from colliding with explicit sequences.
5. **Slug Exact Match:** Case-insensitive match against `session.json` `slug`.
6. **Non-Numeric ID Substring Fallback:** Runs ONLY when `parse_seq_target_num` returns `None` so numeric queries like `"04"` never falsely match an unrelated `rec-*04*` timestamp/random suffix.
7. **Direct CLI Shorthand:** Passing `agm bug 04`, `agm bug bug-04`, `agm bug 04-bug`, or `agm bug #04` (`is_direct_bug_target_token`) dispatches directly to `bug show`.

---

## 6. Concrete Cross-Stack Adapter Contracts

### 6.1 TypeScript Adapter (`BugRecorderAdapter`)

```typescript
export interface BugRecorderAdapter {
  startSession(route: string, userEnv: Record<string, unknown>): Promise<{ bugId: string; sessionId: string }>;
  appendStep(bugId: string, step: Record<string, unknown>): Promise<{ stepId: string; stepNumber: number }>;
  stopSession(bugId: string, durationMs: number): Promise<{ hydratedCount: number }>;
  triageBug(bugId: string, input: { status: string; priority?: string; severity?: string; reason?: string }): Promise<void>;
  listBugs(filter?: { status?: string; severity?: string }): Promise<unknown[]>;
  exportZip(bugId: string, outputDir?: string): Promise<{ zipPath: string }>;
  exportHtml(bugId: string, outputPath?: string): Promise<{ htmlPath: string }>;
  rerunBug(bugId: string, speed?: 0.5 | 1 | 2 | 4): Promise<{ isPassed: boolean; failedStep?: number }>;
}
```

### 6.2 Go Adapter (`BugRepository` & `BugHandler`)

```go
type BugRepository interface {
    CreateRecord(ctx context.Context, rec BugRecord) error
    AppendStep(ctx context.Context, step StepEvent) error
    TransitionStatus(ctx context.Context, bugID, nextStatus, reason, actor string) error
    HydrateBackendContext(ctx context.Context, bugID string, logs []BackendLogEntry) (int, error)
    ExportSliceDB(ctx context.Context, bugID, destPath string) error
    ExportHTMLReport(ctx context.Context, bugID, destPath string) error
}
// All leaf functions MUST return *apperror.AppError (codes 18250-18260) and never call os.Exit.
```

### 6.3 Python Adapter (FastAPI + `sqlite3` WAL)

```python
from contextlib import contextmanager
import sqlite3

@contextmanager
def open_bugs_db(db_path: str = ".logs/recorded-bugs/bugs.db"):
    conn = sqlite3.connect(db_path, timeout=5.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA busy_timeout = 5000;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
```

### 6.4 PHP / HTML Adapter (PDO SQLite + Vanilla JS Embed)

```php
<?php
declare(strict_types=1);

final class BugRecorderStore {
    private PDO $pdo;

    public function __construct(string $dbPath = '.logs/recorded-bugs/bugs.db') {
        $this->pdo = new PDO('sqlite:' . $dbPath, null, null, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
        $this->pdo->exec('PRAGMA journal_mode = WAL; PRAGMA foreign_keys = ON; PRAGMA busy_timeout = 5000;');
    }

    public function appendStep(array $step): int {
        $stmt = $this->pdo->prepare(
            'INSERT INTO bug_telemetry_events (id, bug_id, step_number, event_type, route, created_at)
             VALUES (:id, :bug_id, :step_number, :event_type, :route, :created_at)'
        );
        $stmt->execute($step);
        return (int) $step['step_number'];
    }
}
```

HTML pages embed the vanilla JS HUD + `DomEventInterceptor` + Presentation Mode helper ([`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md)) with `data-recorder-hud="true"` and `data-audit-ignore="true"` on the HUD root, posting JSON steps to `/api/v1/bugs/{bugId}/steps` or copying smart prompts directly.

---

## 7. CLI & Adapter Verification Checklist

- [ ] `BACKEND_COMMAND_MAP` maps all 10 logical commands across IPC and HTTP REST.
- [ ] Stop-time telemetry hydration matches `±2000ms` window logs and executes PII redaction before persistence.
- [ ] `export --zip` generates `manifest.json`, `AI_BUG_REPORT.md`, `steps.db`, `telemetry.json`, `reproduce.sh`, `reproduce.ps1`, and `screenshots/`.
- [ ] `export --html` generates standalone single-file `report.html` without external network assets.
- [ ] CLI suite includes `record`, `triage`, `rerun`, `export --zip`, and `export --html` with `--json` output and `18250`–`18260` error mapping.
- [ ] Go, Python, and PHP/HTML adapters preserve `WAL`, `foreign_keys = ON`, `busy_timeout = 5000`, and `No Silent Errors`.

---

## 8. Cross-References

| Document | Purpose |
| :--- | :--- |
| [001-bug-record-schema-spec.md](./001-bug-record-schema-spec.md) | SQLite Split-DB & `steps.db` DDL, FSM, redaction, `18250`–`18260` |
| [002-recording-pipeline-spec.md](./002-recording-pipeline-spec.md) | Runtime pipeline, `<foreignObject>` sanitizer, ZIP & CLI table |
| [003-blind-readiness-audit-spec.md](./003-blind-readiness-audit-spec.md) | Readiness audit, gap register, 100-point rubric |
| [004-ui-hud-and-explorer-spec.md](./004-ui-hud-and-explorer-spec.md) | HUD, DOM interceptor, `interceptedSafeInvoke`, replay speeds |
| [006-presentation-lightweight-mode-spec.md](./006-presentation-lightweight-mode-spec.md) | Standalone `report.html` & Presentation Smart Fix prompt engine |
| [007-blind-ai-400-step-bug-recording-roadmap.md](./007-blind-ai-400-step-bug-recording-roadmap.md) | 400-step Blind-AI execution roadmap |
| [008-bug-recording-checklists-and-gates.md](./008-bug-recording-checklists-and-gates.md) | Master checklists, `AC-BUG-001..012`, verification gates |
| [error-codes.json](./error-codes.json) | Registered `BUG` codes (`18250`–`18260`) |
| [Notifications Subsystem](../05-notifications/readme.md) | Toast deck & `ErrorModal` integration |
