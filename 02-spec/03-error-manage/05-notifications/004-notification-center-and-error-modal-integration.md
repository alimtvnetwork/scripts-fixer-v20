# Notification Center, Navbar Capsule & Error Modal Integration Specification

**Version:** 4.0.0
**Updated:** 2026-11-29
**Status:** Active
**Confidence:** Production-Ready
**Scope:** Navbar diagnostics segmented capsule, `NotificationsModal` (`z-[99999]`), `NotificationDetailModal` (`z-[100020]`), Toast `Details` `5000ms` escalation to `ErrorModal` (`z-[999999]`), `Auto IDE` dispatch (`15_000ms` cooldown + loop exclusions), unified `clearAllNotificationsAndErrors`, and `No Silent Errors`.

---

## 1. Z-Index Stacking Hierarchy & Navigation Flow

```text
z-[999999]  ErrorModal (Document Portal — 4 tabs: Stack, Overview, Backend, Context)
  z-[1000000] ErrorModal Tooltips
z-[250000]  ToastContainer (Document Portal — Floating Stacked Toast Deck + Capsule)
  z-[100120]  NotificationDetailModal Tooltips
z-[100020]  NotificationDetailModal (Renders above NotificationsModal)
  z-[100100]  NotificationsModal / Toast Tooltips
z-[99999]   NotificationsModal (3-Tab Hub: Feed, Errors, Rules)
```

---

## 2. Navbar Diagnostics Segmented Capsule

The application navbar consolidates diagnostic logs, Split-DB notifications, and error history into a single contiguous pill capsule:

```text
+-------------------------------------------------------------------------+
| [ Debug ] | [ NotificationCenterBadge (count) ] | [ ErrorQueueBadge ]   |
+-------------------------------------------------------------------------+
```

- **Container Styling:** `flex items-center overflow-hidden rounded-[4px] bg-[#101218]/95 border border-[#1e2430] divide-x divide-slate-700/80 shadow-xs` (or theme-bound `--ui-pill-bg` / `--ui-pill-divider`, avoiding nested pill padding or purple border wash).
- **Left (`Debug`):** `w-7 h-7 rounded-none`; toggles the debug console/overlay (`bg-amber-500/20 text-amber-500` when active).
- **Middle (`NotificationCenterBadge`):** `h-7 px-2 rounded-none`; mounts `fetchCategories()` on initialization, computes `unreadCount` and `totalActiveCount` via `computeNotificationTotals(entries, categories)`, highlights cyan (`bg-cyan-500/20 text-cyan-300`, counter `bg-cyan-500 text-slate-950`) when `unreadCount > 0`, caps numeric display at `99+`, and opens `NotificationsModal` on click.
- **Right (`ErrorQueueBadge`):** `h-7 px-2 rounded-r-full`; reflects active error health (`error` pulsing rose, `warn` amber, `healthy` emerald `ShieldCheck`).
  - **Single Click:** Opens `NotificationsModal` directly on `NotificationModalTabType.Errors`.
  - **Double Click:** Finds the primary captured error (`Error` -> `Warn` -> newest) and opens `ErrorModal` directly on `ErrorModalTabType.Stack` (falling back to `NotificationsModal.Errors` when healthy).

---

## 3. `NotificationsModal` (`z-[99999]`) & `NotificationDetailModal` (`z-[100020]`)

### 3.1 `NotificationsModal` 3-Tab Hub (`Feed`, `Errors`, `Rules`)

| Tab | Enum Variant | Components & Controls |
| :--- | :--- | :--- |
| **`Feed`** (Label: `Notifications`) | `NotificationModalTabType.Feed` | `NotificationsToolbar` (All + 8 category chips with `activeCount`, severity `<select>`, search input, inline format `<select>` [`Text`\|`Markdown`\|`Json`], Copy All, Export All, Copy CLI, `Read All`, `Clear Notifs & Errors`, `Clear All`/`Clear DB` with Confirm/Cancel) + `NotificationFeedRow` list (unread cyan dot, short category badge, repeat `×N`, local TZ + UTC tooltip, optional prompt Rerun button, `Details`, `Read`, `Clear`) |
| **`Errors`** | `NotificationModalTabType.Errors` | `NotificationErrorsToolbar` (search, `Markdown`\|`JSON` `<select>`, Copy All, Export All, Target IDE `<select>`, `Send to IDE`, `Auto IDE` switch, `Diagnostics`, `Clear Notifs & Errors`, `Clear All`) + `NotificationErrorsPanel` (severity left stripe `border-l-2`, `[code]` badge, message, endpoint, 24h timestamp, Copy Single, Send Single to IDE, `Details` -> `ErrorModal` `Stack` tab, Remove) |
| **`Rules`** | `NotificationModalTabType.Rules` | `NotificationRulesPanel` + `NotificationRuleRow` (rule name, `ruleKey`, `categoryDbFile`, `hits`, `lat`, last-triggered local+UTC tooltip, 6 channel toggle pills [`Enabled`, `Toast`, `Desktop`, `Telegram`, `Email`, `Sound`], numeric `Cooldown(s)`, numeric `TTL(ms)`, `Save`) |

