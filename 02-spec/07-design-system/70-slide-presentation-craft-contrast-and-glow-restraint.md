# Card 70: Slide Presentation Craft, Contrast Game & Glow Restraint

- **Tier:** Tier-2 Component Card (read [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) first)
- **Source Spec:** [`05-slide-presentation-craft-contrast-and-glow-restraint-spec.md`](../21-app/569-zero-friction-lf-universal-design-system-and-bug-media/05-slide-presentation-craft-contrast-and-glow-restraint-spec.md)

## 1. Stage Geometry & Permanently Dark Chrome

- **Fixed `1920x1080` Stage (`ScaledSlide`):** `overflow: hidden`, scaled via `Math.min(vw/1920, vh/1080)` (never reflow like a web page).
- **Safe Margins:** Top `>= 120px` (below `SlideHeader`), sides `80–110px`, bottom `>= 80px` (above dot bar + `3px` progress bar).
- **Browser Zoom Compensation:** Persist baseline DPR (`--ui-inv-zoom`) so HUD stays readable at `200%–400%` zoom.
- **Permanently Dark Chrome:** `TopControllerPill` (`top-5 right-5 z-[250]`), bottom progressive dots (active `24–28px × 8px` `#FFAE00`), and `3px` progress bar remain dark even on daytime light slides.

## 2. Contrast Game & Rules `G-01` / `G-04` / `G-06`

- **Obsidian Base:** `#08080C` canvas, `#11111A` surface, `#181820` card, `1px` hairline `rgba(255,255,255,0.10–0.15)`.
- **Daylight Pop (1–2 focal cards) -> Dark Grid Finale (3–4+ peer cards):** Spotlights use crisp `#FFFFFF`/`#FFFBEB`/`#F0FDF4` cards (`#0F172A` ink); dense grids return to dark obsidian.
- **`G-01` — Yellow Is a Highlighter, NOT a Theme:** Max `1` yellow focal element per slide (`#FFAE00`/`#FFDA46` + `#000000`/`#181208` ink + `forced-color-adjust: none`).
- **`G-04` — Never Highlight Money:** Render prices (`$35,000`) flat crisp `#FFFFFF`, zero glow/gradient.
- **`G-06` — Currency Hygiene:** `"Everything is USD"` once bottom-right (`16px #6B7280`); `$` and `/M` everywhere else.
- **Directional Photo Scrims:** `0.85–0.98` opacity behind text tapering to `0.00–0.08` over faces/subjects.

## 3. Glow Caps, Motion & Fast-Forward Gate

| Element | ✅ Cap | ❌ Banned |
| :--- | :--- | :--- |
| Stage radial tint | `<= 3%–4%` opacity | `> 5%` neon blobs, `.noise-overlay` |
| Resting card shadow | Pure black `0 20px 50px rgba(0,0,0,0.85)` + `1px` hairline | Colored resting neon `box-shadow` |
| Hover / active accent glow | **`<= 0.20` alpha, `<= 32px` blur** | `> 0.25` alpha colored blooms |
| Prices & KPIs | Flat `#FFFFFF` | Colored `text-shadow` / `.metric-glow` |

- **Motion:** Single curve `[0.22, 1, 0.36, 1]`, `0.38–0.45s` transitions (`slide`/`fade`/`zoom`/`rise`), wrapped in `<MotionConfig reducedMotion="user">`.
- **Fast-Forward Gate (`window.__slideNavigationGate`):** Multi-beat slides reveal 1 idea per `Next`/`Space`/`Click`; clicking mid-animation snaps the current beat to completion without skipping content.

## 4. Word Budget & 6 Zero-Collision Laws

- **`<= 25` visible words/slide** (outside tables); headline `2–8` words (`<= 55` chars); card title `2–4` words; card body `<= 15` words; **zero em-dashes (`—`)**.
- **6 Zero-Collision Laws:** (1) Reserved fixed heights, (2) Portrait/photo face isolation (`pl-[980px]` / grid track), (3) `<= 4` peer cards/row (`5` -> `3 + 2`), (4) `h-[110px]` scroll matrix bottom spacer, (5) inline highlight air-channels (`mx-[0.22em] mt-[0.28em]`), (6) numeric clamping + `tabular-nums`/`shrink-0`/`min-w-0`.
