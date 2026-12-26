# Notification Tree Split-DB, Classification & Rules Engine Specification

**Version:** 4.0.0
**Updated:** 2026-11-29
**Status:** Active
**Confidence:** Production-Ready
**Scope:** 8-category SQLite Split-DB architecture (`category-*.db`), `notification-rules.db`, full `CREATE TABLE` DDL, WAL PRAGMAs, regex classification ladder, channel toggles, cooldown/coalescing FSM, and FIFO retention pruning.

---

## 1. Standalone Split-DB Filesystem Layout

All notification state is isolated inside `<data_dir>/notifications/` so writes to one category never block reads or writes in another category or in `bugs.db`:

```text
<data_dir>/notifications/
├── notification-rules.db             # SchemaVersion, NotificationRule, NotificationRuleTimingAudit
├── category-account-switch.db        # AccountSwitch category entries + CategorySummaryStat
├── category-low-credit.db            # LowCredit category entries + CategorySummaryStat
├── category-prompt-queue.db          # PromptQueue category entries + CategorySummaryStat
├── category-idle-alert.db            # IdleAlert category entries + CategorySummaryStat
├── category-system-update.db         # SystemUpdate category entries + CategorySummaryStat
├── category-email-config.db          # EmailConfig category entries + CategorySummaryStat
├── category-error-alert.db           # ErrorAlert category entries + CategorySummaryStat
└── category-general.db               # General category entries + CategorySummaryStat
```

### Mandatory SQLite Connection PRAGMAs

Every repository connection opening `notification-rules.db` or any `category-*.db` MUST execute these four PRAGMAs immediately upon connect:

```sql
PRAGMA busy_timeout = 5000;
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;
PRAGMA foreign_keys = ON;
```

- **Schema Convention:** PascalCase table names, PascalCase column names, primary keys strictly named `{TableName}Id INTEGER PRIMARY KEY AUTOINCREMENT`, positive integer boolean flags (`IsEnabled`, `IsRead`, `IsDismissed`, `HasAction`, `IsSuppressed`), and dual-unit timestamps (`CreatedAt` Unix seconds + `CreatedAtMs` Unix milliseconds).
- **No Silent Errors:** Schema or query failures map to `NOTIF-18301` (`NOTIF-SPLIT-DB-PERSIST-FAILED`) for category databases and `NOTIF-18302` (`NOTIF-RULES-DB-FAILED`) for `notification-rules.db`.

---

## 2. Full SQLite DDL (`category-*.db` & `notification-rules.db`)

### 2.1 Per-Category Database DDL (`notifications/category-*.db`)

