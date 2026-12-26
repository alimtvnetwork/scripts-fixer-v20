# Linear Density, Iconography, UX Laws & Button Contract (`Plan 572`, `W03`–`W04`)

> **Additive Tier-2 Card (`<= 180` lines):** Companion to [`00-universal-ai-contract.md`](00-universal-ai-contract.md). Reconciled strictly with Spec `569` (`--ds-brand`, `8px` button radius, `transform: none`).

---

## 1. Linear's 5 High-Craft Density Decisions (Tables & Workspaces)

1. **Dense Calm Rows:** `13px` text, `32px` compact row height, `-0.01em` tracking (`-1%`).
2. **Flat Surface Depth:** Depth from **3 flat background values** + `1px` border at `8%` white. Hover changes **surface value**, never elevation (`transform: none`).
3. **1 Accent Color (`--ds-brand`):** Use canonical **`--ds-brand`** (`#22C55E` dark / `#15803D` light — **not** forced Indigo) ONLY on selected row tint + primary button. Status uses crisp icons, not rainbow pill spam.
4. **Visible Shortcuts & Crisp Timing:** Show shortcuts (`C` Create, `Ctrl+K` Search) inline. Hover feedback **`<= 80ms`**, transitions **`< 150ms`** on dense tables (`<= 300ms` global cap). Zero bounce/overshoot.
5. **4px Alignment Grid:** `16px` icons vertically centered on text; labels left-aligned, numbers right-aligned (`tabular-nums`).

---

## 2. ReUI Sidebar `0px` Optical Alignment Law

- Give every link inside a sidebar section **one uniform-stroke icon**; align counts right (`tabular-nums`).
- **EXACT `0 px` LEFT-EDGE RULE:** The section heading label (`Workspace`, `Projects`) and the **left edge of the row icons directly beneath it** MUST share the exact same X coordinate (**`0 px` offset**). Never let hover pill `px-2` indent icons right of their section heading.

---

## 3. 1-Icon-Set / 1-Stroke Law

- Pick **exactly `1` icon set per product** — never mix icon packages inside one `src/`.
- Match icon stroke weight to body font weight (*"One set, one stroke"*).
- Approved MIT icon sets:
  - `Phosphor` (`MIT`, 6 weights: regular in-app, duotone on marketing)
  - `Heroicons` (`MIT`, outline / solid / mini — ~300 clean icons)
  - `Tabler` (`MIT`, 5,000+ icons for industrial/niche domains)
  - **`Iconoir`** (`MIT`, `stroke 1.5` — calm editorial feel; **NOT** `"IconWar"`)

---

## 4. Six Proven UX Psychology Laws

| Law | Binary Rule |
| :--- | :--- |
| **Law of Closure** | Never end horizontal carousels flush at the edge; peek **`~32%` of the next card**. |
| **Figure & Ground** | Active modal backdrops dim strongly (page contrast `17.4:1` down to **`~2.5:1`**). |
| **Banner Blindness** | Place critical warnings **inline inside content flow**, never as flashy ad-like top banners. |
| **Parkinson's Law** | **Prefill known values** (e.g., postcode -> address lookup cuts `30` keystrokes to `7`). |
| **Uniform Connectedness** | Join multi-step workflow nodes with a visible connecting rail line. |
| **Choice Overload** | Show **`<= 6` visible choices** up front (`6` converted `30%` vs `24` at `3%`); tuck extras under `More`. |

---

## 5. Focused Search / Wizard Sheet (Airbnb 5 Decisions)

1. **Full-Screen Sheet (`1 screen = 1 task`):** Search/Create opens a focused overlay.
2. **Progressive Disclosure:** Break into crisp steps (`Where` -> `When` -> `Who`), never one field wall.
3. **Collapsed Summary Rows:** Fold completed steps into 1 tappable key/value row (`Where: Port Alder`).
4. **Live Result Count On CTA:** Render live count inside the primary button (`Show 42 Results`).
5. **Bottom Mode Pill + Zero-Keystroke Presets:** Place Map/List toggle near the bottom and pre-show Recent/Nearby options.

---

## 6. Unified Button Contract (Reconciled With Spec `569`)

1. **Tap Target Size:** Minimum **`44px`** tall (`48px` ideal for primary touch CTAs, `24px` horizontal padding; compact desktop toolbars keep `32px` visual height with generous click area).
2. **Action-Verb Label:** Sentence case, **verb + object** (`Create workspace`). Never `OK` or `Submit`.
3. **1 Primary Per Screen:** Max `1` solid `--ds-brand` button; Cancel is ghost/outline.
4. **Width-Locked Loading:** Lock `min-width`, swap label for inline spinner, ignore double-clicks (`aria-busy="true"` / `disabled`).
5. **Visible Focus Ring:** Never ship `outline: none` without a `focus-visible` ring (`>= 3:1`).
6. **Disabled Explains Why:** Every disabled primary button explains the missing prerequisite nearby or in a tooltip.
7. **Single Icon Rule:** Max **`1` icon** (`16–20px`, `8–10px` gap) per button.
8. **Shape & Stillness (Spec `569`):** **`8px` radius** for standard buttons (`9999px` only for dots/segmented toggles) and **`transform: none`** on hover/press (`<= 100ms` feedback, `<= 300ms` transition).
