# Blind-AI 400-Step Notification & Paired Integration Roadmap

**Version:** 4.0.0
**Updated:** 2026-11-29
**Status:** Active
**Confidence:** Production-Ready
**Scope:** 400 deterministic execution steps (`N001`–`N200` standalone Notification Subsystem + `B001`–`B200` paired Bug Recording convergence), `AC-NOTIF-001`–`010` verification assertions, and 100-point Blind-AI scoring gate.

---

## 1. Execution Model & Standalone Mode

- **Standalone Mode (`N001`–`N200`, 200 Steps):** Implementing `05-notifications/` WITHOUT `04-bug-recording/` executes **Part A (`N001`–`N200`)** and skips Part B (`B001`–`B200`). All 10 acceptance gates (`AC-NOTIF-001`..`010`) pass independently in standalone mode.
- **Full Paired Mode (`N001`–`N200` + `B001`–`B200`, 400 Steps):** Implementing both `05-notifications/` and `04-bug-recording/` executes all 400 atomic steps across 20 waves, guaranteeing HUD/toast non-interference, unified `NOTIF-18300..18310` + `BUG-18250..18260` error handling, and full cross-stack parity.

---

## 2. Part A — Standalone Notification Subsystem (`N001`–`N200`)

### Wave 1 (`N001`–`N020`): Dark-Glass CSS Tokens, Severities & Contrast

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N001** | Declare `--ui-canvas: #0c0d12` in `ui-tokens.css` | Modal root resolves `#0c0d12` |
| **N002** | Declare `--ui-surface-1: #121214` and `--ui-surface-1-hover: #19191d` | Toast resting & hover vars match |
| **N003** | Declare `--ui-surface-2: #101218` and `--ui-border-subtle: #1e2430` | Toolbar and row vars match |
| **N004** | Declare `--ui-text-primary: #f4f4f5`, `--ui-text-secondary: #d4d4d8`, `--ui-text-muted: #a1a1aa` | Typography contrast >= 7:1 |
| **N005** | Add `[data-theme="light"]` dark-glass toast overrides (`#121214/[0.98]`, `#19191d`) | Toast remains dark-glass in light mode |
| **N006** | Define `NOTIFICATION_SURFACE_TOKENS` TypeScript constants | All modal/toast class tokens exported |
| **N007** | Define `NotificationSeverityType` enum (`Success`, `Info`, `Warning`, `Error`, `Critical`, `None`) | Enum codec parses aliases case-insensitively |
| **N008** | Configure `Success` visual tokens (emerald-400 icon, `emerald-500/15` badge, `bg-emerald-400/85` bar) | Light & dark badge contrast >= 4.5:1 |
| **N009** | Configure `Info` visual tokens (sky-400 icon, `sky-500/15` badge, `bg-sky-400/85` bar) | Light & dark badge contrast >= 4.5:1 |
| **N010** | Configure `Warning` visual tokens (amber-400 icon, `amber-500/15` badge, `bg-amber-400/85` bar) | Light & dark badge contrast >= 4.5:1 |
| **N011** | Configure `Error` visual tokens (rose-400 icon, `rose-500/15` badge, `bg-rose-400/85` bar) | Light & dark badge contrast >= 4.5:1 |
| **N012** | Configure `Critical` visual tokens (`red-600/20`, `border-red-500/45`, `ring-red-500/30`, `bg-red-500` bar) | Escalated red ring & progress active |
| **N013** | Define `NOTIFICATION_CATEGORY_META` badges for all 8 categories (`sky`, `amber`, `emerald`, `orange`, `indigo`, `cyan`, `rose`, `zinc`) | All 8 pills pair `text-*-700 dark:text-*-300` |
| **N014** | Audit all `<select>` inside segmented capsules for `bg-transparent border-0 focus:ring-0 focus:outline-none` | Zero white pill-in-pill `<select>` defects |
| **N015** | Style `<option>` children with `bg-[#101218] text-zinc-100` | Dropdown popup avoids bright white flash |
| **N016** | Verify `richColors` is absent from all toast dependencies and wrappers | Zero third-party `richColors={true}` hits |
| **N017** | Define `ERROR_SEVERITY_TOKENS` & `ERROR_SURFACE_TOKENS` aligned with toast variants | Shared visual language verified |
| **N018** | Enforce `:focus-visible` 2px focus ring (`--ui-focus-ring`) on notification buttons | Keyboard focus visible with >= 3:1 contrast |
| **N019** | Enforce `@media (prefers-reduced-motion: reduce)` animation collapse rule | Progress/transition duration collapses cleanly |
| **N020** | Run contrast check across all 5 severities and 8 category pills in light/dark themes | WCAG AA/AAA matrix 100% pass |

### Wave 2 (`N021`–`N040`): CSS Keyframes, Toast Deck & Hover Physics

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N021** | Define `@keyframes agm-toast-countdown` (`scaleX(1)` -> `scaleX(0)`) in `src/App.css` | Keyframe exists in compiled stylesheet |
| **N022** | Define `.agm-toast-progress` (`linear`, `forwards`, `will-change: transform`) | Countdown bar animates smoothly |
| **N023** | Set `MAX_VISIBLE_TOASTS = 3` and `DEFAULT_TOAST_DURATION_MS = 4000` in `toastHelpers.ts` | Slice caps active visible cards at 3 |
| **N024** | Implement `getToastDeckWrapperClass` returning `-space-y-12` when collapsed (`>= 2` cards) | Collapsed stack overlaps cleanly |
| **N025** | Return `gap-1.5` from `getToastDeckWrapperClass` when `isDeckExpanded === true` | Hover expands cards to `6px` gap |
| **N026** | Implement collapsed card depth classes: idx 0 `scale-100 opacity-100 z-[30]`, idx 1 `scale-[0.985] opacity-95 z-[20]`, idx 2 `scale-[0.97] opacity-90 z-[10]` | Stack depth scales match exactly |
| **N027** | Bind `onMouseEnter` & `onFocusCapture` on deck wrapper to set `isDeckExpanded = true` | Expansion triggers on hover and keyboard focus |
| **N028** | Bind `onMouseLeave` & `onBlurCapture` checking `!e.currentTarget.contains(relatedTarget)` | Deck collapses cleanly on exit |
| **N029** | Pass `isDeckPaused={isDeckExpanded}` to every rendered `Toast` | All visible timers pause when deck expanded |
| **N030** | Track `hoveredToastId` on individual `Toast` hover/focus (`onHoverChange`) | `isHoveredCard` matches active card ID |
| **N031** | Style hovered card with `bg-[#19191d] border-white/25 ring-1 ring-white/25 shadow-2xl scale-[1.01] z-40 opacity-100` | Focused card elevates cleanly |
| **N032** | Style non-hovered sibling cards with `opacity-85` when `hasOtherHovered` is true | Unhovered siblings dim subtly |
| **N033** | Implement `useToastLifecycle` pause accounting (`remainingMsRef`, `startedAtRef`) | Remaining ms preserved across hover cycles |
| **N034** | Bind `animationPlayState: isEffectivePaused \|\| isExiting ? 'paused' : 'running'` on `.agm-toast-progress` | CSS bar freezes visually on hover |
| **N035** | Implement `handlePointerDown` ignoring non-primary buttons and `button, a` descendants | Clicks on `Details`/`Close` never start drag |
| **N036** | Implement `handlePointerMove` setting `dragOffsetX = Math.max(0, clientX - startX)` | Card tracks rightward pointer drag 1:1 |
| **N037** | Implement `handlePointerEnd` dismissing when `dragOffsetX >= 72` (`SWIPE_DISMISS_PX = 72`) | Releasing >= 72px triggers exit animation |
| **N038** | Bind `onPointerDown`, `onPointerMove`, `onPointerUp`, `onPointerCancel` on `Toast` root | All 4 pointer listeners active on card |
| **N039** | Snap card back (`dragOffsetX = 0`, `isDragging = false`) when released at `< 72px` | Partial drag restores resting position |
| **N040** | Add `EXIT_ANIMATION_MS = 200` slide-out fade (`opacity-0 translate-x-5 scale-[0.98]`) | Dismissed cards exit smoothly before unmount |

### Wave 3 (`N041`–`N060`): Coalescing, Top Capsule, Title Parsing & Accessibility

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N041** | Implement `enqueueOrCoalesceToastItem` matching `type` + `message` with no `action` | Identical bursts never spawn duplicate cards |
| **N042** | Increment `repeatCount` and `refreshSeq` upon coalescing | Coalesced toast shows `×N` badge |
| **N043** | Key `.agm-toast-progress` by `key={refreshSeq}` | Coalesced toast restarts countdown bar |
| **N044** | Reset `remainingMsRef.current = duration` when `[duration, refreshSeq]` changes | Coalesced JS timeout resets cleanly |
| **N045** | Render top segmented capsule (`bg-[#121214]/[0.96] border-white/[0.09] divide-white/[0.08] rounded-full`) | Capsule mounts only when `toasts.length > 0` |
| **N046** | Render `All Notifications` button with live `badgeCount` (`unreadCount` or fallback active count) | Clicking opens `NotificationsModal` |
| **N047** | Render `+{queuedCount} more` pill button when `toasts.length > MAX_VISIBLE_TOASTS` | Hidden when `<= 3` toasts, opens modal when shown |
| **N048** | Render `Clear` button invoking `clearActiveToasts()` | Empties active deck and resets hover/expand |
| **N049** | Set `MAX_SPLIT_TITLE_LEN = 48` and implement `trySplitBySeparator` | Rejects prefixes `< 2` or `> 48` chars |
| **N050** | Guard `trySplitBySeparator` against `http:`/`https:` schemes and single-letter drive prefixes | URLs and Windows drive paths do not split erroneously |
| **N051** | Split `': '` (preserving body casing) and `' — '` (capitalizing body first char) in `parseToastContent` | Colon and em-dash titles render cleanly |
| **N052** | Fall back to `TOAST_VARIANTS[type].defaultTitle` when no explicit title or valid split matches | Every toast renders a non-empty title |
| **N053** | Implement `formatToastRelativeTime` (`Just now`, `Xs ago`, `1 min ago`, `X mins ago`, `Xh ago`) | Updates every `TIME_TICK_MS = 10000` |
| **N054** | Implement `formatToastCopyText` formatting `[SEVERITY] Title (×N)`, body, and `Time (UTC)` | Copy text includes UTC ISO-8601 stamp |
| **N055** | Set `role="alert"` and `aria-live="assertive"` for `error` toasts | Screen reader announces urgent failures |
| **N056** | Set `role="status"` and `aria-live="polite"` for `success`, `info`, and `warning` toasts | Screen reader announces non-blocking notices |
| **N057** | Add `aria-atomic="true"`, `data-stack-index`, and `data-stack-total` attributes | Assistive & test selectors deterministic |
| **N058** | Mount `ToastContainer` via `createPortal(..., document.body)` at `z-[250000]` | Toasts float above `NotificationsModal` (`99999`) |
| **N059** | Wire `showToast` fallback warning when `addToastExternal` is null | Calls `trackWarning` (zero silent failure) |
| **N060** | Add unit tests verifying deck stack math, 72px swipe, coalescing, and colon/dash split | All toast unit tests pass |

