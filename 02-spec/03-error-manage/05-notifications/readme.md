# Notification System Specification (`02-spec/03-error-manage/05-notifications/`)

**Version:** 4.0.0
**Updated:** 2026-11-29
**Status:** Active
**Confidence:** Production-Ready
**Ambiguity:** None
**Scope:** Standalone dark-glass notification system — CSS tokens, stacked toast deck physics, 8-category Split-DB & rules engine, Notification Center + `ErrorModal` escalation, cross-stack adapters, CLI parity, and 400-step Blind-AI roadmap.

---

## 1. Architecture Overview & Standalone Adoption

### 1.1 NON-NEGOTIABLE NOTIFICATION RULES & BENCHMARK CHECKLIST (100% OR FAIL)

- **Self-Contained Architecture:** This folder (`05-notifications/`) MUST remain deployable completely standalone without `04-bug-recording/` (optional integration happens strictly in Wave 11–20 of `006`).
- **Dark-Glass Contrast & Zero Pill-in-Pill Defects:** Preserve exact hex tokens (`#0c0d12`, `#101218`, `#121214/[0.98]`, `#19191d`, `#1e2430`), disable `richColors`, and style every inline `<select>` inside dark capsules with `bg-transparent border-0 focus:ring-0 focus:outline-none`.
- **Toast Deck Physics & Swipe:** `MAX_VISIBLE_TOASTS = 3`, `-space-y-12` collapsed, `gap-1.5` expanded on hover (`isDeckPaused`), `>= 72px` rightward pointer swipe dismiss (`onPointerDown` + `onPointerMove` + `onPointerUp`), and CSS `@keyframes agm-toast-countdown` re-seeded by `refreshSeq`.
- **Split-DB & Suppression Discipline:** All 9 SQLite DBs (`notification-rules.db` + 8 `category-*.db`) MUST run in `WAL` mode with `PRAGMA foreign_keys = ON`, retention `50` per category, `5000ms` ErrorModal escalation, and `15_000ms` Auto-IDE cooldown + loop exclusions (`notificationsModal` / `errorModal` / `auto_ide_dispatch`).
- **End-to-End Email & Multi-Channel Sending:** Full `email-vault` DDL, `is_default`-sorted SMTP failover (implicit TLS port 465 vs STARTTLS port 587, `10s` TCP timeout), and `[JSON]` vs rich HTML MIME contracts MUST be documented completely in `005 §3.1`.
- **No Silent Errors & Registry Parity:** TS calls `trackWarning`/`captureError`; Rust returns `AppError` or calls `record_ignored*` + `// Justification:`; all error codes `18300..18310` live in schema-compliant `007-notification-error-codes.json` and `03-error-code-registry/error-codes-master.json`.
- **CLI Cookbook & Granular 400 Steps:** Every `agm notifications` command MUST include worked sample table + `--json` `CliEnvelope` + typed error output (`005 §4.1`), and `006` MUST enumerate all 400 steps (`N001`–`N200`, `B001`–`B200`) individually with zero compressed buckets.

This specification folder defines the **complete, self-contained Notification & Rule Engine subsystem**. Any web, desktop, or CLI application (TypeScript/React, Go, Python, PHP/HTML, Rust/Tauri) can adopt `05-notifications/` **standalone WITHOUT requiring the `04-bug-recording/` subsystem**.

```mermaid
flowchart LR
    P["Producers (UI / Go / Python / PHP / CLI)"] --> C["Classifier (Explicit or Regex Ladder)"]
    C --> R["Rule Evaluator (notifications/notification-rules.db)"]
    R -->|"Allowed / Coalesced"| S["8-Category Split-DB (notifications/category-*.db)"]
    R -->|"SuppressedCooldown / SuppressedDisabled"| A["Timing Audit (NotificationRuleTimingAudit)"]
    S --> E["Event Bus (app://notification-recorded)"]
    E --> T["Stacked Toast Deck (MAX_VISIBLE_TOASTS = 3)"]
    E --> M["NotificationsModal (Feed / Errors / Rules)"]
    R -->|"Channel Toggles"| D["Multi-Channel Fanout (Desktop / Telegram / Email / Sound)"]
    T -->|"Details <= 5000ms"| ERR["ErrorModal (Optional Bridge, z-[999999])"]
    T -->|"Details > 5000ms"| DET["NotificationDetailModal (z-[100020])"]
```

