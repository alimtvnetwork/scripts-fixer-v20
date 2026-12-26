# 76 — Notifications Visibility, Toast Timer, Stacking & Inline Alerts

> **Additive Tier-2 Card (`<= 195` lines):** Companion to [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) and [`68-notifications-toasts-and-banners.md`](./68-notifications-toasts-and-banners.md). **Explicitly supersedes** legacy toast rules in `46-` (`rounded-2xl`, `scale-[1.01]`, dark-only chrome) and clarifies every notification rule so a low-tier AI executes deterministically.

**Version:** 1.0.0
**Updated:** 2026-12-26
**Status:** Active (V2 UI/UX KB Row `39` + Row `30` + Low-Tier Audit Remediation)
**AI Confidence:** High
**Ambiguity:** None

---

## 1. Five-Tier Notification Decision Matrix (Resolves Banner Blindness vs Top Banners)

| Tier | Component | Trigger Condition (Closed Set) | Dismissal | Placement |
| :-: | :--- | :--- | :--- | :--- |
| **0** | **Inline Field / Section Alert** | **ALL blocking errors** (form validation, invalid input, missing required field, failed submit blocking progression) | Persists until user fixes input | Directly below failing field or inside affected section (`role="alert"`) |
| **1** | **Stacked Toast Deck** | Non-blocking async outcomes, saved settings, undoable deletes, non-blocking warnings/errors | Stakes-based timer + hover/focus/tab-hidden pause + visible `×` | `bottom-right` desktop / `bottom-center` mobile (`MAX_VISIBLE = 3`) |
| **2** | **MicroToast** | Transient clipboard / short confirmations (`<= 8` words, no CTA) | `4000ms` auto + pause + `×` | Inside Tier 1 deck slot |
| **3** | **Top Shell Status Banner** | App-wide degraded/offline/quota/background-transfer state | Sticky with `Dismiss` + max `1` primary CTA | Full-width below header (`top >= headerHeight`) |
| **4** | **Emergency Hazard Banner** | Active irreversible hazard / abortable destructive job | Sticky until cleared or `Abort` clicked | Full-width static `bg-red-700 text-white` (`role="alert"`, zero pulse/bounce) |

![Blocking errors stay inline beside the failing field](./assets/v2-examples/inline-blocking-error-field.png)

> **Rule:** Never hide a blocking error in a toast. Never show confetti on routine saves. High-stakes completions (payments, exports, destructive runs) get a persistent receipt card/page (*"Nobody screenshots a toast"*).

---

## 2. Visibility, Contrast & Light/Dark Parity Tokens

Every toast, inline alert, and banner MUST hit **`>= 4.5:1`** text contrast and **`>= 3.0:1`** icon/border/close-button contrast in **both** Light and Dark modes. Always-green error toasts, dark-only hardcoded `#0B0E14` bars in light mode, and `opacity-0` hover-only close buttons are **BANNED**.

| Severity | Icon | Dark Surface / Border / Stripe / Text | Light Surface / Border / Stripe / Text | Dismiss / Persistence |
| :--- | :--- | :--- | :--- | :--- |
| **Success** | `check` | `#0F1A15` / `#1E3A2B` / `#22C55E` / `#BBF7D0` | `#F0FDF4` / `#BBF7D0` / `#15803D` / `#14532D` | Formula (`>= 4000ms`) |
| **Info** | `info` | `#0E1722` / `#1E344D` / `#38BDF8` / `#BAE6FD` | `#F0F9FF` / `#BAE6FD` / `#0284C7` / `#0C4A6E` | Formula (`>= 4000ms`) |
| **Warning** | `alert-triangle` | `#1C170D` / `#4A3A14` / `#F5BF58` / `#FDE68A` | `#FFFBEB` / `#FDE68A` / `#B45309` / `#78350F` | Formula (`>= 5000ms`) |
| **Error** | `x-circle` | `#1F1014` / `#4C1D27` / `#F43F5E` / `#FECDD3` | `#FEF2F2` / `#FECACA` / `#DC2626` / `#7F1D1D` | **Sticky (`Infinity`)** + `Copy details` |
| **Critical** | `shield-alert` | `#260D11` / `#7F1D1D` / `#EF4444` / `#FEE2E2` | `#FEF2F2` / `#DC2626` / `#B91C1C` / `#7F1D1D` | **Sticky (`Infinity`)** + `Copy details` |