### Wave 4 (`N061`–`N080`): 8-Category Split-DB & `notification-rules.db` DDL

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N061** | Implement `resolve_notifications_dir` resolving `<data_dir>/notifications/` | Respects `explicit_base` and `ABV_DATA_DIR` |
| **N062** | Implement `should_skip_unisolated_disk_io` test-isolation guard | Unisolated unit tests avoid writing real user dir |
| **N063** | Configure `open_wal_conn` with `busy_timeout = 5000`, `journal_mode = WAL`, `synchronous = NORMAL`, `foreign_keys = ON` | All 4 PRAGMAs verified on opened connections |
| **N064** | Define `NotificationCategoryType` enum (`AccountSwitch`, `LowCredit`, `PromptQueue`, `IdleAlert`, `SystemUpdate`, `EmailConfig`, `ErrorAlert`, `General`) | Maps 1:1 to `category-*.db` filenames |
| **N065** | Create `SchemaVersion` DDL table (`SchemaVersionId INTEGER PRIMARY KEY AUTOINCREMENT`) | Instantiates cleanly in rules & category DBs |
| **N066** | Create `NotificationEntry` DDL with all 41 PascalCase columns and `NotificationEntryId` PK | Schema matches `003` §2.1 |
| **N067** | Create 4 indexes (`CreatedDesc`, `ReadDismissed`, `Coalesce`, `RuleKey`) on `NotificationEntry` | `sqlite_master` confirms all 4 indexes |
| **N068** | Create `CategorySummaryStat` DDL with rollup metrics (`TotalRecorded`, `UnreadCount`, `ActiveCount`, `TotalRepeatHits`, `AvgDispatchLatencyMs`) | `CategoryType UNIQUE` seeded per DB |
| **N069** | Create `NotificationRule` DDL in `notification-rules.db` (`NotificationRuleId` PK, 6 `Is*` flags, `ChannelMatrixJson`) | Unique `RuleKey` constraint enforced |
| **N070** | Create `NotificationRuleTimingAudit` DDL with `FOREIGN KEY (NotificationRuleId) REFERENCES NotificationRule(NotificationRuleId) ON DELETE CASCADE` | Cascade delete verified in SQLite |
| **N071** | Create `IdxNotificationRule_CategoryPriority`, `IdxNotificationRule_Enabled`, and timing audit indexes | All rule & audit indexes present |
| **N072** | Seed `DEFAULT_RULE_SPECS` for all 8 categories (`rule.<slug>.default`, priorities `10..80`) | `seed_default_rules()` idempotent via `INSERT OR IGNORE` |
| **N073** | Isolate SQL strings into `CategoryNotificationSqlQueryType` and `NotificationRuleSqlQueryType` enum registries | Zero inline SQL strings in repositories |
| **N074** | Implement `NotificationRuleRepositoryTrait` (`list_rules`, `find_rule_by_key`, `update_rule`, `reset_default_rules`, `insert_timing_audit`) | Trait decouples SQLite from business logic |
| **N075** | Implement `CategoryNotificationRepositoryTrait` (`init_schema`, `insert_or_coalesce`, `list_entries`, `mark_read`, `dismiss_entry`, `clear_category`, `get_summary_stat`) | Trait supports mock & SQLite implementations |
| **N076** | Protect Split-DB & Rules-DB writes with process-wide single-writer mutex (`CATEGORY_WRITE_LOCK`, `RULES_WRITE_LOCK`) | Concurrent bursts trigger zero `SQLITE_BUSY` errors |
| **N077** | Implement transactional `PruneExcessEntries` enforcing `DEFAULT_NOTIFICATION_RETENTION_LIMIT = 50` | Retention limit clamped and applied per DB |
| **N078** | Execute `RecomputeSummaryStat` inside every insert, mark-read, dismiss, prune, and clear transaction | Summary counters remain 100% synchronized |
| **N079** | Wrap missing `ruleKey` as `NOTIF-18303` and DB failures as `NOTIF-18301`/`NOTIF-18302` | Typed `AppError` propagates to caller |
| **N080** | Run Split-DB integration tests inside isolated temp directory verifying all 9 `.db` files | WAL mode and schema integrity pass |

### Wave 5 (`N081`–`N100`): Classifier, Secret Scrubbing & Cooldown FSM

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N081** | Implement ordered 8-category regex ladder (`AccountSwitch` -> ... -> `General`) in TypeScript | Priority matches `003` §4 exactly |
| **N082** | Implement matching token classification (`CLASSIFY_PAIRS`) in Rust/Go/Python/PHP backends | Cross-stack classification results identical |
| **N083** | Scrub `title`, `message`, `description`, `notes`, `comments` via `scrub_text_secrets` before DB insert | Bearer tokens, JWTs, API keys never persisted |
| **N084** | Sanitize `metadataJson` via `sanitize_json_omit_secrets` (fallback `{}`) | Nested secret keys stripped cleanly |
| **N085** | Mask `accountEmail` via `mask_email` (`a***@domain.com`) before writing `AccountEmailMasked` | Raw emails masked consistently |
| **N086** | Pre-compute denormalized `FormattedCopyText` with Local + UTC timestamps on insert | Single-row copy requires zero runtime join |
| **N087** | Implement `NotificationRuleOutcomeType` enum (`Allowed`, `Coalesced`, `SuppressedCooldown`, `SuppressedDisabled`, `ChannelFiltered`) | All 5 FSM states covered exhaustively |
| **N088** | Evaluate `rule.isEnabled`: if false, write `SuppressedDisabled` timing audit and skip DB entry write | Disabled rules suppress storage & delivery |
| **N089** | Evaluate `compute_cooldown_remaining(rule, now_sec, is_bypass_cooldown)`: if `> 0`, write `SuppressedCooldown` audit | Remaining cooldown seconds logged in audit |
| **N090** | Support `isBypassCooldown = true` for critical/explicit override alerts | Cooldown bypassed only when explicitly flagged |
| **N091** | Implement `COALESCE_BURST_WINDOW_SECS = 15` query matching `(SeverityType, Title, Message, InstanceId, IsDismissed = 0)` | Matching burst increments `RepeatCount` |
| **N092** | Update `DispatchLatencyMs`, `RenderElapsedMs`, `UpdatedAt`, and `LastSeenAt` on coalesced hit | Metrics reflect latest burst timing |
| **N093** | Increment `NotificationRule.TriggerCount` and `LastTriggeredAt` on allowed/coalesced persistence | Rule statistics remain accurate |
| **N094** | Emit `NotificationRuleOutcomeType::ChannelFiltered` for unisolated test-mode or disabled channels | Outcomes recorded without side effects |
| **N095** | Validate `update_rule` bounds: `cooldownSeconds >= 0`, `toastDurationMs >= 500`, `maxVisibleStack` in `[1, 10]` | Invalid bounds clamped cleanly |
| **N096** | Synchronize boolean columns (`IsToastEnabled`..`IsSoundEnabled`) into `ChannelMatrixJson` on every rule seed/update | JSON matrix and boolean columns stay 1:1 |
| **N097** | Build `format_entries_export` supporting `Text`, `Markdown`, and `Json` copy formats | Export blocks match CLI and UI outputs |
| **N098** | Implement client-side 15-second coalescing (`coalesceClientEntry`) and `isSkipPersist` deduplication | Ephemeral UI toasts never spam memory |
| **N099** | Implement `resolveRetentionLimit` clamping config override (`notification_retention_limit`) | Store slice stays bounded to retention limit |
| **N100** | Verify FSM transitions (`Allowed`, `Coalesced`, `SuppressedCooldown`, `SuppressedDisabled`) via unit tests | All 5 FSM outcomes pass assertions |

