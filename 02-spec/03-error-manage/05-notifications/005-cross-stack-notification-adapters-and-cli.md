# Cross-Stack Notification Adapters, Channel Contracts & CLI Parity

**Version:** 4.0.0
**Updated:** 2026-11-29
**Status:** Active
**Confidence:** Production-Ready
**Scope:** IPC + HTTP REST dual transport, TypeScript/React, Go, Python, and PHP/HTML concrete adapters, Desktop/Telegram/Email/Sound multi-channel payload contracts, and full `agm notifications` CLI parity.

---

## 1. Dual Transport Contract (IPC & HTTP REST)

| Operation | IPC Command | HTTP Method & Route | Payload / Query |
| :--- | :--- | :--- | :--- |
| **List Entries** | `list_notifications` | `GET /api/notifications` | `?category=&severity=&query=&unreadOnly=&includeDismissed=&limit=` |
| **Category Stats** | `list_notification_categories` | `GET /api/notifications/categories` | Returns 8 `NotificationCategoryStats` objects |
| **Record & Evaluate** | `record_notification` | `POST /api/notifications` | `NewNotificationInput` -> `NotificationEntry` |
| **Mark Read** | `mark_notifications_read` | `POST /api/notifications/read` | `{ category?, entryId?, entryIds?, isMarkAll }` |
| **Dismiss Entry** | `dismiss_notification` | `POST /api/notifications/dismiss` | `{ category, entryId }` |
| **Clear Scope** | `clear_notifications` | `POST /api/notifications/clear` | `{ category?, entryId?, isClearAll }` |
| **List Rules** | `list_notification_rules` | `GET /api/notifications/rules` | `?category=` |
| **Update Rule** | `update_notification_rule` | `POST /api/notifications/rules/update` | `UpdateNotificationRuleInput` |
| **Realtime Stream** | Event `app://notification-recorded` | SSE / WebSocket event bridge | `{ entry, isToastRequested, summary }` |

---

## 2. Concrete Cross-Stack Adapters

### 2.1 TypeScript / React Adapter (`NotificationTransportAdapter`)

```ts
// src/services/notificationService/adapter.ts
import { useErrorStore } from '../../stores/error-store';
import type {
  ClearNotificationsInput,
  MarkNotificationsReadInput,
  NewNotificationInput,
  NotificationCategoryStats,
  NotificationEntry,
  NotificationListQuery,
  NotificationRule,
  UpdateNotificationRuleInput,
} from '../../types/notifications';

export interface NotificationTransportAdapter {
  listEntries(query?: NotificationListQuery): Promise<NotificationEntry[]>;
  listCategories(): Promise<NotificationCategoryStats[]>;
  record(input: NewNotificationInput): Promise<NotificationEntry>;
  markRead(input: MarkNotificationsReadInput): Promise<number>;
  clear(input: ClearNotificationsInput): Promise<{ deletedCount: number; clearedCategories: string[] }>;
  listRules(): Promise<NotificationRule[]>;
  updateRule(input: UpdateNotificationRuleInput): Promise<NotificationRule>;
}

export class HttpNotificationAdapter implements NotificationTransportAdapter {
  constructor(private readonly baseUrl = '/api/notifications') {}

  private async requestJson<T>(path: string, init?: RequestInit, triggerAction = 'http_request'): Promise<T> {
    const res = await fetch(`${this.baseUrl}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    });
    if (!res.ok) {
      const err = new Error(`NOTIF-18301: HTTP ${res.status} on ${path}`);
      useErrorStore.getState().captureError(err, { source: 'HttpNotificationAdapter', triggerAction });
      throw err;
    }
    return (await res.json()) as T;
  }

  listEntries(query: NotificationListQuery = {}): Promise<NotificationEntry[]> {
    const qs = new URLSearchParams();
    if (query.category) qs.set('category', query.category);
    if (query.severity) qs.set('severity', query.severity);
    if (query.query) qs.set('query', query.query);
    if (query.isUnreadOnly) qs.set('unreadOnly', 'true');
    if (query.limit) qs.set('limit', String(query.limit));
    const suffix = qs.toString() ? `?${qs.toString()}` : '';
    return this.requestJson<NotificationEntry[]>(suffix, undefined, 'list_notifications');
  }

  listCategories(): Promise<NotificationCategoryStats[]> {
    return this.requestJson<NotificationCategoryStats[]>('/categories', undefined, 'list_notification_categories');
  }

  record(input: NewNotificationInput): Promise<NotificationEntry> {
    return this.requestJson<NotificationEntry>('', { method: 'POST', body: JSON.stringify(input) }, 'record_notification');
  }

  async markRead(input: MarkNotificationsReadInput): Promise<number> {
    const out = await this.requestJson<{ updatedCount: number }>('/read', { method: 'POST', body: JSON.stringify(input) }, 'mark_notifications_read');
    return out.updatedCount;
  }

  clear(input: ClearNotificationsInput): Promise<{ deletedCount: number; clearedCategories: string[] }> {
    return this.requestJson('/clear', { method: 'POST', body: JSON.stringify(input) }, 'clear_notifications');
  }

  listRules(): Promise<NotificationRule[]> {
    return this.requestJson<NotificationRule[]>('/rules', undefined, 'list_notification_rules');
  }

  updateRule(input: UpdateNotificationRuleInput): Promise<NotificationRule> {
    return this.requestJson<NotificationRule>('/rules/update', { method: 'POST', body: JSON.stringify(input) }, 'update_notification_rule');
  }
}
```

### 2.2 Go Adapter (`pkg/notifications` with `*appfault.AppError` & `result.Wrap[T]`)

All Go repository functions MUST return `result.Wrap[T]` (`EntryResult`, `EntriesResult`, `RuleResult`) using registered error codes (`18300`–`18310`), positive booleans (`isEnabled`, `isBypassCooldown`), early returns, zero nested `if` blocks, and functions `<= 15` lines:

```go
// types.go
package notifications