- **Floating Control Bar (Light/Dark parity):** Dark `#0B0E14` / `rgba(255,255,255,0.08)` border; Light `#FFFFFF` / `#CBD5E1` border (`#0F172A` ink).
- **Card Anatomy:** `rounded-[4px]`, `border-l-[3px]` severity stripe, `max-w-[380px]` desktop / `calc(100vw - 24px)` mobile, `px-3 py-2.5`, `32–36px` icon well, `title` (`14px`, `line-clamp-1`, `min-w-0 truncate`), `body` (`13px`, `line-clamp-3`, `overflow-wrap: anywhere`), burst counter badge `×N`, **always-visible `×` close button** (`aria-label="Dismiss notification"`, `>= 28px` desktop / `44px` mobile), bottom `2px` `transform: scaleX()` linear countdown bar.
- **CTA Cap:** Max `1` primary action (`Undo Delete`, `Retry Sync`) + `1` secondary utility (`Copy details` or `Details`) + `×` close. Verb+object labels only; `shrink-0` so `×` never wraps.

---

## 3. Reading-Time Timer, Pause-on-Hover & Tab-Hidden Visibility Pause

![Toast with role=status, specific detail, and visible countdown bar](./assets/v2-examples/toast-polite-status-progressbar.png)

1. **Reading-Time Formula (Non-Error Auto-Dismiss):**
   ```ts
   const wordCount = `${title} ${body}`.trim().split(/\s+/).filter(Boolean).length;
   const durationMs = Math.max(4000, 4000 + Math.ceil(wordCount / 10) * 1000);
   ```
2. **Stakes-Based Overrides:**
   - Routine save / copy: `durationMs` (`>= 4000ms`).
   - Undoable delete: **`5000–8000ms`** (default `7000ms`) with inline **`Undo`** action button.
   - Error / Critical / Blocking Receipt: **`Infinity`** (stays until user dismisses or clicks `Retry` / `Copy details`).
3. **Triple Pause Guarantee (Mandatory):**
   - Pause timer + progress bar (`animationPlayState: 'paused'`) on **`pointerenter`**.
   - Pause on **`focusin`** (keyboard user tabbing to `Undo` / `Copy` / `×`).
   - Pause when **`document.visibilityState === 'hidden'`** via `visibilitychange` listener — never expire while the user is in another tab! Resume cleanly with remaining milliseconds on return.

![Pause countdown timer when document.visibilityState is hidden](./assets/v2-examples/toast-visibility-hidden-pause.png)

---

## 4. Position, Stacking, Deduplication, Modal Recession, ARIA & `0.3s` Motion

- **Single Canonical Position:**
  - Desktop (`>= 640px`): `fixed right-4 bottom-4` (plus footer clearance `bottom >= footerHeight + 12px`).
  - Mobile (`< 640px`): `fixed left-3 right-3 bottom-[calc(12px+env(safe-area-inset-bottom,0px))]` (`max-width: calc(100vw - 24px)`).
  - Container wrapper MUST use `pointer-events: none`; individual toast cards set `pointer-events: auto` so invisible stack padding never blocks underlying buttons.