### Standalone vs. Optional Bridges

1. **Zero Bug-Recorder Coupling:** `notification-rules.db` and the 8 `category-*.db` files live strictly under `<data_dir>/notifications/` and never read from `.logs/recorded-bugs/bugs.db`.
2. **Optional `ErrorModal` Escalation:** When an application mounts `useErrorStore` and `ErrorModal`, toast `Details` clicks within the `5000ms` recent-error window escalate to `ErrorModal`. If `useErrorStore` is absent in a standalone deployment, `Details` opens `NotificationDetailModal` cleanly without error.
3. **Optional Bug Recording Bridge:** When `04-bug-recording/` is also installed, `NotificationDeck` and `NotificationsModal` remain decoupled from bug recording capture loops (or stamp `data-audit-ignore="true"` when needed so transient toast clicks do not pollute bug steps).
4. **No Silent Errors Invariant:** Every fallible persistence, IPC, or channel operation routes failures through `captureError` / `trackWarning` (TypeScript), `*appfault.AppError` / `NOTIF-18300..18310` (Go/Rust), or explicit typed exceptions (Python/PHP).

---

## 2. Internal Navigation

| # | Document | Title | Description |
| :--- | :--- | :--- | :--- |
| `00` | [readme.md](./readme.md) | Master Entrypoint | Metadata, standalone adoption architecture, navigation index, and Master Checklist. |
| `001` | [001-notification-color-tokens-and-contrast.md](./001-notification-color-tokens-and-contrast.md) | Color Tokens & Contrast | Dark-glass `--ui-*` tokens (`#0c0d12`, `#101218`, `#121214/[0.98]`, `#19191d`, `#1e2430`), 5 severities, 8 category pills, WCAG AA/AAA contrast, light/dark parity, pill-in-pill elimination. |
| `002` | [002-stacked-toast-deck-and-hover-behavior.md](./002-stacked-toast-deck-and-hover-behavior.md) | Stacked Toast Deck & Hover Behavior | Bug-free TypeScript & CSS reference (`onPointerDown`/`onPointerMove`/`@keyframes agm-toast-countdown`), `MAX_VISIBLE_TOASTS = 3`, `-space-y-12`/`gap-1.5`, hover highlight & `opacity-85` dimming, `72px` swipe, coalescing, top capsule, colon/dash parsing, a11y. |
| `003` | [003-notification-tree-split-db-and-rules.md](./003-notification-tree-split-db-and-rules.md) | Notification Tree Split-DB & Rules | 8 `category-*.db` files + `notification-rules.db` full SQLite DDL, WAL/PRAGMAs, classification ladder, 6 channel toggles, cooldown/coalescing FSM, retention limit (50). |
| `004` | [004-notification-center-and-error-modal-integration.md](./004-notification-center-and-error-modal-integration.md) | Notification Center & Error Modal Integration | Navbar capsule, `NotificationsModal` (`z-[99999]`), `NotificationDetailModal` (`z-[100020]`), `5000ms` escalation to `ErrorModal` (`z-[999999]`), `Auto IDE` (`15_000ms`), `clearAllNotificationsAndErrors`, `trackWarning`/`record_ignored`. |
| `005` | [005-cross-stack-notification-adapters-and-cli.md](./005-cross-stack-notification-adapters-and-cli.md) | Cross-Stack Adapters & CLI | Concrete TypeScript/React, Go, Python, and PHP/HTML adapters, Desktop/Telegram/Email/Sound contracts, and full `agm notifications` CLI parity (`ls`, `categories`, `rules`, `clear`, `show`, `copy`, `record`). |
| `006` | [006-blind-ai-400-step-notification-roadmap.md](./006-blind-ai-400-step-notification-roadmap.md) | Blind-AI 400-Step Roadmap | Granular `N001`–`N200` standalone steps + `B001`–`B200` paired Bug Recording integration steps (400 total), `AC-NOTIF-001`–`010` assertions, and 100-point Blind-AI scoring gate. |
| `007` | [007-notification-error-codes.json](./007-notification-error-codes.json) | Registered Notification Error Codes | Canonical `NOTIF-18300` through `NOTIF-18310` machine-readable JSON registry. |