```sql
PRAGMA busy_timeout = 5000;
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS SchemaVersion (
    SchemaVersionId INTEGER PRIMARY KEY AUTOINCREMENT,
    Version         INTEGER NOT NULL UNIQUE,
    Description     TEXT NULL,
    UpdatedAt       INTEGER NOT NULL DEFAULT (unixepoch()),
    UpdatedAtMs     INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS NotificationEntry (
    NotificationEntryId  INTEGER PRIMARY KEY AUTOINCREMENT,
    ExternalUuid         TEXT NOT NULL UNIQUE,
    CategoryType         TEXT NOT NULL,
    CategoryLabel        TEXT NOT NULL,
    SeverityType         TEXT NOT NULL,
    ChannelType          TEXT NOT NULL,
    SourceModule         TEXT NOT NULL,
    TriggerAction        TEXT NOT NULL,
    RuleKey              TEXT NOT NULL,
    RuleName             TEXT NOT NULL,
    RuleIsEnabled        INTEGER NOT NULL DEFAULT 1,
    RuleCooldownSeconds  INTEGER NOT NULL DEFAULT 0,
    Title                TEXT NOT NULL,
    Message              TEXT NOT NULL,
    FormattedCopyText    TEXT NOT NULL,
    Description          TEXT NULL,
    Notes                TEXT NULL,
    Comments             TEXT NULL,
    InstanceId           TEXT NULL,
    InstanceName         TEXT NULL,
    AccountEmailMasked   TEXT NULL,
    MachineNode          TEXT NOT NULL,
    ActionLabel          TEXT NULL,
    ActionRoute          TEXT NULL,
    MetadataJson         TEXT NOT NULL DEFAULT '{}',
    RepeatCount          INTEGER NOT NULL DEFAULT 1,
    ToastDurationMs      INTEGER NOT NULL DEFAULT 4000,
    RenderElapsedMs      INTEGER NOT NULL DEFAULT 0,
    DispatchLatencyMs    INTEGER NOT NULL DEFAULT 0,
    IsRead               INTEGER NOT NULL DEFAULT 0,
    IsDismissed          INTEGER NOT NULL DEFAULT 0,
    HasAction            INTEGER NOT NULL DEFAULT 0,
    CreatedAt            INTEGER NOT NULL DEFAULT (unixepoch()),
    CreatedAtMs          INTEGER NOT NULL DEFAULT 0,
    UpdatedAt            INTEGER NOT NULL DEFAULT (unixepoch()),
    UpdatedAtMs          INTEGER NOT NULL DEFAULT 0,
    FirstSeenAt          INTEGER NOT NULL DEFAULT (unixepoch()),
    LastSeenAt           INTEGER NOT NULL DEFAULT (unixepoch()),
    ReadAt               INTEGER NULL,
    DismissedAt          INTEGER NULL,
    ExpiresAt            INTEGER NULL
);

CREATE INDEX IF NOT EXISTS IdxNotificationEntry_CreatedDesc
    ON NotificationEntry (CreatedAt DESC, CreatedAtMs DESC, NotificationEntryId DESC);
CREATE INDEX IF NOT EXISTS IdxNotificationEntry_ReadDismissed
    ON NotificationEntry (IsRead, IsDismissed, CreatedAt DESC, NotificationEntryId DESC);
CREATE INDEX IF NOT EXISTS IdxNotificationEntry_Coalesce
    ON NotificationEntry (SeverityType, Title, Message, InstanceId, IsDismissed, LastSeenAt DESC);
CREATE INDEX IF NOT EXISTS IdxNotificationEntry_RuleKey
    ON NotificationEntry (RuleKey, CreatedAt DESC);

CREATE TABLE IF NOT EXISTS CategorySummaryStat (
    CategorySummaryStatId    INTEGER PRIMARY KEY AUTOINCREMENT,
    CategoryType             TEXT NOT NULL UNIQUE,
    CategoryLabel            TEXT NOT NULL,
    CategoryDbFile           TEXT NOT NULL,
    TotalRecorded            INTEGER NOT NULL DEFAULT 0,
    UnreadCount              INTEGER NOT NULL DEFAULT 0,
    ActiveCount              INTEGER NOT NULL DEFAULT 0,
    DismissedCount           INTEGER NOT NULL DEFAULT 0,
    TotalRepeatHits          INTEGER NOT NULL DEFAULT 0,
    AvgDispatchLatencyMs     INTEGER NOT NULL DEFAULT 0,
    AvgRenderElapsedMs       INTEGER NOT NULL DEFAULT 0,
    LastDispatchLatencyMs    INTEGER NOT NULL DEFAULT 0,
    LastNotificationEntryId  INTEGER NULL,
    LastSeverityType         TEXT NOT NULL DEFAULT 'None',
    LastTitle                TEXT NULL,
    Description              TEXT NULL,
    LastRecordedAt           INTEGER NULL,
    LastRecordedAtMs         INTEGER NULL,
    LastClearedAt            INTEGER NULL,
    LastClearedAtMs          INTEGER NULL,
    UpdatedAt                INTEGER NOT NULL DEFAULT (unixepoch()),
    UpdatedAtMs              INTEGER NOT NULL DEFAULT 0
);
```

### 2.2 Rules & Timing Audit DDL (`notifications/notification-rules.db`)