- **Stacking & Queue Cap:** **`MAX_VISIBLE_TOASTS = 3`**. Newest on top, older tucked behind. **Error/Critical toasts are pinned** and cannot be evicted by Info/Success bursts. Max in-memory queue: **`50`** entries.
- **Universal 30s Deduplication:** Matching `severity + normalizedCodeOrMessage` within `30_000ms` updates the existing visible toast in place, resets remaining timer, and increments its `×N` badge instead of stacking duplicates.
- **Modal Auto-Recession:** While any blocking modal/dialog is open, drop the toast deck from `z-[250000]` to `z-[40]`, `opacity: 0.24`, `filter: grayscale(0.85)`, `pointer-events: none` — never cover modal Submit/Cancel buttons.
- **ARIA & Keyboard (Non-Focus-Stealing):**
  - Success / Info / Warning container: `role="status" aria-live="polite" aria-atomic="true"`.
  - Error / Critical / Emergency / Inline Alert: `role="alert" aria-live="assertive"`.
  - **NEVER call `.focus()`** when a toast mounts. `Esc` dismisses the focused/latest toast **without** closing an underlying modal.
- **Copyable Redacted Error Details:** Error/Critical toasts include `[E_CODE]` + 1-click `Copy details` button (secret-scrubbed: strip passwords, tokens, cookies, API keys, auth headers) with `2000ms` `"Copied"` confirmation.
- **CSS3 `0.3s` Motion & Stillness:**
  - Enter & exit: `opacity` transition over **`300ms cubic-bezier(0.4, 0, 0.2, 1)`** (`transform: none` on hover — **`scale-[1.01]` banned**).
  - Progress countdown bar: **`transform: scaleX()`** (`transform-origin: left`, never animate `width`).
  - `@media (prefers-reduced-motion: reduce)`: instant opacity swap (`0.01ms`) and static remaining indicator.

---

## 5. Binary `DO` / `DO NOT` Reference & Copyable CSS Skeleton

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Put blocking validation errors inline beside the field | Put blocking errors inside an auto-dismissing toast |
| Keep `×` close button visible at all times (`>= 3:1` contrast) | Hide close button with `opacity-0 group-hover:opacity-100` |
| Color-code Error/Warning/Success/Info distinctly + unique icon | Render error messages with a green toast or `window.alert()` |
| Sync toast theme with active app theme (`data-theme` / `.dark`) | Import `next-themes` without a `<ThemeProvider>` |
| Use ONE unified toast system per app (`MAX_VISIBLE = 3`) | Mount competing Radix `<Toaster />` + `<Sonner />` together |
| Pause countdown on hover, focus, AND `visibilityState === 'hidden'` | Expire toasts unconditionally after `2000–3500ms` |
| Use `300ms` opacity fade + `scaleX()` bar + `transform: none` | Use `transition: all`, `width` animations, or hover `scale-[1.01]` |

```css
/* Canonical notification motion + stillness skeleton (React & Go cli/uipref) */
.gm-toast-region { position: fixed; right: 16px; bottom: 16px; z-index: 250000; display: flex; flex-direction: column-reverse; gap: 8px; max-width: min(380px, calc(100vw - 24px)); pointer-events: none; }
.gm-toast-card { pointer-events: auto; position: relative; overflow: hidden; border-radius: 4px; border-left: 3px solid var(--ds-info); opacity: 1; transition: opacity 300ms cubic-bezier(0.4, 0, 0.2, 1), background-color 300ms cubic-bezier(0.4, 0, 0.2, 1), border-color 300ms cubic-bezier(0.4, 0, 0.2, 1); transform: none; }
.gm-toast-card[data-closing="true"] { opacity: 0; }
.gm-toast-bar { height: 2px; width: 100%; transform-origin: left; transform: scaleX(var(--toast-progress, 1)); }
@media (max-width: 639px) { .gm-toast-region { left: 12px; right: 12px; bottom: calc(12px + env(safe-area-inset-bottom, 0px)); max-width: none; } }
@media (prefers-reduced-motion: reduce) { .gm-toast-card { transition-duration: 0.01ms !important; } }
```
