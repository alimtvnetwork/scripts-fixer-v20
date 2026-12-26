# 77 — V2 UI Patterns, Concentric Radius, Badges, Table Actions & Clarity Test

> **Additive Tier-2 Card (`<= 195` lines):** Companion to [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), [`75-css-units-typography-search-ux-and-f-pattern-layout.md`](./75-css-units-typography-search-ux-and-f-pattern-layout.md), and [`76-notifications-visibility-toast-timer-and-inline-alerts.md`](./76-notifications-visibility-toast-timer-and-inline-alerts.md). Consolidates ALL V2 MHT visual patterns and ALL `9/9` `extracted-delta` `faster_whisper` findings into binary rules a low-tier AI can execute without guessing.

**Version:** 1.0.0
**Updated:** 2026-12-26
**Status:** Active (V2 UI/UX KB + `extracted-delta` + Spec `580`)
**AI Confidence:** High
**Ambiguity:** None

---

## 1. Core V2 Visual Patterns (`assets/v2-examples/`)

| Pattern | Concrete Binary Rule | Anti-Pattern (Reject) |
| :--- | :--- | :--- |
| **Concentric Radius** | Nest strictly as `R_inner = max(0, R_outer - padding)`. Example: outer card `12px` (`rounded-xl`) + `p-2` (`8px`) -> inner box `4px` (`rounded`). `0px` on screen-touching edges. | Outer `12px` wrapping inner `12px` (pinched uneven corners) |
| **Table Row Actions** | Max **`3` visible icon buttons** (each `aria-label` + portal tooltip) + **`1` `...` overflow menu**. Keep row heights locked. | `6–8` inline pill buttons colliding on every row |
| **4-Color Status Badges** | Closed 4-tone semantic set: `Success` (green), `Info` (sky), `Warning` (amber), `Danger` (rose) — always **icon/dot + word**, never color alone. | Random rainbow badges (`purple`/`pink`/`teal`/`cyan`) |
| **Success Is a System** | Show the **specific outcome** (what changed + count/ID + next action); high-stakes completions render a persistent receipt card, not just a toast. | Generic `"Success!"` or `"Done"` with zero detail |
| **One-Sun Elevation** | Single top light source (`offset-x: 0`); light-mode shadow blur `<= 2px` (`0 1px 2px rgba(19,32,27,0.12)`). Dark cards rely on `1px` hairlines (`rgba(255,255,255,0.08)`). | Multiple directional shadows or heavy light-mode drop blur |
| **Input Border `>= 3:1`** | Resting `<input>`, `<select>`, `<textarea>` borders MUST hit **`>= 3.0:1`** against surface (`#71717A` dark `4.1:1`; `#64748B` light `4.7:1`). | Faint `rgba(255,255,255,0.08)` or `#E2E8F0` invisible inputs |
| **Anti-Template Craft** | Break out of default AI starter templates (centered hero + 3 identical glowing cards + `Inter`). Pick deliberate domain hierarchy, calm surfaces, and `35–45%` whitespace. | Every page cloned from the same template |
| **Popover Origin** | Menus/popovers anchor `transform-origin` at the **trigger button** they opened from, never an unrelated viewport corner. | Dropdown flying in from screen center or opposite corner |

![Concentric radius math](./assets/v2-examples/concentric-radius-math.png)

![Table row capped at 3 icon buttons plus 1 overflow menu](./assets/v2-examples/table-3-icons-1-menu.png)

![Closed 4-color status badge set](./assets/v2-examples/status-badges-4-colors.png)

![Specific outcome success feedback](./assets/v2-examples/success-specific-outcome.png)

![Input resting border 3:1 contrast](./assets/v2-examples/input-border-3-to-1-contrast.png)

![One-sun elevation shadow model](./assets/v2-examples/one-sun-elevation-shadows.png)

![Popover origin comparison](./assets/v2-examples/popover-menu-origin-comparison.png)

![Anti-default template visual](./assets/v2-examples/anti-default-same-template.png)

---

## 2. Companion Visual References for Card `75-`

These curated PNGs pair directly with rules already documented in [`75-css-units-typography-search-ux-and-f-pattern-layout.md`](./75-css-units-typography-search-ux-and-f-pattern-layout.md):

![CSS 5 units ruler reference](./assets/v2-examples/css-5-units-rulers.png)

![Search bar left magnifier and 2-stage Esc](./assets/v2-examples/search-bar-magnifier-and-esc.png)

![F-pattern front-loaded two key words](./assets/v2-examples/f-pattern-two-key-words.png)

---

## 3. Newly Transcribed V2 Delta Rules (`extracted-delta` — `9/9` Reels)