### Wave 6 (`N101`–`N120`): Dual Transport (IPC + HTTP REST) & Real-Time Events

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N101** | Register IPC command `list_notifications` delegating to `spawn_notif_blocking` | Async executor never blocks on SQLite I/O |
| **N102** | Register IPC commands `list_notification_categories` and `record_notification` | Returns typed `AppResult` / `NotificationEntry` |
| **N103** | Register IPC commands `mark_notifications_read`, `dismiss_notification`, and `clear_notifications` | Supports single ID, category, and `isAll` |
| **N104** | Register IPC commands `list_notification_rules` and `update_notification_rule` | Returns updated `NotificationRule` DTO |
| **N105** | Mount Axum/REST routes `GET/POST /api/notifications` and `GET /api/notifications/categories` | Accepts both camelCase and snake_case aliases |
| **N106** | Mount HTTP routes `POST /api/notifications/read`, `/dismiss`, `/clear` | Returns dual camelCase/snake_case output DTOs |
| **N107** | Mount HTTP routes `GET /api/notifications/rules` and `POST /api/notifications/rules/update` | Invalid category returns 400 (`E1000`/`NOTIF-18300`) |
| **N108** | Define `NOTIFICATION_RECORDED_EVENT = "app://notification-recorded"` payload (`NotificationRecordedEvent`) | Includes `entry`, `isToastRequested`, and `summary` |
| **N109** | Implement `emit_notification_recorded` calling `record_ignored` + `// Justification:` if Tauri emit fails | Never blocks persistence on missing window |
| **N110** | Subscribe frontend store to `app://notification-recorded` calling `useNotificationStore.getState().ingestRecordedEvent` | Live backend alerts hydrate Feed immediately |
| **N111** | Display toast when `event.isToastRequested === true` using `mapSeverityToToastType` and `toastDurationMs` | Toast reflects backend rule duration & severity |
| **N112** | Implement `canInvokeBackendInRuntime` guarding SSR/Node unit tests from unmocked browser IPC calls | Unit tests run cleanly without window |
| **N113** | Implement `persistClientToastAsync` replacing provisional `client-toast-*` UUID with persisted DB row | UUID reconciled seamlessly after DB write |
| **N114** | Catch `persistClientToastAsync` failures with `useErrorStore.getState().trackWarning(...)` | Zero silent `.catch(() => {})` |
| **N115** | Normalize backend responses (`normalizers.ts`) handling camelCase & snake_case seamlessly | IPC and HTTP responses normalize identically |
| **N116** | Implement `NotificationActionType` exhaustive action dispatcher (`InitDbs`..`ListTimingAudits`) | 15 action variants exhaustively matched |
| **N117** | Implement `record_notification_best_effort` calling `record_ignored_with_vars` + `// Justification:` on err | Non-blocking hubs never abort main flow |
| **N118** | Write HTTP router integration tests verifying wrapped and direct payloads + invalid category rejection | All proxy route tests pass |
| **N119** | Write frontend service tests verifying IPC + HTTP fallback routing | Both transports pass mock assertions |
| **N120** | Verify `app://notification-recorded` triggers store update + toast insertion end-to-end | Real-time sync test passes |

### Wave 7 (`N121`–`N140`): Multi-Channel Delivery (`Desktop`, `Telegram`, `Email`, `Sound`)

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N121** | Define `DesktopNotificationPayload` (`title`, `body`, `severity`, `instance_id`, `account_email_masked`, `quota_percent`, `action_tab`, `tag`) | Serializes cleanly over `app://desktop-notification` |
| **N122** | Implement `dispatch_desktop_notification` returning `HEADLESS_NO_APP_HANDLE_STATUS` when headless | Zero panics/errors in CLI or headless daemon |
| **N123** | Wrap desktop emit errors with `record_ignored_with_vars` + `// Justification:` (`NOTIF-18305`) | Desktop failure stays observable in logs |
| **N124** | Implement frontend Web Notification API listener for `app://desktop-notification` gated by permission | Renders OS banner when permission granted |
| **N125** | Implement Telegram multi-chat resolution (`allowed_chat_ids` fanout -> fallback `allowed_chat_id`) | Empty target list fails cleanly (`NOTIF-18306`) |
| **N126** | Implement `/bot<redacted>` bot-token secret redaction before logging Telegram HTTP errors | Bot tokens never appear in logs or UI |
| **N127** | Implement `clean_for_telegram_html` and `quota_bar_glyph` for Telegram notification cards | HTML entities escaped safely |
| **N128** | Implement 60s switch-failure dedupe (`SWITCH_FAILURE_DEDUPE_SECS = 60`) | Burst failures suppress duplicate Telegram spam |
| **N129** | Implement parallel multi-chat fanout (`join_all`) tracking partial failures via `record_ignored_app_error` | One bad chat does not block healthy chats |
| **N130** | Implement rich HTML Email card builder (`[AGM vX.Y.Z \| machine \| instance] ...` without `[JSON]`) | Renders rich HTML email across dark/light clients |
| **N131** | Implement pure machine JSON self-broadcast (`[JSON]` subject tag, 1h lease payload) | Machine consumers parse pure JSON reliably |
| **N132** | Gate email dispatch by `email_settings.is_enabled`, feature flag, and active recipient list | Disabled email channel skips cleanly |
| **N133** | Wire `dispatch_email_with_failover` and log failures via `record_ignored` (`NOTIF-18307`) | SMTP failover executes cleanly |
| **N134** | Implement Sound channel controller reading `rule.isSoundEnabled` (default `false`) | Never plays audio when disabled |
| **N135** | Suppress Sound cue automatically in headless processes and when `prefers-reduced-motion: reduce` matches | Respects OS accessibility preferences |
| **N136** | Route WebAudio/OS sound playback errors to `trackWarning` (`NOTIF-18308`) | Blocked autoplay audio logs warning cleanly |
| **N137** | Implement `AlertSeverity` multi-channel matrix (`Info` -> Supabase, `Warning` -> Telegram+Supabase, `Critical` -> Email+Telegram+Supabase) | Severity routing matches rule defaults |
| **N138** | Implement `LowCreditAlertPayload` cooldown (`600s`, `1.0%` drop step) + recovery slot eviction | Prevents repeat quota alert fatigue |
| **N139** | Record every hub alert into Split-DB (`record_switch_hub_notification`, `record_low_credit_hub_notification`) | External channel events mirror into Feed |
| **N140** | Add unit tests for headless desktop skip, Telegram token redaction, and Email `[JSON]` gating | All channel tests pass |

### Wave 8 (`N141`–`N160`): Navbar Capsule, `NotificationsModal` & `NotificationDetailModal`

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N141** | Render `[Debug] \| [NotificationCenterBadge] \| [ErrorQueueBadge]` segmented capsule in `Navbar.tsx` | All 3 buttons inside single `rounded-full` container |
| **N142** | Style `NotificationCenterBadge` (`rounded-none`, cyan highlight on `unreadCount > 0`, `99+` cap) | Fetches category counts on mount |
| **N143** | Wire `ErrorQueueBadge` single-click -> `NotificationsModal` (`Errors` tab) and double-click -> `ErrorModal` (`Stack`) | Both interactions work predictably |
| **N144** | Build `NotificationsModal` shell (`z-[99999]`, `bg-[#0c0d12] border-[#1e2430]`, backdrop `bg-black/75`) | Escape key closes modal cleanly |
| **N145** | Build `NotificationsModalHeader` showing `Unread: N`, `Total: N`, `Cap: {limit}/cat`, 3 tabs (`Notifications`, `Errors`, `Rules`), `Refresh`, `Close` | Badges stay `tabular-nums` and aligned |
| **N146** | Build `NotificationsToolbar` category chips (`All` + 8 categories with `activeCount` and DB file tooltips) | Clicking chip filters feed immediately |
| **N147** | Add severity filter `<select>`, search input (clearable), and inline `Text\|Markdown\|Json` `<select>` | Filters combine reactively (`useMemo`) |
| **N148** | Add segmented action bar (`Copy All`, `Export All`, `Copy CLI`, `Read All`, `Clear Notifs & Errors`, inline `Confirm`/`Cancel` for `Clear All`/`Clear DB`) | Requires explicit confirmation before wipe |
| **N149** | Build `NotificationFeedRow` with severity icon, unread cyan dot, short category badge, `×N`, local+UTC hover tooltip | Clicking row opens `NotificationDetailModal` |
| **N150** | Wire row quick actions (`Copy`, conditional `Rerun` prompt button, `Details`, `Read`, `Clear`) with `stopPropagation()` | Action clicks do not trigger row inspection |
| **N151** | Build `NotificationRulesPanel` & `NotificationRuleRow` rendering rule metadata, hits, latency, and idle/last-triggered tooltip | Filterable by `activeCategory` |
| **N152** | Render 6 toggle pills (`Enabled`, `Toast`, `Desktop`, `Telegram`, `Email`, `Sound`) with `aria-pressed` | Each toggle sends single-field `updateRule` |
| **N153** | Render `Cooldown(s)` & `TTL(ms)` numeric inputs + `Save` button inside `NotificationRuleRow` | Disabled while `savingRuleKey === rule.ruleKey` |
| **N154** | Build `NotificationDetailModal` (`z-[100020]`) rendering above `NotificationsModal` (`z-[99999]`) | Backdrop click & `Esc` (capture phase) close detail only |
| **N155** | Render 8-cell Split-DB telemetry grid (`db`, `rule`, `local`, `utc`, `inst`, `node`, `lat`, `ttl`) inside detail modal | Timestamps display both Local TZ and UTC |
| **N156** | Render `<pre>` formatted payload preview + borderless `Text\|Markdown\|Json` `<select>` + `Copy` + `Mark Read` | Detail modal supports one-click export copy |
| **N157** | Render empty states for `Feed` (`Bell` icon), `Errors` (`ShieldCheck` + `Inspect Diagnostics`), and `Rules` | Clean instructions shown when empty |
| **N158** | Add footer bar showing `CLI: agm notifications ls` and `Split-DB: notifications/category-*.db` | Signals CLI parity directly in UI |
| **N159** | Render inline dismissible error banner with `Retry` button when `s.error` is non-null | Failed store fetches remain visible & recoverable |
| **N160** | Add component tests for `NotificationsModal`, `NotificationCenterBadge`, `NotificationDetailModal`, and `NotificationRuleRow` | All modal UI tests pass |