### 3.2 `NotificationDetailModal` (`z-[100020]`)

- Opens over `NotificationsModal` (`z-[100020]`) or directly from a toast card when no recent error matches.
- **Capture-Phase `Escape` Isolation:** Registers `window.addEventListener('keydown', onKeyDown, true)` calling `e.stopPropagation(); onClose();` so pressing `Esc` closes only `NotificationDetailModal` while leaving `NotificationsModal` open beneath it.
- **Metadata & Actions:** Displays full message, optional description, 8-cell Split-DB telemetry grid (`db`, `rule`, `local`, `utc`, `inst`, `node`, `lat`, `ttl`), formatted `<pre>` payload preview (`Markdown` default, switchable to `Text`/`Json` via borderless `<select>`), copy button, optional prompt Rerun trigger (`extractPromptIdFromNotification`), and `Mark Read`.

---

## 4. Toast `Details` `5000ms` Escalation & `ErrorModal` (`z-[999999]`)

```mermaid
flowchart TD
    C["User clicks 'Details' on Toast"] --> A{"Custom props.action?"}
    A -->|Yes| A1["Run action.onClick() inside try/catch -> trackWarning on error -> dismiss"]
    A -->|No| B{"resolveRecentErrorForToast(type, createdAt) <= 5000ms?"}
    B -->|Match found| E["openErrorModal(recentError, 'overview') [z-999999] -> dismiss"]
    B -->|No match| D{"props.entry exists?"}
    D -->|Yes| D1["openDetailModal(props.entry) [z-100020]"]
    D -->|No| D2["onPick(id) or buildClientNotificationEntry -> openDetailModal"]
```

### 4.1 Recorder Stop Action Route (`recorder://event-explorer/<sessionId>`)

When Bug Recorder finishes a session (`stopRecording`), it emits a persistent notification carrying `actionLabel: 'Inspect Events'`, `actionRoute: 'recorder://event-explorer/' + session.id`, and `metadataJson: JSON.stringify({ sessionId: session.id, bugSeq: session.bugSeq ?? session.slug ?? null })`:

- **`Toast.tsx` Dual Actions:** Renders an explicit `Events` button (`aria-label="Inspect recording events"`) alongside the standard `Details` button (`aria-label="Inspect notification details"`). Clicking the toast icon, title, body, or `Events` opens `EventExplorerModal` directly on `sessionId`, while `Details` still opens `NotificationDetailModal` (`z-[100020]`) / `ErrorModal` (`z-[999999]`).
- **Feed & Detail Modal Parity:** Both `NotificationFeedRow.tsx` and `NotificationDetailModal.tsx` detect `resolveRecorderSessionIdFromNotification(entry)` and render `Inspect Recording` calling `openRecorderSessionFromNotification(entry)` -> `useRecorderStore.getState().openEventExplorer(sessionId)`.

### `ErrorModal` 4-Tab Diagnostic Inspector (`z-[999999]`)

When escalated (or opened from `Errors` tab / `ErrorQueueBadge`), `ErrorModal` mounts via `createPortal` into `document.body`:
1. **`Stack` (`Stack Trace`):** Source-map-resolved frame table (`Function`, `File`, `Line`) with semantic action hints (`[triggerAction]`), toggleable raw stack view, and `BackendStackCard` (hiding raw hex backtraces cleanly).
2. **`Overview`:** Severity-toned message/details card, structured 2-space JSON payload formatter, `SourceVariableContextCard`, `User Interaction Flow` (`uiClickPathArrow`), `Stack Trace Preview`, and `Suggested Troubleshooting Fixes (code)`.
3. **`Backend` (`Backend Logs`):** HTTP/IPC endpoint banner (`method`, `endpoint`, `responseStatus`), `BackendMessage`, and full backend stack lines.
4. **`Context`:** `LocationOperationSection` (`Source File`, `Source Line`, `Operation`, `Target Path`, `Route`, `Trigger Component`, `Trigger Action`, `Endpoint`), `RuntimeVariablesTable`, and raw JSON payload copy.
- **Modal Footer Capsules:** Left capsule (`Copy All Error Data`, `Copy for AI`, `Send to IDE`, `Copy JSON`) and right capsule (`Delete Error`, `Dismiss`), plus header queue pagination (`prev` / `next`).