```sql
PRAGMA busy_timeout = 5000;
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS SchemaVersion (
    SchemaVersionId INTEGER PRIMARY KEY AUTOINCREMENT,
    Version         INTEGER NOT NULL UNIQUE,
    Description     TEXT NULL,
    UpdatedAt       INTEGER NOT NULL DEFAULT (unixepoch()),
    UpdatedAtMs     INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS NotificationRule (
    NotificationRuleId     INTEGER PRIMARY KEY AUTOINCREMENT,
    RuleKey                TEXT NOT NULL UNIQUE,
    RuleName               TEXT NOT NULL,
    Description            TEXT NULL,
    CategoryType           TEXT NOT NULL,
    CategoryLabel          TEXT NOT NULL,
    CategoryDbFile         TEXT NOT NULL,
    SeverityType           TEXT NOT NULL,
    ChannelMatrixJson      TEXT NOT NULL,
    IsEnabled              INTEGER NOT NULL DEFAULT 1,
    IsToastEnabled         INTEGER NOT NULL DEFAULT 1,
    IsDesktopEnabled       INTEGER NOT NULL DEFAULT 1,
    IsTelegramEnabled      INTEGER NOT NULL DEFAULT 1,
    IsEmailEnabled         INTEGER NOT NULL DEFAULT 1,
    IsSoundEnabled         INTEGER NOT NULL DEFAULT 0,
    CooldownSeconds        INTEGER NOT NULL DEFAULT 0,
    ToastDurationMs        INTEGER NOT NULL DEFAULT 4000,
    MaxVisibleStack        INTEGER NOT NULL DEFAULT 5,
    PriorityOrder          INTEGER NOT NULL DEFAULT 100,
    TriggerCount           INTEGER NOT NULL DEFAULT 0,
    LastTriggeredAt        INTEGER NULL,
    LastTriggeredAtMs      INTEGER NULL,
    LastDispatchLatencyMs  INTEGER NOT NULL DEFAULT 0,
    CreatedAt              INTEGER NOT NULL DEFAULT (unixepoch()),
    CreatedAtMs            INTEGER NOT NULL DEFAULT 0,
    UpdatedAt              INTEGER NOT NULL DEFAULT (unixepoch()),
    UpdatedAtMs            INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS IdxNotificationRule_CategoryPriority
    ON NotificationRule (CategoryType, PriorityOrder ASC, NotificationRuleId ASC);
CREATE INDEX IF NOT EXISTS IdxNotificationRule_Enabled
    ON NotificationRule (IsEnabled, CategoryType);

CREATE TABLE IF NOT EXISTS NotificationRuleTimingAudit (
    NotificationRuleTimingAuditId INTEGER PRIMARY KEY AUTOINCREMENT,
    NotificationRuleId            INTEGER NOT NULL,
    RuleKey                       TEXT NOT NULL,
    RuleName                      TEXT NOT NULL,
    CategoryType                  TEXT NOT NULL,
    CategoryLabel                 TEXT NOT NULL,
    CategoryDbFile                TEXT NOT NULL,
    OutcomeType                   TEXT NOT NULL,
    ChannelType                   TEXT NOT NULL,
    SourceModule                  TEXT NOT NULL,
    TriggerAction                 TEXT NOT NULL,
    DispatchLatencyMs             INTEGER NOT NULL DEFAULT 0,
    EvalElapsedMs                 INTEGER NOT NULL DEFAULT 0,
    CooldownRemainingSecs         INTEGER NOT NULL DEFAULT 0,
    IsSuppressed                  INTEGER NOT NULL DEFAULT 0,
    Notes                         TEXT NULL,
    CreatedAt                     INTEGER NOT NULL DEFAULT (unixepoch()),
    CreatedAtMs                   INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (NotificationRuleId) REFERENCES NotificationRule(NotificationRuleId) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS IdxNotificationRuleTimingAudit_RuleCreated
    ON NotificationRuleTimingAudit (RuleKey, CreatedAt DESC, NotificationRuleTimingAuditId DESC);
CREATE INDEX IF NOT EXISTS IdxNotificationRuleTimingAudit_CategoryCreated
    ON NotificationRuleTimingAudit (CategoryType, CreatedAt DESC, NotificationRuleTimingAuditId DESC);
```

---

## 3. Default Rule Seed & 6 Channel Toggles

Every rule exposes 6 independent boolean toggles (`Enabled`, `Toast`, `Desktop`, `Telegram`, `Email`, `Sound`) persisted as `Is*` integer columns and mirrored into `ChannelMatrixJson` (`{"toast":bool,"desktop":bool,"telegram":bool,"email":bool,"sound":bool}`).

| Order | Category | Rule Key | Default Severity | Toast | Desktop | Telegram | Email | Sound | Cooldown (s) | TTL (ms) |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `10` | `AccountSwitch` | `rule.account_switch.default` | `Info` | `1` | `1` | `1` | `1` | `0` | `30` | `5000` |
| `20` | `LowCredit` | `rule.low_credit.default` | `Warning` | `1` | `1` | `1` | `1` | `0` | `600` | `7000` |
| `30` | `PromptQueue` | `rule.prompt_queue.default` | `Success` | `1` | `0` | `1` | `0` | `0` | `5` | `4000` |
| `40` | `IdleAlert` | `rule.idle_alert.default` | `Warning` | `1` | `1` | `1` | `1` | `0` | `600` | `6000` |
| `50` | `SystemUpdate` | `rule.system_update.default` | `Info` | `1` | `1` | `1` | `1` | `0` | `60` | `5000` |
| `60` | `EmailConfig` | `rule.email_config.default` | `Info` | `1` | `0` | `0` | `1` | `0` | `10` | `4000` |
| `70` | `ErrorAlert` | `rule.error_alert.default` | `Error` | `1` | `1` | `1` | `0` | `0` | `5` | `6500` |
| `80` | `General` | `rule.general.default` | `Info` | `1` | `0` | `0` | `0` | `0` | `0` | `4000` |