### Wave 9 (`N161`–`N180`): `ErrorModal` Escalation, `Auto IDE` & `No Silent Errors`

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N161** | Implement `resolveRecentErrorForToast(type, createdAt)` checking `RECENT_ERROR_WINDOW_MS = 5000` | Matches `recentErrors[0]` within 5s window |
| **N162** | Wire Toast `Details` button to escalate matched errors to `openErrorModal(recentError, 'overview')` & dismiss toast | Opens `ErrorModal` at `z-[999999]` |
| **N163** | Fallback Toast `Details` to `NotificationDetailModal` (`z-[100020]`) when outside 5s error window | Operational toasts inspect cleanly |
| **N164** | Build `ErrorModal` (`z-[999999]` portal) with 4 tabs (`Stack`, `Overview`, `Backend`, `Context`) and queue `<` / `>` navigator | Escape closes `ErrorModal` without side effects |
| **N165** | Implement `StackTab` with source-map resolution, `[triggerAction]` hints on minified frames, raw toggle, and `BackendStackCard` | Raw hex backtraces fall back to readable label |
| **N166** | Implement `OverviewTab` with severity callout, 2-space JSON formatter, `SourceVariableContextCard`, `User Interaction Flow`, and `Suggested Fixes` | All sections have working `ItemCopyButton` |
| **N167** | Implement `BackendTab` and `ContextTab` (`LocationOperationSection`, `RuntimeVariablesTable`, raw JSON) | Displays endpoint, status, variables, and trace |
| **N168** | Build `NotificationErrorsToolbar` & `NotificationErrorsPanel` inside `NotificationsModal` `Errors` tab | Live-synced with `useErrorStore.recentErrors` |
| **N169** | Persist `Auto IDE` switch under `localStorage` key `'agm_auto_send_errors_to_ide'` + sync custom event | Syncs across toolbar instances instantly |
| **N170** | Pre-seed existing `recentErrors` IDs in `initAutoSendErrorsToIdeListener()` on boot | Boot never floods IDE with historical errors |
| **N171** | Implement `isAutoSendExcludedError` blocking non-`'error'` levels, `AUTO_SEND_EXCLUDED_SOURCES`, and `AUTO_SEND_EXCLUDED_ACTIONS` | Prevents infinite error->IDE->error feedback loops |
| **N172** | Enforce `isAutoSendInFlight` mutex, `AUTO_SEND_MAX_TRACKED_IDS = 500`, and `AUTO_SEND_COOLDOWN_MS = 15_000` per `${code}::${msg}` signature | Identical errors within 15s blocked (`NOTIF-18309`) |
| **N173** | Prefix `buildSendErrorsToIdePrompt` / `buildSendSingleErrorToIdePrompt` with `'Fix it logically with RCA properly'` + `redactSensitiveText` | Secrets scrubbed before IDE dispatch |
| **N174** | Implement `resolveDefaultIdeTargetId` picking active running IDE -> first running IDE -> fallback `'default'` | Target IDE selector updates automatically |
| **N175** | Implement `clearAllNotificationsAndErrors` clearing all 8 `category-*.db` stores and `useErrorStore.clearRecentErrors()` | Unified clear returns boolean & logs on failure |
| **N176** | Implement `clearAllNotificationsAndErrorsWithToast` emitting non-persisted feedback toast (`skipPersist: true`) | Prevents clearing toast from re-populating empty feed |
| **N177** | Implement `buildErrorCopyAllPayload` with `redactSensitiveText` (Markdown) and `createJsonEnvelope('agm/error-history', ...)` (JSON) | All copy/export paths enforce secret redaction |
| **N178** | Audit every notification TS `catch` block to call `trackWarning` or `captureError` | Zero bare `catch {}` or `.catch(() => {})` |
| **N179** | Audit every notification Rust `Result` discard to call `record_ignored*` + `// Justification:` | Zero unrecorded `let _ =` or `.ok()` |
| **N180** | Run `errorIdeAndClear656.test.ts` verifying 5s escalation, 15s Auto IDE cooldown, loop exclusions, and unified clear | All error integration tests pass |

### Wave 10 (`N181`–`N200`): Cross-Stack Adapters, CLI Parity & Verification

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **N181** | Implement `HttpNotificationAdapter` in TypeScript with error store escalation on non-2xx responses | Works standalone over pure HTTP REST |
| **N182** | Implement Go `types.go` (`NotificationCategoryType`, `NotificationEntry`, `EntryResult = result.Wrap[NotificationEntry]`) | Conforms to `result.Wrap` & `types.go` rule |
| **N183** | Implement Go `repo.go` (`ApplyWalPragmas`, `ValidateEntryInput`) returning `*appfault.AppError` (`NOTIF-18300..18310`) | Zero raw `errors.New` or `os.Exit` in leaf funcs |
| **N184** | Implement Python `open_notification_db` context manager + `CLASSIFICATION_LADDER` + `NotificationPersistError` | Rolls back and raises typed exception on SQLite error |
| **N185** | Implement PHP `NotificationSplitStore::openCategoryPdo` with `PDO::ERRMODE_EXCEPTION` and WAL PRAGMAs | Strict types + PDO SQLite WAL verified |
| **N186** | Implement HTML/Vanilla JS standalone toast deck embed (`#121214/[0.98]`, `72px` pointer swipe, `@keyframes agm-toast-countdown`) | Functions in plain HTML without React runtime |
| **N187** | Register CLI command `agm notifications ls` (`list`) with `--category`, `--severity`, `--query`, `--unread`, `--include-dismissed`, `--limit`, `--json` | Exits 0 with `CliEnvelope` JSON |
| **N188** | Register CLI command `agm notifications categories` (`cats`, `dbs`) | Renders 8-row summary table or JSON |
| **N189** | Register CLI command `agm notifications show <id>` (`inspect`, `get`) | Missing ID exits 1 with config error |
| **N190** | Register CLI command `agm notifications copy` (`cp`) supporting `--format text\|markdown\|json` and `--clip` | Headless `--clip` degrades gracefully with warning |
| **N191** | Register CLI command `agm notifications record` (`add`) supporting `--title`, `--message`, `--category`, `--severity`, `--instance`, `--duration` | Persists & triggers rule evaluation |
| **N192** | Register CLI command `agm notifications rules` (`rule`) supporting read & mutation flags (`--enabled`, `--toast`..`--sound`, `--cooldown`, `--duration`) | Unknown `ruleKey` exits 1 with `NOTIF-18303` |
| **N193** | Register CLI command `agm notifications clear` (`purge`, `rm`) requiring `--id`+`--category`, `--category`, or `--all` | Bare `clear` exits 2 (`E1000`) |
| **N194** | Register CLI command `agm notifications broadcast` (`email-broadcast`) | Routes fleet broadcast cleanly |
| **N195** | Verify `007-notification-error-codes.json` (`NOTIF-18300`–`18310`) has zero collisions in master registry | Validator confirms zero overlap with `18250..18299` |
| **N196** | Run Rust unit tests for `notification_db`, `notification_hub`, and `admin_notifications` | 100% pass with isolated temp dir |
| **N197** | Run CLI smoke commands (`ls`, `categories`, `rules`, `record`, `show`, `clear --all --json`) | Exit code 0 on valid runs, exit 2 on invalid args |
| **N198** | Run frontend unit/component tests and production TypeScript build (`tsc --noEmit && npm run build`) | Zero TS or Vite bundle errors |
| **N199** | Run `cargo fmt -- --check` and `cargo clippy --all-targets --all-features` | Zero formatting or clippy warnings |
| **N200** | Score implementation against `AC-NOTIF-001`–`010` and Blind-AI 100-point rubric | Passing score `>= 95/100` with 0 critical fails |

---

## 3. Part B — Paired Bug Recording & Notification Convergence (`B001`–`B200`)

> **Optional Integration Track:** Execute Part B only when deploying `04-bug-recording/` alongside `05-notifications/`. Standalone notification consumers stop after `N200`.

### Wave 11 (`B001`–`B020`): Registry Alignment & Non-Interference Shielding