import "coding-guidelines/common/pkg/result"

type NotificationCategoryType string

const (
	CategoryAccountSwitch NotificationCategoryType = "AccountSwitch"
	CategoryLowCredit     NotificationCategoryType = "LowCredit"
	CategoryPromptQueue   NotificationCategoryType = "PromptQueue"
	CategoryIdleAlert     NotificationCategoryType = "IdleAlert"
	CategorySystemUpdate  NotificationCategoryType = "SystemUpdate"
	CategoryEmailConfig   NotificationCategoryType = "EmailConfig"
	CategoryErrorAlert    NotificationCategoryType = "ErrorAlert"
	CategoryGeneral       NotificationCategoryType = "General"
)

type NotificationEntry struct {
	NotificationEntryId int64                    `json:"notificationEntryId"`
	ExternalUuid        string                   `json:"externalUuid"`
	CategoryType        NotificationCategoryType `json:"categoryType"`
	SeverityType        string                   `json:"severityType"`
	Title               string                   `json:"title"`
	Message             string                   `json:"message"`
	RepeatCount         int64                    `json:"repeatCount"`
	IsRead              bool                     `json:"isRead"`
	IsDismissed         bool                     `json:"isDismissed"`
	CreatedAt           int64                    `json:"createdAt"`
}

type (
	EntryResult   = result.Wrap[NotificationEntry]
	EntriesResult = result.Wrap[[]NotificationEntry]
	BoolResult    = result.Wrap[bool]
)
```

```go
// repo.go
package notifications

import (
	"context"
	"database/sql"
	"coding-guidelines/common/pkg/appfault"
	"coding-guidelines/common/pkg/errtype"
	"coding-guidelines/common/pkg/result"
)

type CategoryStore interface {
	OpenWalDB(ctx context.Context, dbPath string) (*sql.DB, error)
	InsertOrCoalesce(ctx context.Context, entry NotificationEntry, retentionLimit int) EntryResult
}

func ApplyWalPragmas(ctx context.Context, db *sql.DB) BoolResult {
	const pragmas = `PRAGMA busy_timeout = 5000; PRAGMA journal_mode = WAL; PRAGMA synchronous = NORMAL; PRAGMA foreign_keys = ON;`
	if _, err := db.ExecContext(ctx, pragmas); err != nil {
		fault := appfault.Wrap(errtype.Database, err, "NOTIF-18301: failed to apply SQLite WAL PRAGMAs").
			WithOp("notifications.ApplyWalPragmas")

		return result.WrapFailure[bool](fault)
	}

	return result.WrapSuccess(true)
}