> **Bounds Validation:** On `update_rule`, `cooldownSeconds` is clamped to `>= 0`, `toastDurationMs` to `>= 500`, and `maxVisibleStack` to `[1, 10]`. Missing `ruleKey` returns `NOTIF-18303` (`NOTIF-RULE-NOT-FOUND`).

---

## 4. Regex & Token Classification Ladder

When `NewNotificationInput` omits an explicit `categoryType`, the classifier evaluates `${sourceModule} ${triggerAction} ${title} ${message}` in strict top-down priority order. The first matching rung wins:

| Priority | Category | Regex Pattern (Case-Insensitive) | Canonical Token Triggers |
| :---: | :--- | :--- | :--- |
| 1 | `AccountSwitch` | `/account[\s_-]*switch\|switched\|healthy account\|cooldown/i` | `account_switch`, `account switch`, `switched` |
| 2 | `LowCredit` | `/low[\s_-]*credit\|quota\|credit\|depleted\|<20%/i` | `low_credit`, `low credit`, `low-credit`, `<20%` |
| 3 | `PromptQueue` | `/prompt[\s_-]*(?:queue\|alerts)?\|rerun\|enqueue\|queue\|dispatch/i` | `prompt_queue`, `prompt queue`, `prompt_alerts` |
| 4 | `IdleAlert` | `/idle[\s_-]*(?:alert\|mode\|workspace)?\|shutdown\|armed\|disarmed/i` | `idle_alert`, `idle alert`, `idle mode`, `idle workspace` |
| 5 | `SystemUpdate` | `/system[\s_-]*update\|app update\|updated to\|release\|upgrade/i` | `system_update`, `system update`, `app update` |
| 6 | `EmailConfig` | `/email[\s_-]*config\|config_alerts\|email\|smtp\|telegram\|supabase\|channel config/i` | `email_config`, `email config`, `config_alerts`, `smtp` |
| 7 | `ErrorAlert` | `/error[\s_-]*alert\|no_healthy_account\|error\|failed\|failure\|exception\|refused\|fatal/i` | `error_alert`, `no_healthy_account`, or `toastType === 'error'` |
| 8 | `General` | `/.*/` (Default fallback) | Unmatched status/clipboard notices |

---

## 5. Cooldown, Coalescing & Outcome FSM (`NotificationRuleOutcomeType`)

```mermaid
stateDiagram-v2
    [*] --> Classify: Ingest NewNotificationInput
    Classify --> ScrubSecrets: Redact secrets & mask email
    ScrubSecrets --> CheckRuleEnabled: Lookup rule in notification-rules.db
    CheckRuleEnabled --> SuppressedDisabled: IsEnabled == 0
    CheckRuleEnabled --> CheckCooldown: IsEnabled == 1
    CheckCooldown --> SuppressedCooldown: !isBypassCooldown AND remaining > 0
    CheckCooldown --> CheckCoalesce: Cooldown clear or bypassed
    CheckCoalesce --> Coalesced: Active match within 15s burst window
    CheckCoalesce --> Allowed: Insert new NotificationEntry
    Allowed --> CheckChannels: Evaluate channel matrix & runtime handle
    Coalesced --> CheckChannels
    CheckChannels --> ChannelFiltered: Headless/test unisolated skip
    SuppressedDisabled --> WriteAudit
    SuppressedCooldown --> WriteAudit
    Allowed --> PruneAndRecompute
    Coalesced --> PruneAndRecompute
    PruneAndRecompute --> WriteAudit
    WriteAudit --> [*]
```

### Outcome Semantics