---

## 5. `Auto IDE` Error Escalation (`15_000ms` Cooldown & Loop Exclusions)

The `Auto IDE` switch inside `NotificationErrorsToolbar` persists in `localStorage` under `'agm_auto_send_errors_to_ide'` and synchronizes across tabs via custom event `'agm:auto-send-errors-ide-changed'` and `storage` events.

### Loop-Prevention & Throttling Rules

1. **Boot Pre-Seeding:** `initAutoSendErrorsToIdeListener()` marks all pre-existing `useErrorStore.getState().recentErrors` IDs in `autoSentErrorIds` on mount so enabling the listener never replays historical errors.
2. **Eligibility Filter (`isAutoSendExcludedError`):**
   - Only `error.level === 'error'` dispatches automatically (`warn` and `info` are excluded).
   - **Excluded Sources (`AUTO_SEND_EXCLUDED_SOURCES`):** `['auditTrailSendHelper', 'errorPanelHelpers', 'errors.db']` — prevents infinite recursion if sending to the IDE or reading `errors.db` itself errors.
   - **Excluded Actions (`AUTO_SEND_EXCLUDED_ACTIONS`):** `['send_prompt_now', 'enqueue_prompt', 'list_running_projects']`.
3. **In-Flight Mutex & Memory Bound:** `isAutoSendInFlight` prevents overlapping dispatches; `autoSentErrorIds` clears cleanly upon reaching `AUTO_SEND_MAX_TRACKED_IDS = 500`.
4. **Signature Cooldown (`AUTO_SEND_COOLDOWN_MS = 15_000`):** Computes `${code}::${normalizedMsgSlice140}`. Any identical signature within `15_000ms` is blocked (`NOTIF-18309` when traced).
5. **Diagnostic Prompt Format:** Prepends `ERROR_IDE_DIAGNOSTIC_PREFIX = 'Fix it logically with RCA properly'` before the redacted compact or bulk Markdown report (`redactSensitiveText`), targeting `resolveDefaultIdeTargetId(instances, activeInstanceId)`.

---

## 6. Unified `clearAllNotificationsAndErrors` & `No Silent Errors`

### 6.1 Unified Atomic Clear (`clearAllNotificationsAndErrors`)

```ts
export async function clearAllNotificationsAndErrors(): Promise<boolean> {
  try {
    const res = await useNotificationStore.getState().clearEntries({ isClearAll: true });
    useErrorStore.getState().clearRecentErrors();

    return res !== null || useNotificationStore.getState().error === null;
  } catch (err: unknown) {
    useErrorStore.getState().captureError(err, {
      source: 'useNotificationStore.clearAllNotificationsAndErrors',
      triggerAction: 'clear_all_notifications_and_errors',
    });

    return false;
  }
}
```

### 6.2 `No Silent Errors` Compliance Matrix

| Layer | Pattern | Required Behavior |
| :--- | :--- | :--- |
| **TypeScript (`trackWarning`)** | Best-effort / non-blocking sync (`persistClientToastAsync`, `fetchNotifications`, `fetchCategories`, `fetchRules`, `Toast` action click, unmounted container warning) | `useErrorStore.getState().trackWarning(err, { source, triggerAction })` — records warning in error history without interrupting UX with a modal. |
| **TypeScript (`captureError`)** | User-initiated mutations (`updateRule`, `markRead`, `dismissEntry`, `clearEntries`, `clearAllNotificationsAndErrors`, `exportErrorHistory`) | `useErrorStore.getState().captureError(err, { source, triggerAction })` — opens/queues diagnostic visibility. |
| **Rust / Backend (`record_ignored` / `record_ignored_with_vars`)** | Best-effort event emits (`emit app://notification-recorded`, `emit app://desktop-notification`), non-blocking hub hooks (`record_notification_best_effort`), clipboard/config fallbacks | MUST call `record_ignored` / `record_ignored_with_vars` **accompanied by** a one-line `// Justification:` comment explaining why continuing is safe. |
| **Rust / Backend (`?` / `AppResult<T>`)** | All Split-DB and Rules DB reads/writes | Propagate typed `AppError` (`NOTIF-18301` / `NOTIF-18302` / `NOTIF-18303`) to IPC/HTTP/CLI boundary. |

