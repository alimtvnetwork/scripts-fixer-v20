# AI Merge Hunk Packet: `04-notification-colors.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ # Notification System, Color Themes & Error Integration Summary
+ > **Version:** 4.0.0
+ > **Updated:** 2026-11-29
+ > **Status:** Active (Canonical Entrypoint Moved to `05-notifications/`)
+ > **Canonical Specification:** [../05-notifications/readme.md](../05-notifications/readme.md)
+ ## 1. Canonical Specification Links (`05-notifications/`)
+ The complete, standalone Notification Subsystem specification now lives under [../05-notifications/readme.md](../05-notifications/readme.md) (adoptable **without requiring `04-bug-recording/`**). Use the authoritative documents below:
+ | Module | Document | Summary |
+ | :--- | :--- | :--- |
+ | **Entrypoint** | [../05-notifications/readme.md](../05-notifications/readme.md) | Architecture overview, standalone adoption boundaries, and Master Checklist. |
+ | **001** | [../05-notifications/001-notification-color-tokens-and-contrast.md](../05-notifications/001-notification-color-tokens-and-contrast.md) | Dark-glass `--ui-*` tokens (`#0c0d12`, `#101218`, `#121214/[0.98]`, hover `#19191d`, `border-[#1e2430]`), 5 severities, 8 category badge palettes, WCAG AA/AAA contrast, light/dark parity, pill-in-pill elimination. |
+ | **002** | [../05-notifications/002-stacked-toast-deck-and-hover-behavior.md](../05-notifications/002-stacked-toast-deck-and-hover-behavior.md) | Bug-free TypeScript/CSS reference (`onPointerDown`/`onPointerMove`/`@keyframes agm-toast-countdown`), `MAX_VISIBLE_TOASTS = 3`, `-space-y-12` / `gap-1.5`, hover highlight & `opacity-85` dimming, `72px` swipe, coalescing, top capsule, title parsing. |
+ | **003** | [../05-notifications/003-notification-tree-split-db-and-rules.md](../05-notifications/003-notification-tree-split-db-and-rules.md) | 8 `category-*.db` Split-DBs + `notification-rules.db` DDL, WAL PRAGMAs, regex classification ladder, 6 channel toggles, cooldown/coalescing FSM, retention limit (`50`). |
+ | **004** | [../05-notifications/004-notification-center-and-error-modal-integration.md](../05-notifications/004-notification-center-and-error-modal-integration.md) | Navbar `[Debug] \| [NotificationCenterBadge] \| [ErrorQueueBadge]`, `NotificationsModal` (`z-[99999]`), `NotificationDetailModal` (`z-[100020]`), `5000ms` escalation to `ErrorModal` (`z-[999999]`), `Auto IDE` (`15_000ms`), unified clear, `No Silent Errors`. |
+ | **005** | [../05-notifications/005-cross-stack-notification-adapters-and-cli.md](../05-notifications/005-cross-stack-notification-adapters-and-cli.md) | TypeScript/React, Go, Python, and PHP/HTML adapters, Desktop/Telegram/Email/Sound contracts, and `agm notifications` CLI commands. |
+ | **006** | [../05-notifications/006-blind-ai-400-step-notification-roadmap.md](../05-notifications/006-blind-ai-400-step-notification-roadmap.md) | 400-step Blind-AI execution roadmap (`N001`–`N200` standalone + `B001`–`B200` paired), `AC-NOTIF-001`–`010`, and 100-point scoring gate. |
+ | **007** | [../05-notifications/007-notification-error-codes.json](../05-notifications/007-notification-error-codes.json) | Registered error codes `NOTIF-18300` through `NOTIF-18310`. |
+ ## 2. Concise Architecture Summary
+ 1. **Dark-Glass Surface & Contrast Invariant:** Toast cards always bind `bg-[#121214]/[0.98]` (hover `bg-[#19191d] border-white/25`) and modals bind `#0c0d12` / `#101218` with `border-[#1e2430]`, guaranteeing WCAG AA/AAA parity in both light and dark themes. Inline `<select>` controls inside segmented capsules MUST use `bg-transparent border-0 focus:ring-0 focus:outline-none`. Never enable `richColors`.
+ 2. **Stacked Deck & Gesture Physics:** Render at most `MAX_VISIBLE_TOASTS = 3` cards at `z-[250000]` with collapsed `-space-y-12` (`scale-100`/`0.985`/`0.97`), expanded `gap-1.5` + `isDeckPaused`, individual hover `scale-[1.01] z-40 ring-1 ring-white/25` + `opacity-85` sibling dimming, full pointer drag (`onPointerDown` + `onPointerMove` + `onPointerUp`, `72px` rightward swipe), `repeatCount` + `refreshSeq` coalescing, and `@keyframes agm-toast-countdown`.
+ 3. **8-Category Split-DB & Rule Engine:** Persist notifications into `<data_dir>/notifications/category-*.db` governed by `notification-rules.db` (`WAL`, `busy_timeout = 5000`, `SchemaVersion`, `NotificationEntry`, `CategorySummaryStat`, `NotificationRule`, `NotificationRuleTimingAudit`, retention cap `50`), evaluated across the 5-outcome FSM (`Allowed`, `Coalesced`, `SuppressedCooldown`, `SuppressedDisabled`, `ChannelFiltered`).
+ 4. **Error Escalation & No Silent Errors:** Clicking `Details` within `5000ms` of an error escalates to `ErrorModal` (`z-[999999]`, 4 tabs `Stack`/`Overview`/`Backend`/`Context`); older/operational items open `NotificationDetailModal` (`z-[100020]`). Every fallible notification path MUST route errors via `captureError` / `trackWarning` (TS) or `AppError` / `record_ignored` + `// Justification:` (Rust/Go), mapped to `NOTIF-18300..18310`.
+ ## 3. Cross-References & Acceptance Criteria
+ - Error Modal Color Theme Reference: [./04-error-modal/05-color-themes.md](./04-error-modal/05-color-themes.md)
+ - Error Modal Architecture: [./04-error-modal/readme.md](./04-error-modal/readme.md)
+ - Full Notification Acceptance Gates: [../05-notifications/006-blind-ai-400-step-notification-roadmap.md](../05-notifications/006-blind-ai-400-step-notification-roadmap.md) (`AC-NOTIF-001` – `AC-NOTIF-010`)
+ ### Acceptance Criteria
+ - **Given** a developer or Blind-AI agent starting from `02-error-architecture/04-notification-colors.md`, **When** navigating to `../05-notifications/readme.md` and `001`–`007`, **Then** every cross-reference resolves cleanly using repo-relative paths and zero stale or buggy code snippets remain in this bridge file.
```
