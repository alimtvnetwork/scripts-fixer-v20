# Bug Recording Schema & State Machine Specification

**Version:** 3.3.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Range:** `BUG` `18250`–`18260` (within `18250`–`18299`)

---

## 1. Executive Summary & Purpose

This specification establishes the canonical, cross-platform database schema, state machine, error code contract, PII redaction rules, and data transfer objects for the unified Bug Recorder subsystem across Antigravity Manager, Antigravity Tools, Cat MY, and GitMap. It guarantees that any autonomous AI agent or engineer can implement the persistence and state management layer with zero ambiguity, zero schema drift, and 100% type safety.

---

## 2. Universal 7-State Lifecycle Machine

### 2.1 State Transition Graph

The bug lifecycle strictly enforces a 7-state deterministic finite state machine (FSM). Unauthorized state jumps are rejected with error code `18255` (`BUG-INVALID-STATUS-TRANSITION`).

```mermaid
stateDiagram-v2
    [*] --> recorded: Capture Complete
    recorded --> triaged: agm bug triage / UI Triage
    triaged --> in_progress: Assigned to Agent / Dev
    in_progress --> fixed: PR / Patch Applied
    fixed --> verified: Regression Suite Passed
    verified --> closed: Archived / Shipped
    verified --> reopened: Regression Detected
    closed --> reopened: Issue Re-emerges
    reopened --> in_progress: Re-assigned
```

### 2.2 Canonical States and Invariants

> **Canonical Enum Normalization**: The canonical in-progress state value is `in_progress` (snake_case, matching `bug_records.status` and `CHECK` constraints across both `bugs.db` and `steps.db`). Any legacy payload or CLI flag passing `in-progress` MUST be normalized to `in_progress` at adapter ingestion before FSM validation.

1. `recorded`: Initial raw state captured by HUD, CLI, or test harness. All telemetry and snapshots are immutable.
2. `triaged`: Priority, severity, component ownership, and reproducibility score assigned.
3. `in_progress`: Active resolution underway by an AI subagent or human engineer. Workspace branch created.
4. `fixed`: Solution implemented and atomic commit verified.
5. `verified`: Automated rerun engine or QA pass confirms zero reproduction.
6. `closed`: Terminal archived state. Stored in local or remote cold storage.
7. `reopened`: State entered when verification fails or a regression occurs post-close.

### 2.3 Strict Transition Matrix

| Current State | Permitted Next States | Guard Condition |
| :--- | :--- | :--- |
| `recorded` | `triaged`, `closed` | `hasValidTelemetry` AND `hasStepSequence` |
| `triaged` | `in_progress`, `closed` | `hasAssignedOwner` OR `isAiAssigned` |
| `in_progress` | `fixed`, `triaged` | `hasCommitHash` OR `hasResolutionSummary` |
| `fixed` | `verified`, `reopened` | `hasPassingRerun` OR `hasVerifiedPatch` |
| `verified` | `closed`, `reopened` | `hasVerificationLogs` |
| `closed` | `reopened` | `hasRegressionReason` |
| `reopened` | `in_progress`, `triaged` | `hasUpdatedReproSteps` |

---

## 3. Relational Database Schema (SQLite 3.x)

Both the primary repository database (`.logs/recorded-bugs/bugs.db`) and the standalone export slice (`steps.db`) enforce **identical** `CHECK` constraints on `status`, `severity`, `priority`, `previous_status`, `new_status`, `event_type` (including `'hover'` and `'note'`), and `screenshot_kind`, along with identical SQLite durability pragmas:

```sql
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;
PRAGMA busy_timeout = 5000;
```

### 3.1 `bug_records` Table (Master Entity in `bugs.db`)