| Step | Action & Target | Pass Assertion |
| :--- | :--- | :--- |
| **B001** | Verify `BUG-18250..18260` (`04-bug-recording/error-codes.json`) and `NOTIF-18300..18310` (`05-notifications/007-notification-error-codes.json`) share disjoint ranges | Zero numeric ID collisions |
| **B002** | Stamp `data-audit-ignore="true"` on `ToastContainer` portal root so bug recorder skips transient toast clicks | Clicking `Details`/`Close` records zero bug steps |
| **B003** | Stamp `data-audit-ignore="true"` on `NotificationsModal` and `NotificationDetailModal` shells when bug recording excludes self-inspection | Self-recording feedback loop prevented |
| **B004** | Stamp `data-audit-ignore="true"` on `ErrorModal` portal container | Error inspection does not pollute active bug step log |
| **B005** | Ensure `ToastContainer` (`z-[250000]`) clears Bug Recorder HUD (`z-[10100]`) without overlapping HUD minimize bar | HUD popovers and toast deck stay readable |
| **B006** | Verify `bugs.db` lives in `.logs/recorded-bugs/bugs.db` while notifications live in `<data_dir>/notifications/*.db` | Zero SQLite file or lock contention between subsystems |
| **B007** | Emit `PromptQueue` / `General` toast when bug recording starts (`skipPersist: true` optional) | User gets immediate visual confirmation |
| **B008** | Route `BUG-18251` (`BUG-PERSIST-FAILED`) and `BUG-18260` (`BUG-SVG-RASTERIZATION-FAILED`) through `useErrorStore.captureError` | Captures trigger 5s toast->`ErrorModal` escalation |
| **B009** | Route `BUG-18254` (`BUG-STORAGE-QUOTA-EXCEEDED`) as `Warning` severity notification under `General`/`ErrorAlert` | Warning badge surfaces without modal interruption |
| **B010** | Map `BUG-18255` (`BUG-INVALID-STATUS-TRANSITION`) to toast `Error` with `Details` escalation | Invalid triage transitions explain 7-state FSM |
| **B011** | Map `BUG-18256` (`BUG-OFFLINE-CACHE-CORRUPT`) to `Critical` notification (`red-600/20`) | Critical red border & sound option supported |
| **B012** | Map `BUG-18259` (`BUG-LIGHTBOX-FOCUS-LOST`) to `trackWarning` non-blocking warning | Recorded in `Errors` tab cleanly |
| **B013** | Exclude `ToastContainer` nodes from `rasterizeViewportSvg` clone via `[data-recorder-hud="true"], [data-audit-ignore="true"]` option | Screenshots capture app cleanly without transient overlays |
| **B014** | Allow Bug Recorder stop-time hydration to query recent `NotificationEntry` events (`±2000ms` window) | Correlates notifications fired during bug reproduction |
| **B015** | Include recent notification summaries in `backend_context_json.recentLogs` during `bug:stop` | Enriches `AI_BUG_REPORT.md` context |
| **B016** | Redact notification secrets identically via shared `scrub_text_secrets` / `redactSensitiveText` helpers | One canonical secret scrubber across both modules |
| **B017** | Share `ERROR_SURFACE_TOKENS` and `NOTIFICATION_SURFACE_TOKENS` dark-glass surface palette | Consistent `#0c0d12` / `#101218` / `#121214` aesthetics |
| **B018** | Ensure `BugRecorder` replay spotlight (`z-[10050]`) sits below `ToastContainer` (`z-[250000]`) | Replay progress/abort toasts stay visible above spotlight |
| **B019** | Share inline `<select>` borderless styling (`bg-transparent border-0`) across Previous Bugs & Notifications toolbars | Zero pill-in-pill regressions across modals |
| **B020** | Verify `clearAllNotificationsAndErrors` never deletes `.logs/recorded-bugs/bugs.db` | Bug recordings remain preserved when notifications clear |

### Wave 12 (`B021`–`B040`): Shared Secret Scrubbing & PII Parity

- [ ] **B021:** Inventory every regex pattern in shared secret sanitizer (`Bearer`, `JWT`, `sk-`, `ghp_`, `AIza`, `xoxb`).
- [ ] **B022:** Define canonical secret redaction constants module usable by both Notifications and Bug Recording.
- [ ] **B023:** Enforce Bearer token scrubbing on `NotificationEntry.message`, `description`, and `metadata_json`.
- [ ] **B024:** Enforce API key scrubbing on `NotificationRuleTimingAudit.suppression_reason` before SQLite insert.
- [ ] **B025:** Scrub URL query secrets (`?token=`, `?key=`, `?sig=`, `?auth=`) in `action_route` and `urls_and_network.json`.
- [ ] **B026:** Scrub SQLite/Postgres/SMTP DSN credentials (`smtp://user:pass@`, `postgres://...`) before persisting errors.
- [ ] **B027:** Implement deterministic email masking (`a***@domain.com`) for `account_email_masked` in toast and Desktop payloads.
- [ ] **B028:** Implement Telegram bot token regex scrubber (`/bot[0-9]+:[A-Za-z0-9_-]+/` -> `/bot<redacted>`) before log/DB persistence.
- [ ] **B029:** Strip SMTP `encrypted_pass` and `nonce` fields from every notification API/CLI response DTO.
- [ ] **B030:** Normalize `CapturedError.metadata_json` sanitization through the shared redactor before `errors.db` insert.
- [ ] **B031:** Synchronize DOM `data-secret`/`type="password"` masking across `NotificationErrorsPanel` and `bug_telemetry_events`.
- [ ] **B032:** Reject clipboard/markdown copy containing raw `ghp_`, `Authorization:`, or PEM private key blocks.
- [ ] **B033:** Add unit tests asserting zero leaked secrets in `notification-rules.db` and `category-*.db`.
- [ ] **B034:** Add unit tests asserting zero leaked secrets in `bug_records`, `steps.db`, and `AI_BUG_REPORT.md`.
- [ ] **B035:** Add unit tests asserting masked email format in Desktop and Telegram payloads.
- [ ] **B036:** Verify HTML presentation report (`report.html`) escapes `<script>` and strips credential params.
- [ ] **B037:** Verify ZIP export `state/redacted_snapshot.json` passes secret scanner gate cleanly.
- [ ] **B038:** Verify CLI `--json` envelopes (`agm notifications` and `agm bug`) pass secret scanner gate.
- [ ] **B039:** Add CI static check scanning exported sample artifacts for `ghp_`, `Bearer `, and `sk-`.
- [ ] **B040:** Verify zero unredacted secrets across all shared Notification + Bug Recording persistence stores (`B021`–`B040` gate).

### Wave 13 (`B041`–`B060`): Dual-Transport & Unified Envelope Parity

- [ ] **B041:** Map every `BACKEND_COMMAND_MAP` key for Notifications (`list_notifications`, `list_notification_categories`, `record_notification`, `mark_notifications_read`, `dismiss_notification`, `clear_notifications`, `list_notification_rules`, `update_notification_rule`).
- [ ] **B042:** Map corresponding Axum REST endpoints (`/api/notifications`, `/api/notifications/categories`, `/api/notifications/read`, `/api/notifications/dismiss`, `/api/notifications/clear`, `/api/notifications/rules`).
- [ ] **B043:** Align Tauri invoke error shape (`AppError`) with Axum HTTP error JSON `{ status, error: { code, message } }`.
- [ ] **B044:** Enforce `resp.status >= 200 && resp.status < 300` check on every TypeScript HTTP adapter call instead of hardcoding `=== 200`.
- [ ] **B045:** Enforce dual-case serde/TypeScript field normalizers (`camelCase` and `snake_case`) across Notification DTOs.
- [ ] **B046:** Align Bug Recording `/api/v1/bugs*` endpoints and `BACKEND_COMMAND_MAP` keys with `agm bug` CLI verbs.
- [ ] **B047:** Standardize `CliEnvelope<T>` (`status`, `command`, `target`, `data`, `error`) across `agm notifications` and `agm bug`.
- [ ] **B048:** Wire `--json` flag parsing consistently regardless of flag position before or after positional arguments.
- [ ] **B049:** Wire `agm bug md --prompt smart` and `--mode lightweight` parity across Tauri, HTTP, and CLI.
- [ ] **B050:** Wire `agm notifications copy <id> --format markdown|plain_text|json|csv` identically across UI and CLI.
- [ ] **B051:** Verify `cli` exit `0` / `1` / `2` mapping in both Go/Python/PHP adapters and Rust `agm-shell`.
- [ ] **B052:** Add HTTP mock integration test covering all 8 notification endpoints (`200`, `201`, `204`, `400`, `404`).
- [ ] **B053:** Add HTTP mock integration test covering bug bundle CRUD, steps, errors, and ZIP export endpoints.
- [ ] **B054:** Verify Tauri IPC mode (`isTauri() === true`) routes via native invoke with zero HTTP fallback leak.
- [ ] **B055:** Verify Browser/Headless mode (`isTauri() === false`) routes via REST fetch cleanly.
- [ ] **B056:** Verify Go adapter structs deserialize both Rust snake_case DB rows and TS camelCase HTTP responses.
- [ ] **B057:** Verify Python adapter dataclasses/TypedDicts validate `NOTIF-18300..18310` and `BUG-18250..18260`.
- [ ] **B058:** Verify PHP adapter DTOs validate `NotificationCategoryType` and `NotificationSeverityType` enums cleanly.
- [ ] **B059:** Verify CLI JSON schema snapshot matches API documentation without drift.
- [ ] **B060:** Sign off 1:1 parity across UI, HTTP REST, Tauri IPC, and CLI envelopes (`B041`–`B060` gate).

### Wave 14 (`B061`–`B080`): Replay & Auto-IDE Diagnostic Bridge

- [ ] **B061:** Define unified `IdeDispatchRequest` payload accepting prompt text, trigger label, and optional bug `mediaPaths`.
- [ ] **B062:** Route `NotificationErrorsPanel` `Send to IDE`, `ErrorModal` `Send to IDE`, and Bug `Send to IDE` through one `dispatchToIde` service.
- [ ] **B063:** Generate canonical `Fix it logically with RCA properly` template header for escalated `ErrorModal` IDE payloads.
- [ ] **B064:** Attach `bugId`, `bugSeq`, and `stepNumber` metadata inside `NotificationEntry.metadata_json` when an error occurs during active recording.
- [ ] **B065:** Populate `action_route` on bug-linked notifications so clicking links opens `EventExplorerModal` on the exact step.
- [ ] **B066:** Preserve active turn media sovereignty: never leak conversation-wide images into single-error IDE dispatches.
- [ ] **B067:** Strip synthetic `<CONTEXT_SUMMARY>` and auto-attachment blocks before measuring IDE prompt bytes or queuing.
- [ ] **B068:** Implement `dispatchAutoSendErrorIfEligible` with strict `15_000ms` cooldown per UI process.
- [ ] **B069:** Maintain `EXCLUDED_AUTO_IDE_SOURCES` set blocking `error_panel_send_to_ide`, `notification_send_to_ide`, `kanban_send_to_ide`, and `auto_ide_dispatch`.
- [ ] **B070:** Implement `isRecentBugRecorderContext` suppression so Auto-IDE never triggers recursive bug-capture loops.
- [ ] **B071:** Record `trackWarning` (never silent catch) when clipboard fallback fails during manual or Auto-IDE dispatch.
- [ ] **B072:** Ensure ` agm bug md --latest` or `AI_BUG_REPORT.md` embeds cleanly into `Send to IDE` without double-escaping fences.
- [ ] **B073:** Add Playwright/Vitest test clicking Toast `Details` within `5000ms` of `captureError` to verify `ErrorModal` escalation.
- [ ] **B074:** Add unit test firing two errors `3000ms` apart with Auto-IDE enabled asserting second dispatch is suppressed until `15_000ms`.
- [ ] **B075:** Add unit test firing an error whose `source` is in `EXCLUDED_AUTO_IDE_SOURCES` asserting zero Auto-IDE dispatch.
- [ ] **B076:** Verify deep-link click in `NotificationDetailModal` opens `EventExplorerModal` focused on `stepNumber`.
- [ ] **B077:** Verify `Send to IDE` works identically across Windows, macOS, and headless/SSH fallback clipboard mode.
- [ ] **B078:** Verify bug screenshots referenced in `Send to IDE` flush to disk (`flushPendingScreenshotWrites`) before dispatch.
- [ ] **B079:** Verify failed IDE dispatch emits `NOTIF-18309` / `BUG-18260` loudly with actionable UI toast.
- [ ] **B080:** Sign off Replay & Auto-IDE bridge with zero feedback loops verified (`B061`–`B080` gate).