---

## 7. Complete TypeScript DTOs, Component Contracts & `errors.db` Bridge DDL

### 7.1 Canonical TypeScript Contracts (`src/types/notifications.ts`)

```typescript
export enum NotificationCategoryType {
  Quota = 'quota',
  Instance = 'instance',
  Account = 'account',
  Backup = 'backup',
  Cli = 'cli',
  Telegram = 'telegram',
  Error = 'error',
  System = 'system',
}

export enum NotificationSeverityType {
  Info = 'info',
  Success = 'success',
  Warning = 'warning',
  Error = 'error',
  Critical = 'critical',
}

export enum NotificationCopyFormatType {
  Markdown = 'markdown',
  PlainText = 'plain_text',
  Json = 'json',
  Csv = 'csv',
}

export interface NotificationEntry {
  notificationEntryId: number;
  externalUuid: string;
  categoryType: NotificationCategoryType;
  severityType: NotificationSeverityType;
  sourceChannel: string;
  sourceModule: string;
  triggerAction: string;
  title: string;
  message: string;
  description?: string;
  ruleKey: string;
  instanceId?: string;
  instanceName?: string;
  machineNode: string;
  repeatCount: number;
  dispatchLatencyMs: number;
  toastDurationMs: number;
  isRead: boolean;
  isDismissed: boolean;
  createdAtMs: number;
  createdAt: string;
}

export interface NotificationRule {
  notificationRuleId: number;
  ruleKey: string;
  categoryType: NotificationCategoryType;
  severityType: NotificationSeverityType;
  isEnabled: boolean;
  isToastEnabled: boolean;
  isDesktopEnabled: boolean;
  isTelegramEnabled: boolean;
  isEmailEnabled: boolean;
  isSoundEnabled: boolean;
  cooldownSeconds: number;
  toastDurationMs: number;
  retentionLimit: number;
}
```

### 7.2 Structural TSX Contracts (`NotificationCenterBadge` & `NotificationDetailModal`)

```tsx
// NotificationCenterBadge.tsx: navbar middle capsule button
export function NotificationCenterBadge({ entries, categories, onOpenModal }: {
  entries: NotificationEntry[];
  categories: Array<{ unreadCount: number; totalCount: number }>;
  onOpenModal: () => void;
}): React.JSX.Element {
  const unreadCount = categories.reduce((sum, c) => sum + c.unreadCount, 0) || entries.filter((e) => !e.isRead).length;
  const totalCount = categories.reduce((sum, c) => sum + c.totalCount, 0) || entries.length;
  const hasUnread = unreadCount > 0;
  const badgeCount = hasUnread ? unreadCount : totalCount;
  return (
    <button type="button" aria-label="Notifications Center" onClick={(e) => { e.stopPropagation(); onOpenModal(); }}
      className="relative flex items-center gap-1.5 h-7 px-2 rounded-none text-xs cursor-pointer">
      <span>{badgeCount > 99 ? '99+' : badgeCount}</span>
    </button>
  );
}

// NotificationDetailModal.tsx: borderless <select> + isolated Esc close (`z-[100020]`)
export function DetailFormatSelector({ copyFormat, onChange }: {
  copyFormat: NotificationCopyFormatType;
  onChange: (fmt: NotificationCopyFormatType) => void;
}): React.JSX.Element {
  return (
    <select
      aria-label="Detail copy format"
      value={copyFormat}
      onChange={(e) => onChange(e.target.value as NotificationCopyFormatType)}
      className="px-1.5 py-1 text-[10px] bg-transparent border-0 text-zinc-300 focus:ring-0 focus:outline-none cursor-pointer"
    >
      {Object.values(NotificationCopyFormatType).map((fmt) => (
        <option key={fmt} value={fmt} className="bg-[#101218]">{fmt}</option>
      ))}
    </select>
  );
}
```