```sql
CREATE TABLE IF NOT EXISTS bug_records (
    id TEXT PRIMARY KEY NOT NULL,                       -- UUID v4 formatted string
    session_id TEXT NOT NULL,                           -- Recording session identifier
    session_ref TEXT,                                   -- Optional external session reference or slug
    title TEXT NOT NULL,                                -- Human-readable issue summary
    description TEXT,                                   -- Detailed reproduction notes
    status TEXT NOT NULL DEFAULT 'recorded'
        CHECK (status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened')),
    severity TEXT NOT NULL DEFAULT 'medium'
        CHECK (severity IN ('low','medium','high','critical')),
    priority TEXT NOT NULL DEFAULT 'p2'
        CHECK (priority IN ('p0','p1','p2','p3')),
    component TEXT NOT NULL DEFAULT 'general',          -- UI, CLI, Backend, Database
    route TEXT NOT NULL,                                -- Active UI route or CLI command path
    step_count INTEGER NOT NULL DEFAULT 0,              -- Monotonic count of reproduction steps
    reproducibility_rate REAL NOT NULL DEFAULT 1.0,     -- Floating point score 0.0 - 1.0
    operating_system TEXT NOT NULL,                     -- windows, linux, darwin
    app_version TEXT NOT NULL,                          -- SemVer string (e.g., 6.613.0)
    user_environment TEXT NOT NULL,                     -- JSON string with screen, memory, locale
    is_reproducible INTEGER NOT NULL DEFAULT 1,         -- Boolean integer (1 = true, 0 = false)
    has_network_trace INTEGER NOT NULL DEFAULT 0,       -- Boolean integer
    has_visual_snapshot INTEGER NOT NULL DEFAULT 0,     -- Boolean integer
    has_backend_trace INTEGER NOT NULL DEFAULT 0,       -- Boolean integer
    is_offline INTEGER NOT NULL DEFAULT 0,              -- Boolean integer (1 = recorded offline)
    is_archived INTEGER NOT NULL DEFAULT 0,             -- Boolean integer (1 = archived)
    is_synced INTEGER NOT NULL DEFAULT 0,               -- Boolean integer (cloud synchronization)
    sync_id TEXT,                                       -- Remote sync identifier (Supabase ID)
    created_at TEXT NOT NULL,                           -- ISO-8601 UTC timestamp
    updated_at TEXT NOT NULL                            -- ISO-8601 UTC timestamp
);

CREATE INDEX IF NOT EXISTS idx_bug_records_status ON bug_records(status);
CREATE INDEX IF NOT EXISTS idx_bug_records_session ON bug_records(session_id);
CREATE INDEX IF NOT EXISTS idx_bug_records_created ON bug_records(created_at);
```

### 3.2 `bug_status_history` Table (Audit Trail in `bugs.db`)

```sql
CREATE TABLE IF NOT EXISTS bug_status_history (
    id TEXT PRIMARY KEY NOT NULL,                       -- UUID v4
    bug_id TEXT NOT NULL,                               -- Foreign key referencing bug_records(id)
    previous_status TEXT NOT NULL
        CHECK (previous_status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened')),
    new_status TEXT NOT NULL
        CHECK (new_status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened')),
    transition_reason TEXT,                             -- Rationale for change
    changed_by TEXT NOT NULL,                           -- User name or agent identifier
    changed_at TEXT NOT NULL,                           -- ISO-8601 UTC timestamp
    FOREIGN KEY(bug_id) REFERENCES bug_records(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_bug_status_history_bug ON bug_status_history(bug_id);
```

### 3.3 `bug_telemetry_events` Table (Granular Event Log in `bugs.db`)