1. **`Allowed`:** Rule passed, new row inserted into `NotificationEntry`, `CategorySummaryStat` recomputed, `TriggerCount` incremented, and `app://notification-recorded` emitted.
2. **`Coalesced`:** Existing non-dismissed row in `NotificationEntry` matched `(SeverityType, Title, Message, COALESCE(InstanceId, ''))` with `LastSeenAt >= nowSec - 15` (`COALESCE_BURST_WINDOW_SECS = 15`); `RepeatCount` incremented by `1`, `LastSeenAt` updated, no duplicate row inserted.
3. **`SuppressedCooldown`:** `cooldownSeconds > 0` and `(nowSec - lastTriggeredAt) < cooldownSeconds` with `isBypassCooldown = false`. Entry is **not** inserted into `category-*.db`; audit row recorded with `CooldownRemainingSecs > 0` and `IsSuppressed = 1`. Returns `NOTIF-18304` when queried via strict callers.
4. **`SuppressedDisabled`:** `IsEnabled == 0`. Entry is **not** persisted to `category-*.db`; audit row written with `IsSuppressed = 1`.
5. **`ChannelFiltered`:** Dispatch filtered due to unisolated test-binary I/O guard or disabled delivery channel (`isToastEnabled == false`, headless `No AppHandle`).

### Secret Scrubbing Before Write

Every `title`, `message`, `description`, `notes`, `comments`, `metadataJson`, and `accountEmailMasked` field MUST pass through `scrub_text_secrets` / `sanitize_json_omit_secrets` / `mask_email` **before** SQL insertion so credentials never touch `category-*.db`.

---

## 6. FIFO Retention Pruning (`DEFAULT_NOTIFICATION_RETENTION_LIMIT = 50`)

Each category Split-DB independently enforces a bounded retention ceiling so `category-*.db` files never grow unbounded:
- **Default Retention Limit:** `50` entries per category (`DEFAULT_NOTIFICATION_RETENTION_LIMIT = 50`), configurable in app config and clamped to `[MIN_NOTIFICATION_RETENTION_LIMIT, MAX_NOTIFICATION_RETENTION_LIMIT]` (e.g., `[10, 500]`; `0` resolves to `50`).
- **Transactional Pruning:** Inside the same write transaction (`insert_or_coalesce_tx`) after inserting or coalescing:
  ```sql
  DELETE FROM NotificationEntry
  WHERE NotificationEntryId NOT IN (
      SELECT NotificationEntryId FROM NotificationEntry
      ORDER BY CreatedAtMs DESC, NotificationEntryId DESC
      LIMIT ?1
  );
  ```
- **Rollup Synchronization:** Immediately execute `RecomputeSummaryStat` before committing so `CategorySummaryStat` (`TotalRecorded`, `UnreadCount`, `ActiveCount`, `DismissedCount`, `TotalRepeatHits`, `AvgDispatchLatencyMs`, `LastTitle`) always matches `NotificationEntry` atomically.

---

## 7. Checklist

- [ ] Provision `notifications/notification-rules.db` and all 8 `notifications/category-*.db` files with `WAL`, `busy_timeout = 5000`, `synchronous = NORMAL`, and `foreign_keys = ON`.
- [ ] Instantiate `SchemaVersion`, `NotificationEntry`, `CategorySummaryStat`, `NotificationRule`, and `NotificationRuleTimingAudit` with `{TableName}Id` primary keys.
- [ ] Seed all 8 default `NotificationRule` rows (`priorityOrder` `10..80`, 6 channel flags, cooldowns, and durations).
- [ ] Implement the 8-rung regex/token classification ladder with `General` fallback.
- [ ] Implement the 5-outcome FSM (`Allowed`, `Coalesced`, `SuppressedCooldown`, `SuppressedDisabled`, `ChannelFiltered`) and `15s` coalescing window.
- [ ] Enforce per-category retention pruning (`DEFAULT_NOTIFICATION_RETENTION_LIMIT = 50`) and atomic `CategorySummaryStat` recomputation.

---

## Acceptance Criteria

- **Given** a burst of 3 identical notifications for `LowCredit` with `isBypassCooldown = true` within 15 seconds, **When** persisted to `category-low-credit.db`, **Then** 1 row exists in `NotificationEntry` with `RepeatCount = 3`, `CategorySummaryStat.TotalRepeatHits = 3`, and 3 rows exist in `NotificationRuleTimingAudit` (`1 Allowed`, `2 Coalesced`).
- **Given** 65 distinct notifications inserted into `category-general.db` with default retention limit `50`, **When** `insert_or_coalesce_tx` commits the 65th entry, **Then** `SELECT COUNT(*) FROM NotificationEntry` equals `50` retaining the 50 newest entries by `CreatedAtMs DESC, NotificationEntryId DESC`.
