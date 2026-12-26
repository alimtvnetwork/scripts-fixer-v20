# Universal AI Design System Contract (Tier-1)

> **Single Authoritative Entry Point (`Plan 569` + `Plan 572` + `Plan 580`):** Read this card FIRST on every UI task. Zero deletions to legacy `02-*` through `75-*` specs.

## 0. Master Precedence Rule (Zero Ambiguity for Low-Tier AI)

If **any** file `02-*` through `75-*` disagrees with **this card (`00-`)** or Cards **`76-`** / **`77-`**, **THIS CARD (`00-`) + `76-` + `77-` WIN UNCONDITIONALLY.** Do not mix values from superseded legacy docs (`06-`, `08-`, `46-:107-108`, `56-` `#16A34A` button fill, `74-` `350ms` accordion, or `75-` `Inter` optional note).

---

## 1. Authoritative Resolutions of Legacy Contradictions

| Topic | Single Authoritative Decision (Binary Rule) |
| :--- | :--- |
| **Color Palette** | **16 semantic tokens only** (Obsidian 4-plane dark + Crisp Light 4-plane). Primary `--ds-brand`: `#22C55E` dark (`#052E16` ink, `6.5:1`), **`#15803D` light (`#FFFFFF` ink, `5.02:1` PASS)** — `#16A34A` + `#FFFFFF` (`3.30:1` FAIL) is **retired**. `#171025` / `#40285E` / `#1AF18D` **ONLY** inside the quota bar. Zero purple/pink defaults. |
| **Motion & Timing** | **`300ms cubic-bezier(0.4, 0, 0.2, 1)`** for ALL standard UI transitions AND `grid-accordion` (replaces `74-` `350ms` & mixed `150ms`/`200ms`/`1000ms`). `<= 100ms` press shade / `<= 150ms` dense table cell hover allowed as explicit opt-in only. **`transform: none` on ALL hover/active states** (explicitly overrides `46-:108` `scale-[1.01]` on hovered toasts & `.repo-card-hover` `translateY(-2px)`). Zero `.shine-sweep`, zero `transition: all`, zero layout-property (`width`/`height`/`left`/`right`/`margin`) animations. |
| **Shadows & Glows** | Light-surface shadow blur **`<= 2px`** (`0 1px 2px rgba(19,32,27,0.12)`). Dark cards use grounding shadows + `1px` hairlines (`rgba(255,255,255,0.08–0.12)`). Active colored accent glow **`<= 0.20` alpha, `<= 24px` blur**. One-sun light direction (`offset-x: 0`). |
| **Typography & Units** | `Ubuntu` (headings), `Poppins` (body), **`JetBrains Mono, Ubuntu Mono, ui-monospace, monospace`** (code/numbers/`tabular-nums`). `Inter` banned in default app UI (opt-in only when explicitly requested for external SaaS). Size floor: **`12px`** compact toolbar/micro-badge, **`13px`** body/table/form text. Units: **`rem`/Tailwind scale** for text & spacing, `%` fluid layout, `vw` full-bleed sections, **`px` strictly for borders/hairlines/shadows**. |
| **Border Radius** | **3-step scale:** `4px` compact controls/toasts/badges, `8px` inputs/buttons/dropdowns, `12px` panels/columns/modals (`16px` onboarding choice cards only). `9999px` **ONLY** for status dots & segmented pills. Concentric nesting: **`R_inner = max(0, R_outer - padding)`**; `0px` on screen-touching edges. |
| **CSS Tooling** | Tailwind CSS + native CSS custom properties. Zero `!important` overrides (except `prefers-reduced-motion` reset). |
| **Card Counts** | Peer cards per row: **`1`, `2`, or `4`**. `3` only for `data-card-reason="decision-trio"`. Split `5` items as `3 + 2`. Fact panel strictly `2x2`. |
| **Framer Motion** | App UI uses pure CSS discrete transitions (`300ms`). Slide decks allow Framer Motion strictly under `<MotionConfig reducedMotion="user">`. |

---

## 2. Exact 16-Token Universal Palette (`tokens/universal-tokens.css`)