```sql
CREATE TABLE IF NOT EXISTS bug_telemetry_events (
    id TEXT PRIMARY KEY NOT NULL,                       -- UUID v4
    bug_id TEXT NOT NULL,                               -- Foreign key referencing bug_records(id)
    step_number INTEGER NOT NULL,                       -- Monotonic 1-based sequence number
    event_type TEXT NOT NULL
        CHECK (event_type IN ('click','input','navigation','error','api','roi','hover','note')),
    target_selector TEXT,                               -- CSS Selector or XPath
    target_xpath TEXT,                                  -- Deterministic DOM XPath
    target_tag TEXT,                                    -- HTML tag or CLI argument name
    target_text TEXT,                                   -- Inner text (sanitized)
    route TEXT NOT NULL,                                -- Route or working directory
    coordinates_json TEXT,                              -- Serialized screen/viewport/client coordinates
    delta_data TEXT,                                    -- JSON serialized delta coordinates or values
    before_image_path TEXT,                             -- Relative path to pre-event snapshot
    after_image_path TEXT,                              -- Relative path to post-event snapshot
    screenshot_kind TEXT NOT NULL DEFAULT 'viewport'
        CHECK (screenshot_kind IN ('fullpage','diagram','viewport','crop')),
    backend_context_json TEXT,                          -- Extended backend context (PID, instance, prompt)
    backend_trace TEXT,                                 -- JSON serialized IPC/API trace
    dom_context TEXT,                                   -- Surrounding DOM HTML snippet (<= 1024 chars)
    error_message TEXT,                                 -- Captured console or backend error
    error_code INTEGER,                                 -- System or HTTP error code
    duration_ms INTEGER NOT NULL DEFAULT 0,             -- Event execution duration
    has_visual_diff INTEGER NOT NULL DEFAULT 0,         -- Boolean integer
    created_at TEXT NOT NULL,                           -- ISO-8601 UTC timestamp
    FOREIGN KEY(bug_id) REFERENCES bug_records(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_bug_events_bug_step ON bug_telemetry_events(bug_id, step_number);
```

### 3.4 Standalone Export Slice DDL (`steps.db`)

Every exported ZIP bundle (`bug_<id>_reproduce.zip`) MUST include a self-contained `steps.db` SQLite 3.x file containing only the target bug's records plus bundle provenance metadata. Blind AI agents and replay runners MUST be able to query `steps.db` offline without connecting to `.logs/recorded-bugs/bugs.db`. All `CHECK` constraints mirror §3.1–§3.3 identically.

```sql
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;
PRAGMA busy_timeout = 5000;

CREATE TABLE IF NOT EXISTS bundle_metadata (
    schema_version TEXT NOT NULL DEFAULT '1.0.0',
    bug_id TEXT NOT NULL,
    exported_at TEXT NOT NULL,                           -- ISO-8601 UTC timestamp
    exporter_tool TEXT NOT NULL,                         -- e.g., agm, gitmap, cat-my
    exporter_version TEXT NOT NULL,
    is_redacted INTEGER NOT NULL DEFAULT 1,              -- 1 = PII/secret redaction applied
    checksum_sha256 TEXT                                 -- SHA-256 of telemetry.json
);

CREATE TABLE IF NOT EXISTS bug_records (
    id TEXT PRIMARY KEY NOT NULL,
    session_id TEXT NOT NULL,
    session_ref TEXT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'recorded'
        CHECK (status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened')),
    severity TEXT NOT NULL DEFAULT 'medium'
        CHECK (severity IN ('low','medium','high','critical')),
    priority TEXT NOT NULL DEFAULT 'p2'
        CHECK (priority IN ('p0','p1','p2','p3')),
    component TEXT NOT NULL DEFAULT 'general',
    route TEXT NOT NULL,
    step_count INTEGER NOT NULL DEFAULT 0,
    reproducibility_rate REAL NOT NULL DEFAULT 1.0,
    operating_system TEXT NOT NULL,
    app_version TEXT NOT NULL,
    user_environment TEXT NOT NULL,
    is_reproducible INTEGER NOT NULL DEFAULT 1,
    has_network_trace INTEGER NOT NULL DEFAULT 0,
    has_visual_snapshot INTEGER NOT NULL DEFAULT 0,
    has_backend_trace INTEGER NOT NULL DEFAULT 0,
    is_offline INTEGER NOT NULL DEFAULT 0,
    is_archived INTEGER NOT NULL DEFAULT 0,
    is_synced INTEGER NOT NULL DEFAULT 0,
    sync_id TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS bug_status_history (
    id TEXT PRIMARY KEY NOT NULL,
    bug_id TEXT NOT NULL,
    previous_status TEXT NOT NULL
        CHECK (previous_status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened')),
    new_status TEXT NOT NULL
        CHECK (new_status IN ('recorded','triaged','in_progress','fixed','verified','closed','reopened')),
    transition_reason TEXT,
    changed_by TEXT NOT NULL,
    changed_at TEXT NOT NULL,
    FOREIGN KEY(bug_id) REFERENCES bug_records(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS bug_telemetry_events (
    id TEXT PRIMARY KEY NOT NULL,
    bug_id TEXT NOT NULL,
    step_number INTEGER NOT NULL,
    event_type TEXT NOT NULL
        CHECK (event_type IN ('click','input','navigation','error','api','roi','hover','note')),
    target_selector TEXT,
    target_xpath TEXT,
    target_tag TEXT,
    target_text TEXT,
    route TEXT NOT NULL,
    coordinates_json TEXT,
    delta_data TEXT,
    before_image_path TEXT,
    after_image_path TEXT,
    screenshot_kind TEXT NOT NULL DEFAULT 'viewport'
        CHECK (screenshot_kind IN ('fullpage','diagram','viewport','crop')),
    backend_context_json TEXT,
    backend_trace TEXT,
    dom_context TEXT,
    error_message TEXT,
    error_code INTEGER,
    duration_ms INTEGER NOT NULL DEFAULT 0,
    has_visual_diff INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL,
    FOREIGN KEY(bug_id) REFERENCES bug_records(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_slice_events_step ON bug_telemetry_events(step_number);
```