### Cross-References

- Concise Architecture Bridge: [../02-error-architecture/04-notification-colors.md](../02-error-architecture/04-notification-colors.md)
- Error Modal Architecture: [../02-error-architecture/04-error-modal/readme.md](../02-error-architecture/04-error-modal/readme.md)
- Error Code Master Registry: [../03-error-code-registry/02-registry.md](../03-error-code-registry/02-registry.md)
- Paired Bug Recording Spec (Optional): [../04-bug-recording/readme.md](../04-bug-recording/readme.md)

---

## 3. Master Checklist

- [ ] **Tokens & Contrast (`001`):** Bind all toast and modal surfaces to `--ui-*` tokens (`#0c0d12`, `#101218`, `#121214/[0.98]`, hover `#19191d`, `border-[#1e2430]`), 5 severity tiers, and 8 category pill tokens with WCAG AA/AAA compliance.
- [ ] **Pill-in-Pill & Theme Parity (`001`):** Remove `richColors`, pair dark-glass surfaces with light foregrounds, and style inline `<select>` elements inside segmented capsules with `bg-transparent border-0 focus:ring-0 focus:outline-none`.
- [ ] **Stacked Toast Deck (`002`):** Implement `MAX_VISIBLE_TOASTS = 3`, collapsed `-space-y-12` (`scale-100`/`0.985`/`0.97`), expanded `gap-1.5` + `isDeckPaused`, individual card hover `scale-[1.01] z-40 ring-1 ring-white/25` + `opacity-85` sibling dimming.
- [ ] **Pointer Swipe & Keyframe Timer (`002`):** Wire `onPointerDown`, `onPointerMove`, `onPointerUp`, and `onPointerCancel` for `72px` rightward swipe-to-dismiss, and `@keyframes agm-toast-countdown` with `key={refreshSeq}` and `repeatCount` coalescing.
- [ ] **Title Parsing & Accessibility (`002`):** Implement `parseToastContent` (`MAX_SPLIT_TITLE_LEN = 48`), top capsule (`All Notifications`, `+N more`, `Clear`), and `role="alert"` / `role="status"`.
- [ ] **Split-DB & Rules Engine (`003`):** Provision `notification-rules.db` and all 8 `category-*.db` SQLite databases with WAL mode (`busy_timeout = 5000`), PascalCase DDL, regex/token classification ladder, 6 channel toggles, 5-outcome FSM, and retention limit (`50`).
- [ ] **Notification Center & Error Escalation (`004`):** Mount navbar `[Debug] | [NotificationCenterBadge] | [ErrorQueueBadge]`, `NotificationsModal` (`z-[99999]`), `NotificationDetailModal` (`z-[100020]`), `5000ms` escalation to `ErrorModal` (`z-[999999]`), `Auto IDE` (`15_000ms`), `clearAllNotificationsAndErrors`, and `trackWarning`/`record_ignored`.
- [ ] **Cross-Stack Adapters & CLI (`005`):** Implement TypeScript/React, Go, Python, and PHP/HTML adapters, Desktop/Telegram/Email/Sound dispatchers, and full `agm notifications` CLI commands (`ls`, `categories`, `rules`, `clear`, `show`, `copy`, `record`).
- [ ] **Verification & Error Codes (`006`–`007`):** Register `NOTIF-18300`–`18310`, verify `AC-NOTIF-001` through `AC-NOTIF-010`, and score `>= 95/100` on the Blind-AI gate.

---

## Acceptance Criteria

- **Given** a fresh repository adopting only `02-spec/03-error-manage/05-notifications/`, **When** an autonomous agent follows documents `001`–`007` in sequence without loading `04-bug-recording/`, **Then** the agent builds a working standalone notification stack with zero missing schemas, tokens, or error codes.
- **Given** all links inside `05-notifications/readme.md`, **When** verified with relative path checks, **Then** all links resolve to valid repo-relative targets (`001`–`007`, `../02-error-architecture/`, `../04-bug-recording/`) with zero absolute filesystem paths and zero CRLF line endings.