| # | CSS Token | Dark (Obsidian 4-Plane) | Light (Crisp 4-Plane) | Rule |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `--ds-bg` | `#080A0F` | `#F4F8F5` | Page canvas |
| 2 | `--ds-subpanel` | `#0A0D13` | `#F8FAFC` | Lane / nested well / rail |
| 3 | `--ds-surface` | `#0B0E14` | `#FFFFFF` | Card / chrome / toast / menu |
| 4 | `--ds-elevated` | `#131722` | `#F1F5F9` | Hover wash / popover header |
| 5 | `--ds-border` | `rgba(255,255,255,0.08)` | `#E2E8F0` | Hairline resting border |
| 6 | `--ds-border-hover` | `rgba(255,255,255,0.16)` | `#CBD5E1` | Hairline hover border |
| 7 | `--ds-text` | `#F4F6FA` (`17.6:1`) | `#0F172A` (`16.8:1`) | Primary body/headings |
| 8 | `--ds-text-muted` | `#A1A8B8` (`7.8:1`) | `#475569` (`6.9:1`) | Secondary labels |
| 9 | `--ds-brand` | `#22C55E` | `#15803D` | Primary action fill |
| 10 | `--ds-brand-hover` | `#16A34A` | `#166534` | Primary action hover fill |
| 11 | `--ds-on-brand` | `#052E16` (`6.5:1`) | `#FFFFFF` (`5.0:1`) | Text on `--ds-brand` |
| 12 | `--ds-info` | `#38BDF8` | `#0284C7` | Running / active / focus ring |
| 13 | `--ds-warn` | `#F5BF58` | `#B45309` | Queued / warning / stripe |
| 14 | `--ds-danger` | `#F43F5E` | `#DC2626` | Error / destructive |
| 15 | `--ds-highlight` | `#FFDA46` (`ink #181208`) | `#FFDA46` (`ink #181208`) | Highlight chip ONLY |
| 16 | `--ds-stripe` | `#FACC15` | `#1D4ED8` | `3px` hover stripe ONLY |

*(Scoped Quota Exception: track `#171025`, border `#40285E`, stops `#EF4444 -> #F97316 -> #EAB308 -> #10B981 -> #1AF18D` — quota bar only.)*

---

## 3. Exact 6 Allowed CSS Animation Primitives

1. **`still-shade`:** `transition: background-color 300ms ease, border-color 300ms ease, color 300ms ease, opacity 300ms ease, box-shadow 300ms ease;` (`transform: none`).
2. **`glossy-hover`:** Flat rest -> `300ms cubic-bezier(0.22,1,0.36,1)` `135deg` overlay `opacity: 0 -> 1` (`transform: none`).
3. **`opacity-pulse`:** `opacity: 1 -> 0.5 -> 1` (zero scale/translate) for live recording dot or click ripple.
4. **`scaleX-progress`:** `transform: scaleX(var(--progress))` with `transform-origin: left` (never animate `width`).
5. **`grid-accordion`:** `grid-template-rows: 0fr -> 1fr` over `300ms` (never animate `height`).
6. **`fade-enter`:** One-time entrance `opacity: 0 -> 1` over `180–300ms` (never on hover).

Mandatory kill switch: `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }`.

---

## 4. "Don't Make Me Think" — 7 Mechanical Rules

1. **One Obvious Primary CTA:** Max `1` solid `--ds-brand` button per view/panel.
2. **No Menu Sprawl:** Max `5–7` top-level nav items; overflow moves into `More` or Mega Menu.
3. **No Text-Wall Dropdowns:** Max `6` vertical text rows per dropdown; compact dense actions into icon capsules.
4. **Zero Mystery Icons:** Every icon-only button requires `aria-label` + portal `<Tooltip>`.
5. **Plain Action Verbs:** Verb + object (`"Save Changes"`, `"Delete Profile"`); never `"OK"`.
6. **Consistent Placement:** Primary right/top-right; Cancel left; Destructive separated by divider in `--ds-danger`.
7. **Unmistakable Current State:** Distinct border/surface tint + indicator dot, never color alone.

---

## 5. Whitespace, Zero-Collision & Unified `z-index` Ladder