func ValidateEntryInput(title, message string) BoolResult {
	if title == "" || message == "" {
		fault := appfault.New(errtype.Validation, "NOTIF-18300: title and message are required").
			WithOp("notifications.ValidateEntryInput")

		return result.WrapFailure[bool](fault)
	}

	return result.WrapSuccess(true)
}
```

### 2.3 Python Adapter (`sqlite3` WAL + Regex Classifier)

```python
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
import re
import sqlite3
from typing import Iterator

CLASSIFICATION_LADDER: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("AccountSwitch", re.compile(r"account[\s_-]*switch|switched|healthy account|cooldown", re.I)),
    ("LowCredit", re.compile(r"low[\s_-]*credit|quota|credit|depleted|<20%", re.I)),
    ("PromptQueue", re.compile(r"prompt[\s_-]*(?:queue|alerts)?|rerun|enqueue|queue|dispatch", re.I)),
    ("IdleAlert", re.compile(r"idle[\s_-]*(?:alert|mode|workspace)?|shutdown|armed|disarmed", re.I)),
    ("SystemUpdate", re.compile(r"system[\s_-]*update|app update|updated to|release|upgrade", re.I)),
    ("EmailConfig", re.compile(r"email[\s_-]*config|config_alerts|email|smtp|telegram|supabase", re.I)),
    ("ErrorAlert", re.compile(r"error[\s_-]*alert|no_healthy_account|error|failed|exception|fatal", re.I)),
)

CATEGORY_DB_MAP: dict[str, str] = {
    "AccountSwitch": "category-account-switch.db",
    "LowCredit": "category-low-credit.db",
    "PromptQueue": "category-prompt-queue.db",
    "IdleAlert": "category-idle-alert.db",
    "SystemUpdate": "category-system-update.db",
    "EmailConfig": "category-email-config.db",
    "ErrorAlert": "category-error-alert.db",
    "General": "category-general.db",
}


class NotificationPersistError(RuntimeError):
    """Typed Split-DB failure corresponding to NOTIF-18301 / NOTIF-18302."""


@dataclass(frozen=True)
class NotificationDraft:
    title: str
    message: str
    severity: str = "Info"
    source_module: str = "python_service"
    is_bypass_cooldown: bool = False


def classify_category(title: str, message: str, source_module: str = "") -> str:
    haystack = f"{source_module} {title} {message}"
    for category, pattern in CLASSIFICATION_LADDER:
        if pattern.search(haystack):
            return category
    return "General"


@contextmanager
def open_notification_db(db_path: Path) -> Iterator[sqlite3.Connection]:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=5.0)
    conn.row_factory = sqlite3.Row
    try:
        conn.executescript(
            "PRAGMA busy_timeout = 5000; PRAGMA journal_mode = WAL; "
            "PRAGMA synchronous = NORMAL; PRAGMA foreign_keys = ON;"
        )
        yield conn
        conn.commit()
    except sqlite3.Error as exc:
        conn.rollback()
        raise NotificationPersistError(f"NOTIF-18301: sqlite operation failed for {db_path.name}: {exc}") from exc
    finally:
        conn.close()
```

### 2.4 PHP / HTML Adapter (PDO SQLite WAL + Vanilla JS Dark-Glass Toast)

```php
<?php
declare(strict_types=1);