### 7.3 Unified Auto-IDE Dispatch Helper (`dispatchAutoSendErrorIfEligible`)

```typescript
const EXCLUDED_AUTO_IDE_SOURCES = new Set([
  'error_panel_send_to_ide', 'notification_send_to_ide', 'kanban_send_to_ide', 'auto_ide_dispatch', 'ideDispatchService',
]);

export async function dispatchAutoSendErrorIfEligible(params: {
  error: { id: string; source: string; triggerAction?: string; message: string; promptText: string };
  isAutoSendEnabled: boolean;
  lastSentAtMs: number;
  nowMs: number;
  dispatchFn: (prompt: string) => Promise<void>;
  onMarkSent: (ts: number) => void;
  onWarning: (err: unknown) => void;
}): Promise<boolean> {
  if (!params.isAutoSendEnabled) return false;
  if (EXCLUDED_AUTO_IDE_SOURCES.has(params.error.source)) return false;
  if (params.error.triggerAction && EXCLUDED_AUTO_IDE_SOURCES.has(params.error.triggerAction)) return false;
  if (params.nowMs - params.lastSentAtMs < 15_000) return false;
  try {
    params.onMarkSent(params.nowMs);
    await params.dispatchFn(params.error.promptText);
    return true;
  } catch (err) {
    params.onWarning(err);
    return false;
  }
}
```

### 7.4 Backend `errors.db` Bridge Schema (Synced with `NotificationErrorsPanel`)

```sql
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS errors (
  error_id            INTEGER PRIMARY KEY AUTOINCREMENT,
  fingerprint         TEXT NOT NULL,
  code                TEXT NOT NULL,
  severity            TEXT NOT NULL DEFAULT 'error',
  source              TEXT NOT NULL,
  source_file         TEXT,
  line_number         INTEGER,
  trigger_action      TEXT,
  operation           TEXT,
  message             TEXT NOT NULL,
  stack_trace         TEXT,
  metadata_json       TEXT,
  occurrence_count    INTEGER NOT NULL DEFAULT 1,
  is_resolved         INTEGER NOT NULL DEFAULT 0,
  first_seen_at_ms    INTEGER NOT NULL,
  last_seen_at_ms     INTEGER NOT NULL,
  created_at          TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_errors_fingerprint ON errors(fingerprint);
CREATE INDEX IF NOT EXISTS idx_errors_last_seen ON errors(last_seen_at_ms DESC);
```

---

## 8. Checklist

- [ ] Mount `[Debug] | [NotificationCenterBadge] | [ErrorQueueBadge]` inside a single contiguous navbar capsule.
- [ ] Enforce z-index hierarchy (`NotificationsModal` `z-[99999]`, `NotificationDetailModal` `z-[100020]`, `ToastContainer` `z-[250000]`, `ErrorModal` `z-[999999]`).
- [ ] Wire Toast `Details` clicks to check `RECENT_ERROR_WINDOW_MS = 5000` and escalate matching errors to `ErrorModal` (`overview` tab) or fallback to `NotificationDetailModal`.
- [ ] Implement `Auto IDE` toggle (`agm_auto_send_errors_to_ide`) with `15_000ms` signature cooldown, `isAutoSendInFlight` guard, and excluded sources/actions.
- [ ] Implement `clearAllNotificationsAndErrors()` to purge all 8 `category-*.db` stores and `useErrorStore` recent errors atomically.
- [ ] Route all non-fatal async errors via `trackWarning` (TS) and `record_ignored` + `// Justification:` (Rust).

---

## Acceptance Criteria

- **Given** a toast error emitted within `5000ms` of `useErrorStore.captureError`, **When** the user clicks `Details` on the toast card, **Then** `ErrorModal` opens at `z-[999999]` on the `overview` tab and the toast dismisses cleanly.
- **Given** `Auto IDE` is enabled and two identical errors fire `4000ms` apart, **When** `dispatchAutoSendErrorIfEligible` evaluates both, **Then** the first dispatches with `Fix it logically with RCA properly` and the second is blocked by `AUTO_SEND_COOLDOWN_MS` (`15_000ms`).
- **Given** `clearAllNotificationsAndErrorsWithToast()` is clicked from either `NotificationsToolbar` or `NotificationErrorsToolbar`, **When** resolved, **Then** all 8 `category-*.db` entries and `useErrorStore.recentErrors` are cleared and a confirmation toast displays without re-persisting itself (`isSkipPersist: true`).