---

## 4. Universal JSON Envelopes (Cross-Language DTOs)

### 4.1 Master Bug Record Envelope (`bug_record.json`)

```json
{
  "id": "7f8b3c2a-9e1d-4a8f-b632-1a4e5d8c9012",
  "sessionId": "ses_20261117_004512_891",
  "title": "Failed to persist split-db configuration during project onboarding",
  "description": "Clicking 'Apply Split-DB' causes silent unhandled rejection on step 4.",
  "status": "recorded",
  "severity": "high",
  "priority": "p1",
  "component": "DatabaseManager",
  "route": "/settings/database",
  "stepCount": 6,
  "reproducibilityRate": 1.0,
  "operatingSystem": "windows",
  "appVersion": "6.613.0",
  "userEnvironment": {
    "screenWidth": 1920,
    "screenHeight": 1080,
    "pixelRatio": 1.0,
    "memoryGb": 32,
    "locale": "en-US",
    "theme": "dark"
  },
  "isReproducible": true,
  "hasNetworkTrace": true,
  "hasVisualSnapshot": true,
  "hasBackendTrace": true,
  "isSynced": false,
  "syncId": null,
  "createdAt": "2026-11-17T00:45:12.891Z",
  "updatedAt": "2026-11-17T00:45:12.891Z"
}
```

### 4.2 Granular Step Telemetry Envelope (`step_event.json`)

Valid `eventType` values across SQLite and JSON are strictly `click | input | navigation | error | api | roi | hover | note`.

```json
{
  "id": "e4a1c890-5b23-4f91-8cd1-90a12e34f567",
  "bugId": "7f8b3c2a-9e1d-4a8f-b632-1a4e5d8c9012",
  "stepNumber": 4,
  "eventType": "click",
  "targetSelector": "#btn-apply-split-db",
  "targetXpath": "//*[@id=\"btn-apply-split-db\"]",
  "targetTag": "BUTTON",
  "targetText": "Apply Split-DB",
  "route": "/settings/database",
  "deltaData": {
    "clickX": 450,
    "clickY": 620,
    "button": "left"
  },
  "beforeImagePath": "screenshots/step_004_before.webp",
  "afterImagePath": "screenshots/step_004_after.webp",
  "screenshotKind": "viewport",
  "backendTrace": {
    "command": "apply_split_db_config",
    "handler": "db_split::apply_config",
    "sourceFile": "crates/core/src/db_split.rs",
    "sourceLine": 142,
    "executionTimeMs": 48
  },
  "domContext": "<button id=\"btn-apply-split-db\" class=\"btn btn-primary\">Apply Split-DB</button>",
  "errorMessage": "sqlite3_open_v2 failed: read-only database",
  "errorCode": 18251,
  "durationMs": 48,
  "hasVisualDiff": true,
  "createdAt": "2026-11-17T00:45:14.210Z"
}
```

### 4.3 Export Bundle Manifest Schema (`manifest.json`)