- **Whitespace Floor:** `35%–45%` open negative space (`p-6` modals, `p-3.5` cards, `gap-3..gap-6`), `8pt` rhythm, `max-w-[65ch]` reading width.
- **Flex Collision Guards:** `min-w-0` + `truncate` on text next to icons/badges; `shrink-0` on icons/pills/close buttons; `tabular-nums` on numbers/timers.
- **Fixed Slots:** Reserve `min-h` / fixed widths on dynamic badges/counters so neighbors never jump.
- **`z-index` Ladder:** Header `z-[50]` | Emergency Banner / Popover / Dropdown `z-[10000]` | Modal/Drawer `z-[50000]` | Portal Tooltip `z-[90000]` | Toast Deck `z-[250000]` (recessed to `z-[40]` while any modal is open).
- **CI Overlap Gate:** Playwright E2E asserts zero intersecting sibling clickable rects.

---

## 6. Video-Verified Quick Rules (`72`–`74`, Plan `572`)

| Rule | Card | Contract |
| :--- | :---: | :--- |
| Heading & Neutral Contrast | [`72-`](72-contrast-color-spacing-and-border-laws.md) | `>= 1.5×` heading-to-body ratio, `>= 15` lightness pts, equal or `2×` gap |
| Color Budget & Blur Test | [`72-`](72-contrast-color-spacing-and-border-laws.md) | `60/30/10` + `4%` tint + `<= 3` `--ds-brand` spots + 3 calm blurred zones |
| Spacing & Border Elimination | [`72-`](72-contrast-color-spacing-and-border-laws.md) | `4/8/16/24/32/48` scale (`8/16/32`), `6%–8%` inset dividers, **`>= 3:1` input outline exception** |
| Optical Sidebar Alignment | [`73-`](73-linear-density-iconography-and-ux-laws.md) | ReUI `0px` sidebar title-to-icon X-edge + 1-icon-set/1-stroke (`Iconoir`, `Phosphor`, `Heroicons`, `Tabler`) |
| Choice & UX Psychology | [`73-`](73-linear-density-iconography-and-ux-laws.md) | `<= 6` visible choices, `32%` closure peek, `17.4:1 -> 2.5:1` modal dim, inline warnings, prefill |
| Button Contract | [`73-`](73-linear-density-iconography-and-ux-laws.md) | `>= 44px` tap target, verb+object, width-locked loading, visible focus ring, disabled explains why |
| Perceived Speed & Skeletons | [`74-`](74-skeletons-speed-and-motion-catalog.md) | Optimistic rollback, L->R `CLS = 0` skeletons, `1 KB` LQIP, `scaleX()`, pre-upload, live counter |
| Reconciled Motion Catalog | [`74-`](74-skeletons-speed-and-motion-catalog.md) | Drag-only `105%`/swipe `12°`, `70ms` cascade (`<= 8` rows), **`300ms` accordion**; ban hover scale/pulse/`transition: all` |
| Notifications V2 & Timer | [`76-`](76-notifications-visibility-toast-timer-and-inline-alerts.md) | 5-tier matrix (blocking errors inline), Light+Dark WCAG AA tokens, visible `×`, `4s + 1s/10w`, hover/focus/tab-hidden pause, `role="status"`/`role="alert"`, 30s dedup, modal recession, `300ms` fade |
| V2 Patterns & Clarity Test | [`77-`](77-v2-ui-patterns-concentric-radius-badges-table-actions-and-clarity-test.md) | 3-icons-1-menu tables, concentric radii, 4-color badges, success-is-a-system, `>= 3:1` input border, one-sun shadows, HTML 2026 primitives, `CL-01`–`CL-08` Clarity Test |
| Automated Pixel & Clarity QA | [`05-spec`](../21-app/580-v2-uiux-kb-notification-system-clarity-test-and-gitmap-03s-ui-overhaul/05-clarity-test-suite-linter-fixes-and-playwright-gates-spec.md) | `npm run test:clarity` (`e2e/clarity-and-notifications.spec.ts`) + `python linter-scripts/check-design-system.py` at `1440x900` & `390x844`: `0` overflow, `0` overlap, `>= 4.5:1` text, `>= 3:1` input |