| Delta Item | Verified Source Rule | Precedence / Reconciliation with `00-universal-ai-contract.md` |
| :--- | :--- | :--- |
| **`01` Soft Login (Visual)** | Clean `Sign in`/`Join` segmented pill, circular progress ring, step indicator dots, Light/Dark toggle. | **Caution:** Do **not** ship pure neumorphic inset-only inputs — always add `>= 3:1` resting hairline border (`#64748B` light / `#71717A` dark). |
| **`02` Real Font Loading** | Default AI font stacks look template-made. Bundle the font (`@font-face` WOFF2 + `font-display: swap`) so fallback never ships while dev machines hide it. Keep **1 primary family + 2 weights** (`400`/`600`) for clear size/weight hierarchy. | Reinforces `00-` (`Ubuntu` headings, `Poppins` body, `JetBrains Mono`/`Ubuntu Mono` code). |
| **`03` 5 Mobile Dashboard Fixes** | Under `640px`: (1) table rows -> cards; (2) keep big figures/`+` on one line (`whitespace-nowrap`), shrink figure font on narrow cards; (3) **`16px` input font** on mobile (stops iOS Safari auto-zoom) + proper `inputmode`/`type`; (4) **`>= 44px` tap targets** under `@media (pointer: coarse)` while keeping dense mouse layouts; (5) fixed bottom bars use `padding-bottom: env(safe-area-inset-bottom)` + bottom scroll padding on content. | Mandatory on every mobile breakpoint (`390×844` check in `CL-04`). |
| **`04` CSS 2026 (5 No-JS)** | Prefer native CSS before JS: `:has()` parent selector, `@container` container queries, native CSS nesting, scroll-driven `animation-timeline: scroll()`, View Transitions (`@view-transition` / `startViewTransition`). | Guard scroll/view transitions with `@media (prefers-reduced-motion: no-preference)`. |
| **`05` Table Skeleton CLS = 0** | Render **1 skeleton row per real row** with identical fixed height so pagination buttons stay at **`0px` vertical shift** (generic mismatched bars cause `~231px` layout jump). | Mandatory for all async tables & lists (`CL-04`). |
| **`06` 6 Micro-Interactions** | (1) Smooth toggle settle (no robotic snap); (2) immediate tap feedback prevents double-taps; (3) popover grows from trigger (`transform-origin`); (4) invalid password horizontal shake paired with icon+text; (5) sliding active tab pill tracks eye; (6) **reserved leading arrow slot** prevents horizontal text jump. | **Reconciliation:** Standard app hover/active states still enforce `transform: none` and `300ms cubic-bezier(0.4,0,0.2,1)`. Sliding tab pill & shake are opt-in only under `prefers-reduced-motion: no-preference` and **never** replace inline error text/icon. |
| **`07` Perfect Text Input (6)** | (1) Label **outside** field (placeholder is not a label); (2) `44px` tall + `16px` font on mobile; (3) **`2px` focus ring with offset** in accent color; (4) **`>= 3:1` resting border**; (5) error **under field with icon**, border turns red **only on blur/submit — never while typing**; (6) semantic `type` + `autocomplete` (`email`, `one-time-code`). | Enforced by `CL-03` & `CL-07` in Clarity Test. |
| **`08` Left-Edge 8px Grid** | Max **`1` main vertical left edge** (`2–3` total max per screen). A `1–4px` near-miss reads as broken — align **`0px` exact or offset `>= 16px`**. Snap edges to **`8px` grid (`8/16/24/32`)**. Table text left-aligns; numbers right-align (`tabular-nums`). Every element shares an edge with at least one neighbor. | Reinforced by `check-spacing-rhythm.py`. |
| **`09` Comedy Reel** | `40-1dinrupzdb`: Bengali humor reel (`"Final, final, final"` client revisions). | Excluded (`0` UI/UX rules). |

---

## 4. Executable Clarity Test Contract (`CL-01`–`CL-08`)

Every UI PR or overhaul MUST pass `npm run test:clarity` (`e2e/clarity-and-notifications.spec.ts`) in **both Light and Dark modes** at **`1440×900` AND `390×844`**:

| Gate | Automated Check | Pass Threshold |
| :-: | :--- | :--- |
| **`CL-01`** | **Squint / Blur Test:** Capture `filter: blur(8px)` frame; count visible solid `--ds-brand` CTAs in viewport | `<= 3` brand fills; single obvious focal area |
| **`CL-02`** | **Type Hierarchy Floor:** Check computed `h1` vs `body` fontSize | `h1 >= 1.5 × body`; `body >= 13px`; micro-badge `>= 12px` |
| **`CL-03`** | **Contrast Gate:** Text + input/select resting borders (alpha-composited background blending) | Text **`>= 4.5:1`**; input border **`>= 3.0:1`** |
| **`CL-04`** | **Zero Overflow, Zero Overlap & CLS = 0:** Viewport horizontal width + sibling clickable bounding rects + async table load | `0` horizontal overflow; `0` intersecting sibling rects; pagination shift `0px` |
| **`CL-05`** | **Still-Shade `0.3s` Motion:** Inspect hover `transform` & `transitionDuration` on buttons/cards/links | `transform: none`; `0.3s` (`300ms`, or `0.15s` dense-table opt-in); zero `all` |
| **`CL-06`** | **Notification Health:** Trigger success, error, duplicate (`×2`), and modal open | `<= 3` visible; `×` visible (`opacity > 0.5`); `role="status"`/`"alert"`; `×2` dedup; hover pause; error sticky; modal drops toast `z-index` |
| **`CL-07`** | **Keyboard & A11y:** `Tab` through interactive controls + inspect icon-only buttons | Zero bare `outline: none` without ring; every icon button has `aria-label` + tooltip |
| **`CL-08`** | **Runtime Cleanliness:** Collect console, uncaught page errors, and API mutation responses | `0` `console.error`; `0` `pageerror`; `0` `403 E_CSRF_INVALID` |

---

## 5. Binary AI Pre-Completion Checklist

- [ ] Nested corners obey `R_inner = max(0, R_outer - padding)`.
- [ ] Table rows show `<= 3` icon buttons + `1` `...` menu (all labeled with tooltips).
- [ ] Badges use only the 4 semantic tones with icon/dot + text; numbers right-align (`tabular-nums`).
- [ ] Inputs have external labels, `>= 3:1` resting borders, `44px`/`16px` mobile sizing, `2px` offset focus ring, and blur-only red errors with icons.
- [ ] Async tables render `1:1` skeleton rows (`CLS = 0`).
- [ ] All standard transitions use `300ms cubic-bezier(0.4, 0, 0.2, 1)` with `transform: none` and `prefers-reduced-motion` support.
- [ ] All `CL-01`–`CL-08` checks pass via `npm run test:clarity` (never cite non-existent `gitmap_browser_inspect`).