### Wave 15 (`B081`–`B100`): Telemetry & Latency Observability

- [ ] **B081:** Record `DispatchLatencyMs` (`evalStartMs` -> channel completion) on every `NotificationEntry`.
- [ ] **B082:** Record `EvalElapsedMs` and `RenderElapsedMs` on every `NotificationRuleTimingAudit` row.
- [ ] **B083:** Store step `duration_ms` in `bug_telemetry_events` and summarize slow steps (`>= 1000ms`) in `AI_BUG_REPORT.md`.
- [ ] **B084:** Aggregate per-category average `dispatchLatencyMs` and `unreadCount` into `CategorySummaryStat`.
- [ ] **B085:** Display real-time notification summary counts in `NotificationsModalHeader` and navbar `NotificationCenterBadge`.
- [ ] **B086:** Enforce SQLite `busy_timeout = 5000` across `notification-rules.db`, all 8 `category-*.db`, and `steps.db`.
- [ ] **B087:** Measure write transaction duration around `record_notification` and emit `Warning` diagnostic if wait approaches `4000ms`.
- [ ] **B088:** Map SQLite `SQLITE_BUSY` / lock contention errors consistently to `NOTIF-18302` (`Retryable: true`).
- [ ] **B089:** Add coalescing latency check ensuring burst `repeatCount` bumps stay under `15ms` P95 in-memory.
- [ ] **B090:** Track screenshot rasterization duration (`captureMs`) in `bug_telemetry_events` for `<foreignObject>` vs canvas fallback.
- [ ] **B091:** Log `Screenshot Fallback Triggered` warning when Step 10 canvas fallback replaces tainted `<foreignObject>`.
- [ ] **B092:** Expose latency metrics in `agm notifications show --json` and `agm bug show --json`.
- [ ] **B093:** Verify high-volume burst benchmark (50 rapid notifications) coalesces cleanly without UI frame drop (`> 16ms` blocked).
- [ ] **B094:** Verify concurrent `notification_db` + `bug_saver` writes complete without SQLite database locked errors.
- [ ] **B095:** Verify `CategorySummaryStat` stays mathematically exact after `insert`, `mark_read`, `dismiss`, and `prune(50)`.
- [ ] **B096:** Verify `NotificationRuleTimingAudit` captures `Allowed`, `Coalesced`, `SuppressedCooldown`, `SuppressedDisabled`, `ChannelFiltered`.
- [ ] **B097:** Verify latency badges in UI truncate cleanly on mobile/narrow modal widths without wrapping pill layout.
- [ ] **B098:** Add unit tests verifying `evalElapsedMs >= 0` and `retention <= 50` enforcement after batch inserts.
- [ ] **B099:** Audit `errors.db` DevTools `/json` timeout suppression (`scan.rs:511` / `E9001`) against noise thresholds.
- [ ] **B100:** Sign off sub-50ms P95 notification dispatch and zero undetected SQLite contention (`B081`–`B100` gate).

### Wave 16 (`B101`–`B120`): Cross-Platform CLI & Shell Hygiene

- [ ] **B101:** Verify `.gitattributes` enforces LF (`\n`) across all Markdown specs, JSON schemas, TypeScript, Rust, Go, Python, and PHP files.
- [ ] **B102:** Verify generated `reproduce.sh` and `reproduce.ps1` files use LF (`\n`) without BOM or CRLF corruption.
- [ ] **B103:** Strip/relativize every Windows drive (`<drive>:/`) and Unix home (`/Users/...`, `/home/...`) path inside `AI_BUG_REPORT.md` and `manifest.json`.
- [ ] **B104:** Enforce repo-relative POSIX slash formatting (`02-spec/...`, `src/...`, `.logs/...`) in `source_context.json` and CLI `--json` `path` fields.
- [ ] **B105:** Implement OS-agnostic temp/data dir fallback (`$HOME` / `%USERPROFILE%` / workspace `.logs`) in both `agm bug` and `agm notifications`.
- [ ] **B106:** Verify `agm notifications clear` without `--id`/`--category`/`--all` exits `2` (`E1000`) in human and `--json` mode.
- [ ] **B107:** Verify `agm notifications show 999999 --category system` exits `1` (`NOTIF-18301`) cleanly.
- [ ] **B108:** Verify `agm bug md --latest --prompt smart --out <file>` exits `0` and writes clean repo-relative markdown links.
- [ ] **B109:** Verify `agm bug md --mode=lightweight` and `--mode presentation` alias parsing identically regardless of arg position.
- [ ] **B110:** Verify value flags (`--prompt`, `--mode`, `--out`, `--category`, `--severity`, `--limit`) consume values cleanly before positionals.
- [ ] **B111:** Verify CLI color output strips ANSI escape sequences cleanly when `--no-color` or `NO_COLOR=1` is set.
- [ ] **B112:** Verify `NO_COLOR=1` tabular output alignment in `agm notifications ls` and `agm bug ls` stays within 100 columns.
- [ ] **B113:** Test Windows PowerShell `Expand-Archive` command copied by ZIP exporter against generated `agm-bug-report-<id>.zip`.
- [ ] **B114:** Test POSIX `unzip` / `python -m zipfile -t` against generated `agm-bug-report-<id>.zip` for cross-platform compatibility.
- [ ] **B115:** Verify `agm bug verify --bundle manifest.json` exits `0` on valid archives and `18253` / `1` on tampered SHA-256 checksums.
- [ ] **B116:** Verify zero `.cmd` / `.bat` direct process spawning errors in Rust/Go CLI launchers (always shell-dispatched cleanly).
- [ ] **B117:** Verify caller IDE self-preservation check prevents CLI bug/notification cleanup from touching active caller IDE process.
- [ ] **B118:** Scan every newly generated spec, script, and fixture file for `CRLF` bytes (`\r\n`) asserting count `=== 0`.
- [ ] **B119:** Scan every newly generated artifact for absolute filesystem paths asserting count `=== 0`.
- [ ] **B120:** Sign off cross-platform CLI & hygiene compliance (`B101`–`B120` gate).

### Wave 17 (`B121`–`B140`): Accessibility & Keyboard Navigation Convergence

- [ ] **B121:** Bind `Escape` keydown listener on `NotificationsModal` (`z-[99999]`) closing modal when no top child dialog is open.
- [ ] **B122:** Bind capture-phase `Escape` (`e.stopPropagation()`) on `NotificationDetailModal` (`z-[100020]`) so `NotificationsModal` stays open beneath it.
- [ ] **B123:** Bind capture-phase `Escape` (`e.stopPropagation()`) on `ErrorModal` (`z-[999999]`) and `FullPreviewModal` Lightbox (`z-[100200]`).
- [ ] **B124:** Restore DOM focus onto `[data-step-row="${activeStepNumber}"]` via `requestAnimationFrame` when Lightbox closes (`BUG-18259` otherwise).
- [ ] **B125:** Support `ArrowUp` / `ArrowDown` keyboard step selection inside `EventTimelinePane` (`[data-step-row]`) and `BugReplayOverlay`.
- [ ] **B126:** Pause Toast countdown keyframes (`isDeckPaused`) on `onFocusCapture` and resume cleanly on `onBlurCapture`.
- [ ] **B127:** Add `role="alert"` (`aria-live="assertive"`) for `Error`/`Critical` toasts and `role="status"` (`aria-live="polite"`) for `Info`/`Success`/`Warning`.
- [ ] **B128:** Ensure every icon-only button (`Pause`, `Stop`, `Inspect`, `Copy`, `Close`, `Expand`) carries descriptive `aria-label` + dark-glass Tooltip.
- [ ] **B129:** Enforce `>= 4.5:1` WCAG AA text contrast across dark-glass surface (`#0c0d12` / `#101218`) AND light theme tokens.
- [ ] **B130:** Enforce `>= 4.5:1` badge contrast on all 8 notification category pills and 5 severity badges.
- [ ] **B131:** Eliminate white pill-in-pill `<select>` chrome in `NotificationsToolbar`, `NotificationDetailModal`, and `PreviousBugsFilterBar`.
- [ ] **B132:** Ensure segmented button groups (`ReplayTransportGroup`, `ReplayUtilityGroup`, header capsules) share contiguous outer borders (`divide-x`).
- [ ] **B133:** Verify `EventTimelinePane` fixed `w-1.5` divider supports double-click reset (`LEFT_WIDTH_DEFAULT = 320`) and `aria-orientation="vertical"`.
- [ ] **B134:** Verify visible `:focus-visible` cyan ring (`ring-cyan-400/80`) on navbar badges, modal close buttons, and segmented controls.
- [ ] **B135:** Verify `prefers-reduced-motion: reduce` disables toast spring transforms and suppresses WebAudio sound cues.
- [ ] **B136:** Verify Bug HUD drag clamping keeps entire floating pill inside `[0, innerWidth - pillWidth]` x `[0, innerHeight - pillHeight]` across viewport resize.
- [ ] **B137:** Verify `RecorderExportDropdown` (`computeExportMenuCoords`) flips downward when `rect.top < 340` so header buttons never clip off-screen.
- [ ] **B138:** Verify screen reader announcement of toast `+N more` stacked deck badge and live error queue count.
- [ ] **B139:** Run automated DOM accessibility checks on `NotificationsModal`, `NotificationDetailModal`, `PreviousBugsModal`, and `EventExplorerModal`.
- [ ] **B140:** Sign off keyboard navigation, focus restoration, and WCAG AA contrast (`B121`–`B140` gate).