Every ZIP export (`bug_<id>_reproduce.zip`) MUST include a root `manifest.json` conforming to JSON Schema Draft 2020-12:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://gitmap.dev/schemas/bug-recording/manifest.json",
  "title": "BugBundleManifest",
  "type": "object",
  "required": [
    "schemaVersion",
    "bugId",
    "sessionId",
    "title",
    "status",
    "severity",
    "priority",
    "stepCount",
    "exportedAt",
    "isRedacted",
    "artifacts",
    "environment"
  ],
  "properties": {
    "schemaVersion": { "type": "string", "const": "1.0.0" },
    "bugId": { "type": "string", "format": "uuid" },
    "sessionId": { "type": "string", "minLength": 1 },
    "title": { "type": "string", "minLength": 1 },
    "status": {
      "type": "string",
      "enum": ["recorded", "triaged", "in_progress", "fixed", "verified", "closed", "reopened"]
    },
    "severity": { "type": "string", "enum": ["low", "medium", "high", "critical"] },
    "priority": { "type": "string", "enum": ["p0", "p1", "p2", "p3"] },
    "stepCount": { "type": "integer", "minimum": 0 },
    "exportedAt": { "type": "string", "format": "date-time" },
    "isRedacted": { "type": "boolean" },
    "artifacts": {
      "type": "object",
      "required": ["stepsDb", "telemetryJson", "aiReport", "reproduceSh", "reproducePs1", "screenshotsDir"],
      "properties": {
        "stepsDb": { "type": "string", "const": "steps.db" },
        "telemetryJson": { "type": "string", "const": "telemetry.json" },
        "aiReport": { "type": "string", "const": "AI_BUG_REPORT.md" },
        "reportHtml": { "type": "string", "const": "report.html" },
        "reproduceSh": { "type": "string", "const": "reproduce.sh" },
        "reproducePs1": { "type": "string", "const": "reproduce.ps1" },
        "reproduceBat": { "type": "string", "const": "reproduce.bat" },
        "screenshotsDir": { "type": "string", "const": "screenshots/" }
      }
    },
    "environment": { "$ref": "#/$defs/UserEnvironment" }
  },
  "$defs": {
    "UserEnvironment": {
      "type": "object",
      "required": ["screenWidth", "screenHeight", "pixelRatio", "locale"],
      "properties": {
        "screenWidth": { "type": "integer", "minimum": 1 },
        "screenHeight": { "type": "integer", "minimum": 1 },
        "viewportWidth": { "type": "integer", "minimum": 1 },
        "viewportHeight": { "type": "integer", "minimum": 1 },
        "pixelRatio": { "type": "number", "minimum": 0.5 },
        "memoryGb": { "type": "number", "minimum": 0 },
        "locale": { "type": "string" },
        "timezone": { "type": "string" },
        "userAgent": { "type": "string" },
        "theme": { "type": "string", "enum": ["light", "dark", "system"] }
      }
    }
  }
}
```

### 4.4 Sub-Payload JSON Schemas (`coordinates_json`, `user_environment`, `backend_context_json`)

#### `coordinates_json`

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "StepCoordinates",
  "type": "object",
  "required": ["clientX", "clientY", "viewportWidth", "viewportHeight"],
  "properties": {
    "clientX": { "type": "number" },
    "clientY": { "type": "number" },
    "pageX": { "type": "number" },
    "pageY": { "type": "number" },
    "screenX": { "type": "number" },
    "screenY": { "type": "number" },
    "viewportWidth": { "type": "integer", "minimum": 1 },
    "viewportHeight": { "type": "integer", "minimum": 1 },
    "elementRect": {
      "type": "object",
      "required": ["x", "y", "width", "height"],
      "properties": {
        "x": { "type": "number" },
        "y": { "type": "number" },
        "width": { "type": "number", "minimum": 0 },
        "height": { "type": "number", "minimum": 0 }
      }
    },
    "scrollX": { "type": "number", "default": 0 },
    "scrollY": { "type": "number", "default": 0 }
  }
}
```

#### `user_environment`

Matches `#/$defs/UserEnvironment` in §4.3 (`screenWidth`, `screenHeight`, `viewportWidth`, `viewportHeight`, `pixelRatio`, `memoryGb`, `locale`, `timezone`, `userAgent`, `theme`).

