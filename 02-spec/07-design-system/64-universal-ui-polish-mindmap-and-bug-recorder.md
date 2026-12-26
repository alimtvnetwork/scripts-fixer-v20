# 64: Universal UI Polish, Mind-Map Canvas, Slides & Bug Recorder HUD

> **Additive Contract (`51-`, `59-`):** This specification extends `46-` through `58-` additively. Zero rules from `02-` through `58-` are removed; any conflicting historical CSS animation or hover lift in `readme.md` is marked `[SUPERSEDED BY 56- & 59-]`.

## 1. Dual Contrast-Verified Palette & Motion Floor

Adopted cleanly from `wp-exam` standards with zero hover lifts (`transform: none`) and zero `transition: all`:

| Token | Light Mode | Dark Mode | Contract |
| :--- | :--- | :--- | :--- |
| `--ds-bg` | `#f4f8f5` | `#0a0a0b` | Page canvas |
| `--ds-surface` | `#ffffff` | `#131316` | Primary elevated card surface |
| `--ds-surface-muted` | `#f8fafc` | `#1a1a1e` | Nested panel / control surface |
| `--ds-text` | `#222222` (`15.9:1`) | `#f2f2f2` (`16.6:1`) | Primary readable ink |
| `--ds-text-muted` | `#555555` (`7.5:1`) | `#cbd5e1` (`10.2:1`) | Secondary labels |
| `--ds-brand` | `#15803d` (`5.0:1`) | `#22c55e` (`#052e16` ink `6.5:1`) | Primary action |
| `--ds-brand-hover` | `#166534` (`7.1:1`) | `#16a34a` | Hover background without lift |
| `--ds-highlight-yellow` | `#ffda46` | `#ffda46` | Neuromarketing highlight (`#181208` ink) |

- **Discrete Transition Token:** `--ds-transition: color, background-color, border-color, opacity, box-shadow;` (`150ms`–`300ms`). `transition: all` is strictly banned.
- **Shadow Restraint:** Light-mode `--ds-shadow-hover` blur MUST stay `<= 2px` (`0 1px 2px rgba(19, 32, 27, 0.12)`).
- **Quiet Type Scale:** `--type-13: 13px` (strict floor everywhere, zero `10px`/`11px`), `--type-16: 16px`, `--type-20: 20px`, `--type-card: 24px`, `--type-30: 30px`, `tabular-nums` on all counts and timings.
- **8pt Rhythm:** `8px / 16px / 24px / 32px` gaps (`4px` inside compact controls only); centered content column caps `560px`, `800px`, `1000px`.
- **Opacity-Only Click Feedback:** `@keyframes recorderSpringPulse` animates `opacity` only (`1` -> `0.55` -> `1`); zero scale or translate keyframes.

## 2. Apple-Dark / Apple-Light Slide Tokens (`45-presentations`)

Compliant tokens adopted for `gitmap present`:

- **Apple-Dark:** canvas `#09090B`, surface `#18181B`, secondary `#27272A`, ink `#F4F4F5`, accent sky `#38BDF8`, accent teal `#2DD4BF`.
- **Apple-Light:** canvas `#F4F4F5`, surface `#FFFFFF`, secondary `#E4E4E7`, ink `#09090B`.
- **Background Grid & Wash:** `32px 32px` technical grid (`rgba(255,255,255,0.035)` dark / `rgba(9,9,11,0.04)` light) + single radial ambient wash (`rgba(56, 189, 248, 0.10)`).
- **Gated Reveal Motion:** `slideEnter`, `staggerReveal`, `ringSweep`, `edgePulse` MUST wrap inside `@media (prefers-reduced-motion: no-preference)`.
- **Explicit Exclusions:** NEVER implement `.squircle-tile:hover { transform: translateY(-3px) }`, `glowShimmer` `36px` chrome shadows, or `.shine-sweep`.

## 3. Interactive Conditional Mind-Map UI Contract (`51-` + `59-`)

- Canvas ground: `#0d0e12`; Node card surface: `#f8fafc`; Node ink: `#181208`; Thin border: `1px solid #e2e8f0`; Node radius: `4px`.
- Connectors: `2px` SVG cubic Bezier paths (`M x1 y1 C mx y1, mx y2, x2 y2`) + `8px` branch endpoint dots using ONLY the closed 6-color set (`#0284c7`, `#059669`, `#b45309`, `#e11d48`, `#dc2626`, `#0891b2`).
- Hover/focus stillness: `transform: none` on every node, toolbar button, and inspector input; focus uses crisp solid `2px` `:focus-visible` outline (`outline-offset: 2px`).
- Peer card cap: Top toolbar / KPI strips capped at `1`, `2`, or `4` cards; `5+` cards rejected.

## 4. Universal Bug Recorder Floating HUD Contract

- Container attribute: `[data-recorder-ui="true"]` excluded from DOM event capture listeners.
- Password/OTP input fields (`type="password"`, `autocomplete="one-time-code"`, `name*=pass|otp|token|secret`) MUST NEVER populate click/change telemetry or CSV export templates.
- Floating HUD provides single-click Start, Pause, Snapshot, and Stop -> Upload ZIP without covering modal submit buttons (`bottom-4 right-4` dockable corner, `z-index` below active browser dialogs).