### Wave 18 (`B141`–`B160`): Multi-Channel Fleet & Headless Resilience

- [ ] **B141:** Verify `DesktopOs` dispatcher returns `"headless_no_app_handle"` cleanly in CLI/CI without panicking or error modals.
- [ ] **B142:** Verify `DesktopOs` runtime handle failures emit `NOTIF-18305` via `record_ignored_with_vars` with `// Justification:`.
- [ ] **B143:** Verify `Telegram` fanout iterates all `allowed_chat_ids`, isolates single-chat HTTP failures (`NOTIF-18306`), and still delivers remaining chats.
- [ ] **B144:** Verify `Telegram` switch-failure alerts enforce `60s` per-target deduplication window.
- [ ] **B145:** Verify `email_accounts` + `email_credentials` + `email_notification_settings` + `notify_recipients` SQLite vault initializes in `WAL` mode.
- [ ] **B146:** Verify `dispatch_email_with_failover` tries `is_default DESC, id ASC` accounts in order until SMTP delivery succeeds or emits `NOTIF-18307`.
- [ ] **B147:** Verify raw SMTP client selects implicit TLS (`465`) vs STARTTLS (`587`) and enforces `10s` TCP connect/read/write timeout.
- [ ] **B148:** Verify `build_mime_message` switches cleanly between `[JSON]` plain-text Base64 sync and `multipart/alternative` HTML+Text cards.
- [ ] **B149:** Verify `sendBugSessionByEmail` opens encoded `mailto:` URL (capped `1800` chars) AND copies full V6 prompt template to clipboard.
- [ ] **B150:** Verify `agm notifications broadcast` delegates fleet `[JSON]` email sync with `In-Reply-To`/`References` thread continuity.
- [ ] **B151:** Verify `Sound` channel skips cleanly when headless, muted, or `prefers-reduced-motion: reduce`, and logs `NOTIF-18308` on codec failure.
- [ ] **B152:** Verify Bug Recorder offline resilience (`IndexedDB` / `localStorage`) queues screenshots/steps cleanly when backend IPC is unavailable.
- [ ] **B153:** Verify Supabase optional cloud sync enforces `450 MB` quota and `14-day` FIFO expiry purge prior to upload.
- [ ] **B154:** Verify Bug Recorder headless CLI (`agm bug report`) works with zero display server (`DISPLAY` unset).
- [ ] **B155:** Verify Notifications headless CLI (`agm notifications record/ls/rules/clear`) works with zero Tauri window handle.
- [ ] **B156:** Verify `agm notifications rules <key> --enabled false` immediately suppresses subsequent rule dispatches across channels.
- [ ] **B157:** Verify email HTML template preserves copy-friendly dark monospace code pills without broken styling across light/dark webmail clients.
- [ ] **B158:** Verify multi-node Subject header tags `[vX.Y.Z | <MachineName> | <PrimaryIP>]` render cleanly without double brackets or raw PII.
- [ ] **B159:** Run fault-injection test disabling primary SMTP account and confirming failover to secondary active mailbox succeeds.
- [ ] **B160:** Sign off multi-channel resilience and headless fleet operation (`B141`–`B160` gate).

### Wave 19 (`B161`–`B180`): Polyglot Code Guideline Compliance Audit

- [ ] **B161:** Audit all TypeScript files in `src/components/notifications/` and `src/components/recorder/` for `is*`/`has*` positive boolean naming.
- [ ] **B162:** Audit all Rust modules (`notification_db`, `notification_hub`, `email_sender`, `audit`, `agm-shell`) for positive boolean naming.
- [ ] **B163:** Audit all Go/Python/PHP reference adapters in `005` for positive booleans and banned prefix elimination (`can*`/`should*`).
- [ ] **B164:** Audit all touched files for zero nested `if` blocks by flattening with early guard returns (`if (!ok) return;`).
- [ ] **B165:** Audit all helper functions in `fullPageCaptureDom.ts`, `zip-builder.ts`, `errorPanelHelpers.ts`, and `bug_cmds_ext.rs` against the `<= 15`-line function cap.
- [ ] **B166:** Audit every TS `catch` block and `.catch(...)` handler asserting zero bare swallower blocks (`trackWarning` or `captureError` required).
- [ ] **B167:** Audit every Rust `Result` / `let _` / `.ok()` asserting propagation via `?` or `record_ignored*` + `// Justification:`.
- [ ] **B168:** Verify all enums (`NotificationCategoryType`, `NotificationSeverityType`, `NotificationCopyFormatType`, `ScreenshotVariantType`) end with `Type` suffix.
- [ ] **B169:** Verify zero raw string status literals where typed enums exist across Toast, Notification Center, and Bug Replay modules.
- [ ] **B170:** Verify single-source-of-truth extraction: no duplicated focus-activation or `Send to IDE` blocks across modals or panels.
- [ ] **B171:** Verify all SQL queries live inside dedicated repository/DB modules (`notification_db/`, `email_vault_db/`, `error_db/`, `audit/`).
- [ ] **B172:** Verify `007-notification-error-codes.json` passes `error-codes-index.schema.json` and zero collisions in `detect-collisions.mjs`.
- [ ] **B173:** Verify `04-bug-recording` and `05-notifications` pass all Markdown heading (`MD-H001`), cross-link, and filename sequence linters with `0` errors.
- [ ] **B174:** Verify `cargo fmt -- --check` passes across `src-tauri` workspace cleanly.
- [ ] **B175:** Verify `tsc --noEmit` and `npm run build` pass with zero unused imports or implicit `any`.
- [ ] **B176:** Verify SonarQube static analyzer reports `0` issues on notification and recorder source files.
- [ ] **B177:** Verify zero unapproved inline `python -c` scripts or raw grep invocations in repo automation scripts.
- [ ] **B178:** Verify all spec diagrams, tables, and checklists reflect exact implemented symbol names and file paths.
- [ ] **B179:** Re-run full spec completeness audit asserting `100%` Blind-AI readiness score with zero partial/compressed gaps.
- [ ] **B180:** Sign off polyglot coding guideline compliance audit (`B161`–`B180` gate).

### Wave 20 (`B181`–`B200`): End-to-End Verification & Acceptance Sign-off

- [ ] **B181:** Execute E2E test confirming Notification burst coalescing increments `repeatCount` and re-seeds `refreshSeq`.
- [ ] **B182:** Execute E2E test confirming rightward pointer swipe `>= 72px` dismisses Toast smoothly (`< 72px` snaps back).
- [ ] **B183:** Execute E2E test confirming hovering Toast deck expands spacing (`gap-1.5`), dims siblings (`opacity-85`), and pauses timers.
- [ ] **B184:** Execute E2E test confirming Toast `Details` within `5000ms` escalates directly to `ErrorModal` (`z-[999999]`).
- [ ] **B185:** Execute E2E test confirming `Send to IDE` from Toast/ErrorPanel/ErrorModal/PreviousBugs routes through unified `dispatchToIde`.
- [ ] **B186:** Execute E2E test confirming `Auto IDE` honors `15_000ms` cooldown and skips `EXCLUDED_AUTO_IDE_SOURCES`.
- [ ] **B187:** Execute E2E test confirming `clearAllNotificationsAndErrors` purges notification & error queues while leaving `bugs.db` intact.
- [ ] **B188:** Execute E2E test confirming Bug Recorder HUD clamps inside viewport across resize and dropdown flips cleanly near top.
- [ ] **B189:** Execute E2E test confirming Full-Page `<foreignObject>` capture + canvas fallback handles tainted stylesheets without throwing.
- [ ] **B190:** Execute E2E test confirming Event Explorer `FullPreviewModal` close restores focus to `[data-step-row="${activeStepNumber}"]`.
- [ ] **B191:** Execute E2E test confirming `PreviousBugsModal` closes cleanly on `Escape` and backdrop click without closing underlying views.
- [ ] **B192:** Execute E2E test confirming `BugReplayOverlay` triggers 3000ms Missing-Element Fallback (`Skip Step` / `Abort Replay`) when target is absent.
- [ ] **B193:** Execute E2E test confirming `exportSessionToZip` builds valid CRC32 PKZIP 2.0 archive + SHA-256 `manifest.json` (`schemaVersion: "2.0"`).
- [ ] **B194:** Execute E2E test confirming Presentation Smart Fix (`agm bug md --prompt smart` + `report.html`) outputs `file:line`, `methodName`, and `xpath`.
- [ ] **B195:** Execute E2E test confirming `agm bug report` + `diff` + `logs` + `urls` + `export` + `import` + `verify` exit codes (`0`, `1`, `2`).
- [ ] **B196:** Execute E2E test confirming `agm notifications ls|categories|show|copy|clear|record|rules|broadcast` `--json` parity.
- [ ] **B197:** Execute Rust/SQLite test suite verifying WAL mode, foreign keys, cooldown FSM transitions, and retention `50` pruning across 9 DBs.
- [ ] **B198:** Verify all `AC-NOTIF-001` through `AC-NOTIF-010` assertions record fresh pass evidence on current `HEAD`.
- [ ] **B199:** Verify all `AC-BUG-001` through `AC-BUG-007` assertions and `NOTIF-18300..18310` / `BUG-18250..18260` gates pass `100%`.
- [ ] **B200:** Final sign-off: Blind-AI 100-point rubric `>= 95/100` (100% completeness achieved), zero Critical Fail Conditions, clean commit & push ready.