#### `backend_context_json`

Hydrated at recording stop-time or per-step IPC/HTTP dispatch:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "BackendContext",
  "type": "object",
  "required": ["processId", "transport"],
  "properties": {
    "processId": { "type": "integer" },
    "instanceId": { "type": "string" },
    "projectPath": { "type": "string" },
    "transport": { "type": "string", "enum": ["ipc", "http", "cli"] },
    "commandName": { "type": "string" },
    "httpMethod": { "type": "string" },
    "httpStatus": { "type": "integer" },
    "durationMs": { "type": "integer", "minimum": 0 },
    "recentLogs": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["timestamp", "level", "message"],
        "properties": {
          "timestamp": { "type": "string", "format": "date-time" },
          "level": { "type": "string", "enum": ["debug", "info", "warn", "error"] },
          "source": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    },
    "activePromptSummary": { "type": "string" }
  }
}
```

### 4.5 Bundle Sub-File Schemas (`telemetry.json`, `errors.json`, `urls_and_network.json`, `system_ops.json`, `source_context.json`)

Every JSON file emitted inside `bug_<id>_reproduce.zip` (`005` §4) MUST match these exact top-level shapes with all secrets redacted and all base64 image keys stripped:

1. **`telemetry.json` (Master Cross-Stack Bundle Record):**
   ```json
   {
     "schemaVersion": "1.0.0",
     "bugRecord": { "...": "BugRecordDto matching Section 4.1" },
     "steps": [ { "...": "StepEventDto[] matching Section 4.2, ordered by stepNumber ASC" } ],
     "statusHistory": [
       { "id": "uuid", "previousStatus": "recorded", "newStatus": "triaged", "changedBy": "cli", "changedAt": "2026-11-29T00:01:00Z" }
     ],
     "consoleLogs": [ { "timestamp": 1764374400000, "level": "error", "message": "REDACTED...", "stack": "..." } ],
     "visitedUrls": [ { "id": "u1", "timestamp": 1764374400500, "kind": "route", "url": "/settings/database", "method": "NAV" } ],
     "systemOps": [ { "id": "op1", "timestamp": 1764374400800, "kind": "ipc", "commandName": "bug_record_start", "status": "Success", "durationMs": 12 } ]
   }
   ```
2. **`errors.json`:** `{ "totalCount": 1, "frontendErrors": [], "backendErrors": [ { "origin": "backend", "code": "BUG-18251", "message": "..." } ], "items": [] }`.
3. **`urls_and_network.json`:** Ordered array of `{ id, timestamp, kind, url, method?, status?, sourceFile?, trigger? }`.
4. **`system_ops.json`:** `{ "systemOps": [ ... ], "auditLogs": [ ... ] }` correlated across the recording window.
5. **`source_context.json`:** Deduplicated index sorted by frequency: `[{ "file": "src/pages/Settings.tsx", "line": 142, "component": "SettingsPage", "functionName": "handleSave", "origins": ["event:4", "error"] }]` (`line` is `null` — never `1` — when inferred).

---

## 5. Software Architectural Invariants

### 5.1 Error Return Sovereignty

All database queries and mutations must reside behind dedicated Repository interfaces. Function implementations must adhere strictly to:

- Maximum 15 lines of code per function (target: `<= 8` lines).
- Early return guard clauses with zero nested `if` statements.
- Return error immediately (`return err`, `result.WrapFailure[...]`, or `return apperror.Wrap(...)`); never invoke `os.Exit` inside leaf repository functions and never discard errors silently (`_ = err`).

### 5.2 Boolean Strictness

- All boolean variables, fields, parameters, and properties MUST be prefixed with `is` or `has` (e.g., `isReproducible`, `hasVisualSnapshot`, `hasNetworkTrace`, `isInferred`).
- Negative boolean names (such as `isNotValid`, `unverified`, `hasNoErrors`) are banned without exception.

### 5.3 Enum Suffix & Type Naming

All discriminated unions and state enums MUST carry the `Type` suffix in backend and frontend contracts (e.g., `BugStatusType`, `BugSeverityType`, `BugPriorityType`, `BugEventType`, `ScreenshotKindType`).

---

## 6. PII & Secret Redaction Contract

All captured telemetry (`target_text`, `dom_context`, `delta_data`, `error_message`, `backend_trace`, `backend_context_json`, and URLs) MUST pass through a deterministic redaction pipeline **before** SQLite persistence, offline caching, cloud sync, standalone HTML output, or ZIP export.

### 6.1 Mandatory Redaction Rules

1. **Password & Sensitive DOM Inputs**:
   - Any `<input type="password">`, `[autocomplete="current-password"]`, `[autocomplete="new-password"]`, or any element inside a subtree with `data-sensitive="true"` MUST replace its captured value with `"[REDACTED_INPUT]"` and MUST NOT emit raw keystrokes.
   - During `<foreignObject>` SVG screenshot cloning, text inside `input[type="password"]` and `[data-sensitive="true"]` MUST be masked with `"••••••••"` or blurred (`filter: blur(6px)`) prior to rasterization.
2. **Credential & Token Regex Scrubbing**:
   Every string field in telemetry events and backend logs MUST be scrubbed with the following ordered patterns:

| Category | Pattern | Replacement |
| :--- | :--- | :--- |
| Bearer / Auth Headers | `(?i)(authorization\s*[:=]\s*bearer\s+)[A-Za-z0-9\-._~+/]+=*` | `$1[REDACTED_BEARER]` |
| JWT Tokens | `\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b` | `[REDACTED_JWT]` |
| API Keys / PATs | `\b(sk-[A-Za-z0-9]{16,}\|ghp_[A-Za-z0-9]{20,}\|gho_[A-Za-z0-9]{20,}\|AIza[0-9A-Za-z\-_]{30,}\|xox[baprs]-[A-Za-z0-9-]{10,})\b` | `[REDACTED_KEY]` |
| URL Query Secrets | `([?&](?:token\|key\|secret\|password\|apikey\|access_token\|auth)=)[^&\s#]+` | `$1[REDACTED]` |
| Connection Strings | `(?i)((?:postgres\|mysql\|mongodb\|redis)://[^:\s]+:)[^@\s]+(@)` | `$1[REDACTED]$2` |

3. **PII Email Masking (Configurable, Default Enabled on Export)**:
   - Emails matching `\b([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})\b` are masked to `$1***$2` when `isRedacted = true`.
4. **Provenance Flag**:
   - Exported `manifest.json` and `steps.db.bundle_metadata` MUST set `isRedacted = true` (`1`) only after the redactor has executed over all events, HTML payloads, and screenshots.

---

## 7. Registered Bug Error Codes (`18250`–`18260`)

Every failure across the Bug Recorder subsystem MUST emit a typed error within the `BUG` registry range (`18250`–`18299`, actively assigned `18250`–`18260`), synchronized 1:1 with [`error-codes.json`](./error-codes.json):

| Code | Wire Symbol | Constant (`error-codes.json`) | Category | Retryable | HTTP | Exit | Trigger Condition |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `18250` | `BUG-CAPTURE-FAILED` | `BUG_CAPTURE_FAILED` | `Capture` | No | `500` | `10` | DOM interceptor or snapshot capture failed. |
| `18251` | `BUG-PERSIST-FAILED` | `BUG_PERSIST_FAILED` | `Persist` | Yes | `500` | `11` | SQLite Split-DB write/migration failure. |
| `18252` | `BUG-EXPORT-ZIP-FAILED` | `BUG_EXPORT_ZIP_FAILED` | `Export` | Yes | `500` | `12` | ZIP or standalone `report.html` bundling failed. |
| `18253` | `BUG-RERUN-FAILED` | `BUG_RERUN_FAILED` | `Export` | Yes | `422` | `13` | Headless or spotlight replay failed. |
| `18254` | `BUG-STORAGE-QUOTA-EXCEEDED` | `BUG_STORAGE_QUOTA_EXCEEDED` | `Persist` | No | `507` | `14` | 450MB Supabase or local storage quota exceeded. |
| `18255` | `BUG-INVALID-STATUS-TRANSITION` | `BUG_INVALID_STATUS_TRANSITION` | `Lifecycle` | No | `409` | `15` | Disallowed transition in 7-state FSM. |
| `18256` | `BUG-OFFLINE-CACHE-CORRUPT` | `BUG_OFFLINE_CACHE_CORRUPT` | `Persist` | No | `422` | `16` | Corrupt payload in `cat:recorder:offline_sessions`. |
| `18257` | `BUG-TELEMETRY-STREAM-ABORTED` | `BUG_TELEMETRY_STREAM_ABORTED` | `Capture` | Yes | `502` | `17` | Streaming step append channel closed mid-session. |
| `18258` | `BUG-PROMPT-SYNTHESIS-FAILED` | `BUG_PROMPT_SYNTHESIS_FAILED` | `Surface` | No | `500` | `18` | V6/V7/Presentation smart prompt builder failed. |
| `18259` | `BUG-LIGHTBOX-FOCUS-LOST` | `BUG_LIGHTBOX_FOCUS_LOST` | `Surface` | No | `500` | `19` | Lightbox dismissal failed to refocus `[data-step-row]`. |
| `18260` | `BUG-SVG-RASTERIZATION-FAILED` | `BUG_SVG_RASTERIZATION_FAILED` | `Capture` | Yes | `500` | `20` | `<foreignObject>` SVG render timed out or tainted canvas. |

---

## 8. Schema Verification Checklist

- [ ] Both `bugs.db` and `steps.db` enable `WAL`, `foreign_keys = ON`, and `busy_timeout = 5000`.
- [ ] `bug_records` `CHECK` constraints enforce `status`, `severity`, and `priority` identically across `bugs.db` and `steps.db`.
- [ ] `bug_status_history` `CHECK` constraints enforce the 7 canonical states (`in_progress` normalized) across `bugs.db` and `steps.db`.
- [ ] `bug_telemetry_events` `CHECK` constraints include `'hover'` and `'note'` alongside `'click'`, `'input'`, `'navigation'`, `'error'`, `'api'`, `'roi'`.
- [ ] `screenshot_kind` `CHECK` enforces `'fullpage'`, `'diagram'`, `'viewport'`, `'crop'` identically across `bugs.db` and `steps.db`.
- [ ] PII and credential redaction runs before persistence, offline cache write, HTML export, and ZIP packaging.
- [ ] All error codes `18250`–`18260` align with [`error-codes.json`](./error-codes.json) and pass collision validation.

---

## 9. Cross-References

| Document | Purpose |
| :--- | :--- |
| [002-recording-pipeline-spec.md](./002-recording-pipeline-spec.md) | 3-stage pipeline, `<foreignObject>` 10-step sanitizer, ZIP layout, CLI mapping |
| [003-blind-readiness-audit-spec.md](./003-blind-readiness-audit-spec.md) | 9-dimensional readiness audit, G1–G9 gap register, rubric |
| [004-ui-hud-and-explorer-spec.md](./004-ui-hud-and-explorer-spec.md) | HUD bounds, DOM interceptor, `interceptedSafeInvoke`, replay speeds |
| [005-cli-and-cross-stack-adapters-spec.md](./005-cli-and-cross-stack-adapters-spec.md) | Dual transport, hydration, ZIP/HTML/CLI parity, Go/Python/PHP adapters |
| [006-presentation-lightweight-mode-spec.md](./006-presentation-lightweight-mode-spec.md) | Lightweight HTML/Presentation smart fix mode (`file:line`, `methodName`, `xpath`) |
| [007-blind-ai-400-step-bug-recording-roadmap.md](./007-blind-ai-400-step-bug-recording-roadmap.md) | Granular 400-step Blind-AI roadmap (`Step 001`–`Step 400`) |
| [008-bug-recording-checklists-and-gates.md](./008-bug-recording-checklists-and-gates.md) | Master checklists, `AC-BUG-001..012`, and automated verification gates |
| [error-codes.json](./error-codes.json) | Machine-readable `BUG` (`18250`–`18260`) index |
| [Master Error Code Registry](../03-error-code-registry/02-registry.md) | Ecosystem prefix and range registry |
| [Notifications Subsystem](../05-notifications/readme.md) | Toast deck, notification tree, and `ErrorModal` escalation |