final class NotificationSplitStore
{
    public static function openCategoryPdo(string $notificationsDir, string $dbFilename): PDO
    {
        $path = rtrim($notificationsDir, '/\\') . DIRECTORY_SEPARATOR . $dbFilename;
        $pdo = new PDO('sqlite:' . $path, null, null, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
        $pdo->exec('PRAGMA busy_timeout = 5000; PRAGMA journal_mode = WAL; PRAGMA synchronous = NORMAL; PRAGMA foreign_keys = ON;');
        return $pdo;
    }
}
```

Vanilla HTML/JS standalone embeds render cards with `bg-[#121214]/[0.98]`, `hover:bg-[#19191d]`, `onpointerdown`/`onpointermove`/`onpointerup` (`72px` swipe dismiss), and `@keyframes agm-toast-countdown`.

---

## 3. Multi-Channel Payload Contracts (`Desktop`, `Telegram`, `Email`, `Sound`)

| Channel | Trigger Toggle | Wire / Event Contract | Redaction & Headless Fallback |
| :--- | :--- | :--- | :--- |
| **`Desktop`** (`DesktopOs`) | `isDesktopEnabled` | Emits `app://desktop-notification` with `{ title, body, severity, instance_id, account_email_masked, quota_percent, action_tab, tag }` | Headless CLI returns `"headless_no_app_handle"` cleanly; errors emit `NOTIF-18305` via `record_ignored_with_vars` |
| **`Telegram`** | `isTelegramEnabled` | HTML card fanout across `allowed_chat_ids` (fallback `allowed_chat_id`) with `clean_for_telegram_html`, `quota_bar_glyph`, and inline reply markup | Redacts bot token (`/bot<redacted>`); 60s switch-failure dedupe; partial chat failure logged (`NOTIF-18306`) while remaining chats send |
| **`Email`** | `isEmailEnabled` | Two modes: (1) Rich HTML card (`[AGM vX.Y.Z \| machine \| instance] ...` WITHOUT `[JSON]` tag) to active recipients via `dispatch_email_with_failover`; (2) Self-broadcast pure JSON (`[JSON]`, 1h lease) | Masks emails & strips credentials; SMTP failures map to `NOTIF-18307` (`record_ignored`) |
| **`Sound`** | `isSoundEnabled` (default `false`) | `{ cue: 'success' \| 'info' \| 'warning' \| 'error' \| 'critical', volume: 0..1, respectReducedMotion: true }` | Skipped automatically in headless mode or when `prefers-reduced-motion: reduce`; audio errors log `NOTIF-18308` |

### 3.1 How to Send Email Notifications & Bug Alerts End-to-End

1. **Encrypted Vault & Settings SQLite DDL (`email-vault.db` in WAL mode):**

   ```sql
   PRAGMA journal_mode = WAL;
   PRAGMA foreign_keys = ON;

   CREATE TABLE IF NOT EXISTS email_accounts (
     id              INTEGER PRIMARY KEY AUTOINCREMENT,
     label           TEXT NOT NULL,
     email           TEXT NOT NULL UNIQUE,
     smtp_host       TEXT NOT NULL,
     smtp_port       INTEGER NOT NULL DEFAULT 587,
     imap_host       TEXT NOT NULL,
     imap_port       INTEGER NOT NULL DEFAULT 993,
     use_tls         INTEGER NOT NULL DEFAULT 1,
     is_default      INTEGER NOT NULL DEFAULT 0,
     is_active       INTEGER NOT NULL DEFAULT 1,
     created_at_ms   INTEGER NOT NULL
   );

   CREATE TABLE IF NOT EXISTS email_credentials (
     account_id      INTEGER PRIMARY KEY REFERENCES email_accounts(id) ON DELETE CASCADE,
     encrypted_pass  TEXT NOT NULL,
     nonce           TEXT NOT NULL,
     updated_at_ms   INTEGER NOT NULL
   );

   CREATE TABLE IF NOT EXISTS email_notification_settings (
     id                         TEXT PRIMARY KEY CHECK (id = 'global'),
     is_enabled                 INTEGER NOT NULL DEFAULT 0,
     notify_on_workspace_switch INTEGER NOT NULL DEFAULT 1,
     notify_on_quota_drop       INTEGER NOT NULL DEFAULT 1,
     notify_on_idle_workspace   INTEGER NOT NULL DEFAULT 1,
     notify_on_system_update    INTEGER NOT NULL DEFAULT 1,
     quota_drop_threshold       INTEGER NOT NULL DEFAULT 20,
     idle_minutes_threshold     INTEGER NOT NULL DEFAULT 30,
     polling_interval_secs      INTEGER NOT NULL DEFAULT 60,
     updated_at_ms              INTEGER NOT NULL
   );

   CREATE TABLE IF NOT EXISTS notify_recipients (
     id            INTEGER PRIMARY KEY AUTOINCREMENT,
     email         TEXT NOT NULL UNIQUE,
     name          TEXT,
     is_active     INTEGER NOT NULL DEFAULT 1,
     created_at_ms INTEGER NOT NULL
   );
   ```

2. **Recipient Gating (`load_recipients_when_enabled`):**
   - Load `email_notification_settings WHERE id = 'global'`. If `is_enabled == 0`, return early without network I/O.
   - Check the specific trigger toggle (`notify_on_workspace_switch`, `notify_on_quota_drop`, `notify_on_idle_workspace`, `notify_on_system_update`, or bug-alert dispatch).
   - Query active `notify_recipients WHERE is_active = 1`. For `[JSON]` fleet config sync self-broadcasts when no external recipients exist, fall back to the default active sender account email.
3. **Prioritized Account Failover (`dispatch_email_with_failover`):**
   - Sort active `email_accounts` by `is_default DESC, id ASC`.
   - For each candidate account, decrypt its credential and call `send_via_account_credentials_with_reply(account, recipients, subject, mime_payload, reply_to_msg_id)`.
   - On SMTP connection/auth error, capture the diagnostic reason, record non-fatal failover telemetry (`NOTIF-18307`), and immediately try the next active account until one succeeds or all fail.
4. **Raw SMTP Protocol State Machine (10s Bounded TCP Timeout):**
   - Connect `TcpStream::connect_timeout(&addr, 10s)` + set `10s` read/write timeouts.
   - If `smtp_port == 465` or implicit TLS: wrap stream with TLS immediately, read `220` greeting.
   - Otherwise (port `587` STARTTLS): read `220` greeting -> `EHLO localhost` -> `STARTTLS` -> read `220` -> upgrade stream to TLS -> re-send `EHLO localhost`.
   - Authenticate: `AUTH LOGIN` -> Base64 username -> Base64 decrypted app password -> verify `235` Auth OK.
   - Envelope: normalize RFC 5321 pure `<addr>` addresses (`extract_bare_email`), send `MAIL FROM:<sender>` and one `RCPT TO:<recipient>` per target -> send `DATA` (`354`).
   - Transmit MIME payload + `\r\n.\r\n` terminator -> verify `250 OK` -> send `QUIT` via `record_ignored` (`// Justification: Server has already accepted DATA payload cleanly.`).
5. **Dual MIME Contract (`build_mime_message`) & Rich HTML Card:**
   - Prefix Subject with `[vX.Y.Z | <MachineName> | <PrimaryIP>] ...` and RFC 2047 UTF-8 Base64 encode (`=?UTF-8?B?...?=`) whenever non-ASCII bytes are present; attach `In-Reply-To` and `References` headers when replying inside an inbound audit thread.
   - **Self-Broadcast (`[JSON]` tag in Subject):** Emit `Content-Type: text/plain; charset="UTF-8"` + `Content-Transfer-Encoding: base64` containing compact serialized JSON only (never HTML).
   - **Human Notification / Bug Alert (no `[JSON]` tag):** Emit `Content-Type: multipart/alternative; boundary="agm_alt_..."` containing BOTH Base64 `text/plain` fallback AND Base64 `text/html` dark-navy gradient card (`max-width: 680px`, `Ubuntu` / `Ubuntu Mono` stacks, crisp severity pill, instance/quota telemetry table, and dark copy-friendly `<pre>` code box for CLI commands / bug reproduction steps).

```text
Subject: [v5.108.0 | DEV-WIN | 10.0.0.4] [Bug Report] 01-bug: modal-focus-drift
MIME-Version: 1.0
Content-Type: multipart/alternative; boundary="agm_mime_boundary_01"

--agm_mime_boundary_01
Content-Type: text/plain; charset="UTF-8"
Content-Transfer-Encoding: base64

<base64 plain-text bug summary + step list>
--agm_mime_boundary_01
Content-Type: text/html; charset="UTF-8"
Content-Transfer-Encoding: base64

<base64 max-width:680px HTML dark/light email card>
--agm_mime_boundary_01--
```

---

## 4. Complete CLI Suite (`agm notifications` / `gitmap notifications`)

All commands support `--json` (`-j`) returning `CliEnvelope { status, command, data, error }`. Exit codes: `0` = success, `1` = runtime / Split-DB error (`NOTIF-18301..18310`), `2` = CLI validation / usage error (`E1000` / `NOTIF-18300`).

| Subcommand | Aliases | Flags & Arguments | Behavior |
| :--- | :--- | :--- | :--- |
| `ls` | `list` | `[--category\|-c <cat>] [--severity\|-s <sev>] [--query\|-q <text>] [--unread] [--include-dismissed] [--limit\|-n <N>] [--json]` | Queries matching `category-*.db` files ordered by `CreatedAtMs DESC, NotificationEntryId DESC` (default limit `100`). |
| `categories` | `cats`, `dbs` | `[--json]` | Lists all 8 Split-DB `CategorySummaryStat` rollups (`TotalRecorded`, `UnreadCount`, `ActiveCount`, `AvgDispatchLatencyMs`). |
| `show` | `inspect`, `get` | `<id> \| --id <N> [--category\|-c <cat>] [--json]` | Displays full denormalized `NotificationEntry` metadata, timestamps, and copy text. |
| `copy` | `cp` | `[--id <N>] [--category\|-c <cat>] [--format\|-f text\|markdown\|json] [--clip]` | Formats entries cleanly; `--clip` copies to OS clipboard (degrading cleanly in headless sessions). |
| `record` | `add` | `--title <t> --message <m> [--category <c>] [--severity <s>] [--instance <i>] [--duration <ms>] [--json]` | Runs classification + `notification-rules.db` + Split-DB write (`channelType = Cli`). |
| `rules` | `rule` | `[<rule_key>] [--category <c>] [--enabled <bool>] [--toast <bool>] [--desktop <bool>] [--telegram <bool>] [--email <bool>] [--sound <bool>] [--cooldown <s>] [--duration <ms>] [--json]` | Lists rules or updates channel toggles/cooldown/duration for `<rule_key>` (`NOTIF-18303` if missing). |
| `clear` | `purge`, `rm` | `(--id <N> --category <cat>) \| --category <cat> \| --all [--json]` | Deletes targeted entry, category DB, or all 8 DBs; bare `clear` without scope exits `2` (`E1000`). |
| `broadcast` | `email-broadcast` | `<broadcast args>` | Delegates fleet email broadcast dispatch cleanly. |

### 4.1 Complete CLI Cookbook & Worked Sample Outputs (All 8 Subcommands)

Every `agm notifications` command prints human-readable tables/badges by default or machine-parseable `CliEnvelope` JSON with `--json` (`-j`). Exit status: `0` = success, `1` = runtime / SQLite error (`NOTIF-18301..18310`), `2` = CLI validation error (`E1000` / `E1001` / `NOTIF-18300`).

1. **`agm notifications ls` (`list`) — Filter Split-DB Notification Feed:**

   ```bash
   agm notifications ls --category Quota --unread --limit 2
   ```

   ```text
   Notifications (showing 2 unread in Quota)
   +----+----------+-------+---------------------------+--------------------+--------+
   | ID | Severity | Unread| Title                     | Instance / Node    | Repeat |
   +----+----------+-------+---------------------------+--------------------+--------+
   | 42 | Warning  | yes   | Account Quota Below 15%   | default / DEV-WIN  |     x3 |
   | 39 | Error    | yes   | Switch Target Stalled 10s | 3-1881  / DEV-WIN  |     x1 |
   +----+----------+-------+---------------------------+--------------------+--------+
   ```

2. **`agm notifications categories` (`cats` / `dbs`) — Inspect All 8 Category Split-DB Rollups:**

   ```bash
   agm notifications categories --json
   ```

   ```json
   {
     "status": "ok",
     "command": "notifications categories",
     "target": null,
     "data": {
       "totalCategories": 8,
       "categories": [
         { "categoryType": "Quota", "dbFile": "category-quota.db", "totalRecorded": 18, "unreadCount": 2, "avgDispatchLatencyMs": 7 },
         { "categoryType": "Error", "dbFile": "category-error.db", "totalRecorded": 9, "unreadCount": 1, "avgDispatchLatencyMs": 11 }
       ]
     }
   }
   ```

3. **`agm notifications show` (`inspect` / `get`) — Inspect Single Notification Metadata:**

   ```bash
   agm notifications show 42 --category Quota --json
   ```

   ```json
   {
     "status": "ok",
     "command": "notifications show",
     "target": null,
     "data": {
       "notificationEntryId": 42,
       "categoryType": "Quota",
       "severityType": "Warning",
       "title": "Account Quota Below 15%",
       "repeatCount": 3,
       "instanceName": "default",
       "machineNode": "DEV-WIN"
     }
   }
   ```

4. **`agm notifications copy` (`cp`) — Export Clean Payload & Clipboard Copy:**

   ```bash
   agm notifications copy --id 42 --category Quota --format markdown --clip
   ```

   ```text

   ### [WARNING | Quota] Account Quota Below 15%

   - **Instance:** default | **Node:** DEV-WIN | **Repeat:** x3
   - **Message:** Remaining quota dropped below 15% threshold; standby switch queued.

   ```

5. **`agm notifications record` (`add`) — Record CLI Event Through Rule Engine:**

   ```bash
   agm notifications record --title "Backup Verified" --message "Split-DB snapshot clean" --category Backup --severity Success --json
   ```

   ```json
   {
     "status": "ok",
     "command": "notifications record",
     "target": null,
     "data": { "notificationEntryId": 51, "categoryType": "Backup", "severityType": "Success", "sourceChannel": "Cli", "isRead": false }
   }
   ```

6. **`agm notifications rules` (`rule`) — Query or Toggle Per-Rule Channels & Cooldown:**

   ```bash
   agm notifications rules quota_drop_warning --email true --telegram true --cooldown 300 --json
   ```

   ```json
   {
     "status": "ok",
     "command": "notifications rules",
     "target": null,
     "data": {
       "ruleKey": "quota_drop_warning",
       "isEnabled": true,
       "isToastEnabled": true,
       "isEmailEnabled": true,
       "isTelegramEnabled": true,
       "cooldownSeconds": 300
     }
   }
   ```

   Missing rule sample output (exit `1`, code `NOTIF-18303`):

   ```json
   { "status": "error", "command": "notifications rules", "target": null, "error": { "code": "NOTIF-18303", "message": "Notification rule 'unknown_rule' not found in notification-rules.db" } }
   ```

7. **`agm notifications clear` (`purge` / `rm`) — Scoped Clear & Bare-Clear Guard:**

   ```bash
   agm notifications clear --category Quota --json
   ```

   ```json
   { "status": "ok", "command": "notifications clear", "target": null, "data": { "deletedCount": 18, "clearedCategories": ["Quota"] } }
   ```

   Safety refusal sample on bare `agm notifications clear --json` without scope (exit `2`):

   ```json
   { "status": "error", "command": "notifications clear", "target": null, "error": { "code": "E1000", "message": "Refusing bare clear: pass --id <N> --category <cat>, --category <cat>, or --all" } }
   ```

8. **`agm notifications broadcast` (`email-broadcast`) — Fleet Email Dispatch & Threading:**

   ```bash
   agm notifications broadcast --subject "[JSON] fleet-config-sync" --tag "sync-v1"
   ```

   ```text
   Dispatching email via primary SMTP account smtp.gmail.com:587 (STARTTLS)...
   Sent MIME text/plain [JSON] sync payload to 1 recipient(s) in 412ms.
   ```

---

## 5. Checklist

- [ ] Maintain 1:1 IPC (`list_notifications`..`update_notification_rule`) and HTTP REST (`/api/notifications*`) transport parity.
- [ ] Implement concrete adapters in TypeScript/React, Go (`*appfault.AppError` + `result.Wrap`), Python (`sqlite3` WAL), and PHP/HTML (`PDO` SQLite WAL).
- [ ] Enforce Desktop, Telegram (`/bot<redacted>`), Email (HTML without `[JSON]` vs. pure JSON `[JSON]`), and Sound (`prefers-reduced-motion`) contracts.
- [ ] Implement all 8 `agm notifications` CLI subcommands (`ls`, `categories`, `show`, `copy`, `record`, `rules`, `clear`, `broadcast`) with `--json` envelope parity.

---

## Acceptance Criteria

- **Given** a running daemon exposing HTTP `/api/notifications`, **When** `agm notifications record --title "Quota Low" --message "Account below 15%" --json` executes, **Then** `LowCredit` classification stores the entry in `category-low-credit.db` and `agm notifications ls --category LowCredit --json` returns the exact entry with exit code `0`.
- **Given** `agm notifications clear` invoked with no `--all`, `--category`, or `--id` flag, **When** parsed by `validate_clear_scope`, **Then** the CLI exits with status `2` and error `E1000` without mutating any SQLite database.
