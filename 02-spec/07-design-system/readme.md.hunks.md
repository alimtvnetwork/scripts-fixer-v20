# AI Merge Hunk Packet: `readme.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ > **Tier-1 Fast Entry (READ FIRST — especially Gemini Hydrogen Low):** Start with [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) + [`tokens/universal-tokens.css`](./tokens/universal-tokens.css) + [`tokens/universal-tokens.json`](./tokens/universal-tokens.json), then load **only** the matching Tier-2 card below (`66`–`71`). Zero deletions inside `02-*` through `58-*`. Also see [`07-css-modularity.md`](./07-css-modularity.md). *(Note: prefix `42-` is intentionally shared by `42-slide-quiz-preview-chrome-and-default-shadows.md` and `42-slide-step-and-sound-system.md` for backward link stability.)*
+   - Master [`tokens/theme-palette.less`](./tokens/theme-palette.less) — Historical LESS reference (CSS custom properties + Tailwind tokens are active per section below).
+ - [ ] `/learn` **Phase 19: Tier-1 Contract, Component Cards (`66`–`71`) & Video-Extracted UI/UX KB (`72`–`75`) (`Plan 569` + `Plan 572`, additive — do not drop Phases 1–18)**
+   - Read Tier-2 cards as needed: [`66-app-shell-menus-and-sitemap.md`](./66-app-shell-menus-and-sitemap.md), [`67-kanban-board-and-pointer-dnd.md`](./67-kanban-board-and-pointer-dnd.md), [`68-notifications-toasts-and-banners.md`](./68-notifications-toasts-and-banners.md), [`69-glossy-buttons-tables-modals-and-states.md`](./69-glossy-buttons-tables-modals-and-states.md), [`70-slide-presentation-craft-contrast-and-glow-restraint.md`](./70-slide-presentation-craft-contrast-and-glow-restraint.md), [`71-bug-recorder-media-truth-gate.md`](./71-bug-recorder-media-truth-gate.md).
+ - [ ] `/learn` **Phase 20: V2 UI/UX KB, Notification Visibility & 8-Point Clarity Test (`Plan 580`, additive — do not drop Phases 1–19)**
+   - Read [`76-notifications-visibility-toast-timer-and-inline-alerts.md`](./76-notifications-visibility-toast-timer-and-inline-alerts.md) — 5-tier notification matrix, light/dark parity, reading-time timer, hover/focus/tab-hidden pause, `role="status"`/`role="alert"`, universal 30s dedup, modal recession, `300ms` fade + `scaleX()`.
+   - Read [`77-v2-ui-patterns-concentric-radius-badges-table-actions-and-clarity-test.md`](./77-v2-ui-patterns-concentric-radius-badges-table-actions-and-clarity-test.md) — 3-icons-1-menu tables, concentric radii, 4-color badges, success-is-a-system, `3:1` input border, one-sun shadows, HTML 2026 primitives, curated `./assets/v2-examples/`, and executable `CL-01`–`CL-08` Clarity Test.
+ | 00b | [00-universal-ai-contract.md](./00-universal-ai-contract.md) | Tier-1 Contract | Single authoritative 16-token, 6-motion, Krug 7-rule, `z-index` ladder, Master Precedence Rule & Plan 572/580 quick-rules entry point |
+ | 66 | [66-app-shell-menus-and-sitemap.md](./66-app-shell-menus-and-sitemap.md) | App Shell | App shell navigation, hover-free menus, compact dropdowns & sitemap |
+ | 67 | [67-kanban-board-and-pointer-dnd.md](./67-kanban-board-and-pointer-dnd.md) | Kanban | 3–5 lane Kanban board with dual HTML5+Pointer DnD & keyboard reorder |
+ | 68 | [68-notifications-toasts-and-banners.md](./68-notifications-toasts-and-banners.md) | Notifications | Unified 4-tier notification deck, MicroToast, progress banners & emergency bar |
+ | 69 | [69-glossy-buttons-tables-modals-and-states.md](./69-glossy-buttons-tables-modals-and-states.md) | Controls | Obsidian glossy buttons, data tables, modals & empty/loading/error states |
+ | 70 | [70-slide-presentation-craft-contrast-and-glow-restraint.md](./70-slide-presentation-craft-contrast-and-glow-restraint.md) | Slides | `1920x1080` slide craft, contrast play, `<= 0.20` glow cap & collision laws |
+ | 71 | [71-bug-recorder-media-truth-gate.md](./71-bug-recorder-media-truth-gate.md) | Bug Recorder | 12-point media truth gate, CaptureBarrier, IHDR & SHA-256 dedup |
+ | 76 | [76-notifications-visibility-toast-timer-and-inline-alerts.md](./76-notifications-visibility-toast-timer-and-inline-alerts.md) | Notifications V2 | 5-tier matrix, light/dark WCAG AA tokens, reading-time timer, hover/focus/tab-hidden pause, `role="status"`/`role="alert"`, universal 30s dedup, modal recession, `300ms` fade + `scaleX()` |
+ | 77 | [77-v2-ui-patterns-concentric-radius-badges-table-actions-and-clarity-test.md](./77-v2-ui-patterns-concentric-radius-badges-table-actions-and-clarity-test.md) | V2 Patterns & Clarity Test | 3-icons-1-menu tables, concentric radii, 4-color badges, success-is-a-system, `3:1` input border, one-sun shadows, HTML 2026 primitives, `./assets/v2-examples/`, executable `CL-01`–`CL-08` Clarity Test |
+ │  Color, border, opacity, shadow (300ms) │
+ │  transform: none on hover; CSS3 tokens  │
```