---

## 4. Verification Assertions (`AC-NOTIF-001` – `AC-NOTIF-010`)

| ID | Criterion | Given / When / Then Verification Contract |
| :--- | :--- | :--- |
| **AC-NOTIF-001** | **Dark-Glass Tokens & Contrast** | **Given** `ui-tokens.css` & `notificationTokens.ts` **When** rendered in light and dark themes **Then** `#0c0d12`, `#101218`, `#121214/[0.98]`, `#19191d`, `#1e2430`, 5 severities, and 8 category pills satisfy WCAG AA/AAA (`>= 4.5:1`) with zero `richColors` or white pill-in-pill `<select>` elements. |
| **AC-NOTIF-002** | **Stacked Toast Deck Physics** | **Given** 5 active toasts **When** rendered collapsed and then hovered **Then** `MAX_VISIBLE_TOASTS = 3` shows `-space-y-12` (`scale-100`/`0.985`/`0.97`) collapsed, `gap-1.5` + `isDeckPaused` expanded, hovered card `scale-[1.01] z-40 ring-1 ring-white/25`, sibling `opacity-85`, and top capsule `+2 more`. |
| **AC-NOTIF-003** | **Pointer Swipe & Keyframe Timer** | **Given** a rendered `Toast` card **When** dragged rightward `>= 72px` via `pointerdown`->`pointermove`->`pointerup` **Then** it dismisses smoothly; countdown bar uses `@keyframes agm-toast-countdown` keyed by `refreshSeq` and pauses on hover/focus. |
| **AC-NOTIF-004** | **Coalescing & Title Parsing** | **Given** repeated identical notifications or colon/dash titles (`<= 48` chars) **When** processed **Then** bursts coalesce via `repeatCount` + `refreshSeq`, URLs (`https://`) never split on `: `, and accessibility roles emit `alert`/`status` properly. |
| **AC-NOTIF-005** | **8-Category Split-DB & WAL** | **Given** `init_notification_dbs()` in an isolated dir **When** inspected with `sqlite3` **Then** `notification-rules.db` and all 8 `category-*.db` files exist in `WAL` mode with `NotificationEntry`, `CategorySummaryStat`, `NotificationRule`, and `NotificationRuleTimingAudit`. |
| **AC-NOTIF-006** | **Classifier, Cooldown & Retention** | **Given** untyped notifications and a rule with `cooldownSeconds > 0` **When** evaluated **Then** the regex ladder routes categories deterministically, suppresses/audits cooldown hits (`Allowed`/`Coalesced`/`SuppressedCooldown`/`SuppressedDisabled`/`ChannelFiltered`), and prunes per-category DBs to retention `50`. |
| **AC-NOTIF-007** | **Notification Center & Detail Modals** | **Given** navbar capsule `[Debug] \| [NotificationCenterBadge] \| [ErrorQueueBadge]` **When** clicked **Then** `NotificationsModal` (`z-[99999]`, `Feed`/`Errors`/`Rules`) and `NotificationDetailModal` (`z-[100020]`) open with isolated `Escape` handling and zero pill-in-pill defects. |
| **AC-NOTIF-008** | **5000ms Escalation & Auto-IDE** | **Given** a toast within `5000ms` of `captureError` and `Auto IDE` enabled **When** `Details` is clicked or errors fire **Then** `Details` opens `ErrorModal` (`z-[999999]`, 4 tabs), `Auto IDE` enforces `15_000ms` cooldown + loop exclusions, and `clearAllNotificationsAndErrors` purges both stores. |
| **AC-NOTIF-009** | **No Silent Errors & Error Codes** | **Given** fallible notification operations across TS/Rust/Go/Python/PHP **When** failures occur **Then** TS calls `trackWarning`/`captureError`, Rust calls `record_ignored*` + `// Justification:` or returns `AppError`, and codes map to `NOTIF-18300..18310`. |
| **AC-NOTIF-010** | **Cross-Stack & CLI Parity** | **Given** CLI `agm notifications ls\|categories\|rules\|clear` and HTTP `/api/notifications*` **When** executed with `--json` **Then** CLI returns valid JSON envelopes with exit `0` (or `2` on bare `clear`) matching UI state 1:1. |

### Verification Commands

Run the notification JSON check, SQLite WAL smoke check, and targeted app integration suites:

```bash
node -e "const d=require('./02-spec/03-error-manage/05-notifications/007-notification-error-codes.json'); if(d.Stats.TotalCodes!==11 || d.Categories.reduce((s,c)=>s+c.Codes.length,0)!==11) process.exit(1);"
sqlite3 :memory: "PRAGMA foreign_keys = ON; SELECT 1;"
npm run test -- toastNotification notificationsModal notificationsStoreAndService errorIdeAndClear656
cd src-tauri && cargo test notification_db && cargo test notification_hub
```

---

## 5. Blind-AI 100-Point Implementation Scoring Rubric

| Scoring Dimension | Max Pts | Pass Requirement |
| :--- | :---: | :--- |
| **1. Dark-Glass Tokens, Contrast & Pill Hygiene (`001`)** | `15` | Exact `--ui-*` tokens (`#0c0d12`, `#101218`, `#121214/[0.98]`, `#19191d`, `#1e2430`), 5 severities, 8 categories, WCAG AA/AAA, borderless inline `<select>`. |
| **2. Stacked Toast Deck, Swipe & Keyframes (`002`)** | `20` | `MAX_VISIBLE_TOASTS = 3`, `-space-y-12` / `gap-1.5`, hover highlight + `opacity-85` dimming, `onPointerDown`+`onPointerMove`+`onPointerUp` 72px swipe, `@keyframes agm-toast-countdown`, `repeatCount`/`refreshSeq`, `parseToastContent`. |
| **3. Split-DB Schema, Classification & FSM (`003`)** | `20` | All 9 SQLite DBs in WAL mode, PascalCase `{TableName}Id` DDL, 8-category regex ladder, 6 channel toggles, 5-outcome FSM, retention limit `50`. |
| **4. Notification Center, ErrorModal & Auto-IDE (`004`)** | `20` | Navbar capsule, `NotificationsModal` (`99999`), `NotificationDetailModal` (`100020`), `5000ms` escalation to `ErrorModal` (`999999`), `15_000ms` Auto-IDE + exclusions, `clearAllNotificationsAndErrors`, `trackWarning`/`record_ignored`. |
| **5. Cross-Stack Adapters, Channels, CLI & Codes (`005`–`007`)** | `15` | TS/Go/Python/PHP adapters, Desktop/Telegram/Email/Sound contracts, `agm notifications` CLI parity, `NOTIF-18300..18310`. |
| **6. Verification & Guideline Hygiene (`006`)** | `10` | `AC-NOTIF-001`–`010` passing test evidence, LF line endings, repo-relative paths, positive booleans, early returns. |
| **Total** | **`100`** | **Passing Gate: `>= 95 / 100` with ZERO Critical Fail Conditions** |

### Critical Fail Conditions (Immediate Reject Regardless of Score)

1. **Missing Pointer Swipe / Keyframes:** Omitting `onPointerDown`, `onPointerMove`, or `@keyframes agm-toast-countdown` from the Toast deck implementation.
2. **Contrast / Pill-in-Pill Defect:** Enabling `richColors={true}`, rendering white-on-light text, or rendering bordered white native `<select>` boxes inside dark capsules.
3. **Silent Error Swallowing:** Empty `catch {}`, bare `.catch(() => {})`, or discarding DB/channel `Result`s without `trackWarning`, `captureError`, or `record_ignored` + `// Justification:`.
4. **Missing Escalation / Feedback Loop:** Bypassing `5000ms` `ErrorModal` escalation on `Details`, or dispatching `Auto IDE` without `15_000ms` cooldown and excluded-source loop guards.
5. **Hygiene Violations:** CRLF line endings (`\r\n`) or absolute OS filesystem paths / `file:` URIs inside specs, logs, or exported reports.

---

## 6. Checklist

- [ ] Execute Part A (`N001`–`N200`) for standalone notification adoption.
- [ ] Execute Part B (`B001`–`B200`) when pairing with `04-bug-recording/`.
- [ ] Verify all 10 acceptance gates (`AC-NOTIF-001`–`010`) with deterministic assertions.
- [ ] Pass the 100-point Blind-AI scoring gate (`>= 95/100`) with zero critical fail conditions.

---

## Acceptance Criteria

- **Given** a Blind-AI executing waves 1–10 (`N001`–`N200`), **When** all 200 standalone steps complete, **Then** every file, DDL table, toast animation, modal z-index, CLI subcommand, and error code (`NOTIF-18300..18310`) passes `AC-NOTIF-001` through `AC-NOTIF-010`.
- **Given** an integrated deployment running both `05-notifications/` and `04-bug-recording/`, **When** Waves 11–20 (`B001`–`B200`) complete, **Then** all 400 steps pass with zero UI overlap, zero SQLite lock contention, and zero self-recording feedback loops.
