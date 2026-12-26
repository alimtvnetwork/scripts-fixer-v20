# 62 — Darkroom Slide Tokens, Surfaces, Themes & Capsules

> **/goal** Document the complete `darkroom-slidecraft` visual token contract, ambient stage and dot-lattice surfaces, sub-pixel text-weight bevels, 10-theme system, 9-color capsule architecture, brand chrome coupling, layout grid presets, and explicit anti-slop reconciliation rules.
> **/learn** Keep `02-spec/07-design-system/02` through `59` intact; use this specification as the ground-truth runtime token reference alongside [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md), [`27-slide-canvas-and-themes.md`](./27-slide-canvas-and-themes.md), and [`30-slide-palette-type-and-shell.md`](./30-slide-palette-type-and-shell.md).

**Version:** 1.0.0
**Status:** Active
**AI Confidence:** Production-Ready
**Ambiguity:** None
**Source of Truth:** `darkroom-slidecraft/src/index.css`, `darkroom-slidecraft/src/slides/themes.ts`, `darkroom-slidecraft/src/slides/ambientPresets.ts`, `darkroom-slidecraft/src/slides/preset.ts`, `darkroom-slidecraft/src/slides/presetSettings.ts`, `darkroom-slidecraft/src/slides/components/Capsule.tsx`, `darkroom-slidecraft/src/slides/components/BrandHeader.tsx`

---

## 1. `:root` HSL Triplet Token Contract

All base colors in `darkroom-slidecraft/src/index.css` are declared as bare **HSL triplets** (`H S% L%`) so Tailwind utilities and CSS rules can compose alpha values with `hsl(var(--token) / alpha)` without duplicating hex codes.

### 1.1 Semantic, Surface & Brand Palette Tokens

| Token | Default `:root` Value | Resolved Hex / Role |
|---|---|---|
| `--background` | `0 0% 5%` | `#0D0D0D` stage canvas background |
| `--foreground` | `42 100% 96%` | Near-white warm cream primary body ink |
| `--card` / `--card-foreground` | `0 0% 7%` / `42 100% 96%` | Card container surface & ink |
| `--popover` / `--popover-foreground` | `0 0% 8%` / `42 100% 96%` | Overlay / popover surface & ink |
| `--primary` / `--primary-foreground` | `40 88% 50%` / `0 0% 7%` | Brand gold accent & near-black AAA ink |
| `--secondary` / `--secondary-foreground` | `0 0% 12%` / `42 100% 96%` | Secondary UI fill & ink |
| `--muted` / `--muted-foreground` | `0 0% 14%` / `42 25% 75%` | Muted surface & secondary label ink |
| `--accent` / `--accent-foreground` | `14 80% 57%` / `0 0% 7%` | Ember (`#E85D3A`) secondary accent |
| `--destructive` / `--destructive-foreground` | `0 70% 55%` / `0 0% 100%` | Danger border / status |
| `--border` / `--input` / `--ring` | `42 25% 22%` / `0 0% 14%` / `40 88% 50%` | Hairlines, inputs, focus ring |
| `--surface-1` / `--surface-2` / `--surface-3` | `0 0% 7%` / `0 0% 10%` / `0 0% 14%` | 3-tier noir elevation ladder |
| `--gold` / `--gold-glow` | `40 88% 50%` / `42 100% 62%` | Primary brand gold & shimmer highlight |
| `--ember` / `--cream` / `--white` / `--ink` | `14 80% 57%` / `42 100% 94%` / `0 0% 100%` / `0 0% 9%` | Core brand & ink primitives |
| `--slide-bloom` / `--slide-bloom-strength` | `28 75% 11%` / `0.85` | Hero / capsule-cluster radial bloom |
| `--chart-1` .. `--chart-5` | `40 88% 50%`, `14 80% 57%`, `42 100% 84%`, `176 55% 48%`, `265 65% 65%` | 5-stop categorical visualization palette |
| `--dur-count-fast` / `--dur-count-slow` | `900ms` / `1800ms` | `NumberCalloutSlide` count-up durations (`0ms` under reduced motion) |
| `--transition-smooth` / `--radius` | `cubic-bezier(0.22, 1, 0.36, 1)` / `0.75rem` | Default easing curve & base border radius |

### 1.2 Gradients & Shadows

| Token | CSS Declaration | Purpose |
|---|---|---|
| `--gradient-noir` | `radial-gradient(ellipse at top, hsl(40 40% 10%) 0%, hsl(0 0% 5%) 60%)` | Default `body` stage canvas wash |
| `--gradient-gold` | `linear-gradient(135deg, hsl(var(--gold)), hsl(var(--ember)))` | Diagonal gold-to-ember accent fill |
| `--gradient-text-gold` | `linear-gradient(135deg, hsl(var(--gold-glow)), hsl(var(--gold)) 50%, hsl(var(--ember)))` | Gradient headline clip (`text-gold-gradient`) |
| `--shadow-elegant` | `0 30px 80px -20px hsl(0 0% 0% / 0.6)` | Deep floating drawer/modal drop shadow |
| `--shadow-gold` | `0 10px 40px -10px hsl(var(--gold) / 0.45)` | Gold-tinted elevation glow |
| `--shadow-pill` | `0 10px 30px -8px hsl(0 0% 0% / 0.7), 0 0 0 1px hsl(0 0% 100% / 0.06) inset` | Floating pill shadow + 1px inner ring |

---

## 2. Ambient Stage, Dot Lattice, Noise & `ambientPresets`

### 2.1 `.slide-stage-ambient` & `.with-dot-lattice::after`

`SlideStage.tsx` renders `<div aria-hidden="true" className={ambientClass} />` on every slide except `QrMeetingSlide` (which owns its own radial contact-card background).

1. **Base Warm Halo (`.slide-stage-ambient`):** Positioned at `position: absolute; inset: 0; pointer-events: none; z-index: 0`. Uses three HSL-alpha stops:
   - `--stage-halo-inner: 38 84% 44% / 0.38` (`0%`)
   - `--stage-halo-mid: 38 76% 36% / 0.22` (`28%`)
   - `--stage-halo-outer: 38 60% 24% / 0.10` (`54%` fading to `transparent 78%`)
   - Geometry: `radial-gradient(ellipse 72% 56% at 48% 54%, ...)`.
2. **Dot Lattice (`.slide-stage-ambient.with-dot-lattice::after`):** Applied **only** when `slide.slideType === 'StepTimelineSlide' || slide.slideType === 'TitleSlide'`:
   - `--stage-dot: var(--gold) / 0.098`
   - Dot circle: `radial-gradient(circle at center, hsl(var(--stage-dot)) 1.3px, transparent 2px)` tiled with `background-size: 24px 24px`.
   - Radial ellipse mask (`ellipse 74% 58% at 48% 54%`): `rgba(0, 0, 0, 0.56)` at `0%`, `0.385` at `45%`, `0` at `84%` so edges stay clean noir.
3. **Fullscreen Tuning (`:fullscreen`, `:-webkit-full-screen`):**
   - Halo intensifies slightly (`0.42` / `0.24` / `0.11`).
   - Lattice widens to `background-size: 30px 30px` and softens to `--stage-dot: var(--gold) / 0.07` so a 1920+ projection never moires.
4. **Film Grain (`.noise::before`):** Applied on the `SlideStage` wrapper (`overflow-hidden noise`). Injects an inline SVG `<feTurbulence type='fractalNoise' baseFrequency='0.9'/>` `<rect opacity='0.4'/>` at `opacity: 0.04; mix-blend-mode: overlay; pointer-events: none`.

### 2.2 `ambientPresets.ts` (`resolveAmbient`)

`resolveAmbient(slide.ambientBackground)` resolves string shorthands (`AmbientPresetName`) or custom `AmbientBackgroundSpec` objects merged over `DEFAULTS` (`count: 14`, `opacity: 0.05`, `drift: 0.4`, `glow: false`, `parallax: 18`):

| Preset | Icons (`lucide-react`) | Overrides & `accentColors` |
|---|---|---|
| `devtools` | `Code2`, `Terminal`, `GitBranch`, `Github`, `Figma`, `Boxes`, `Cpu`, `Cloud` | `parallax: 22`; `accentColors: { 0: '#007ACC', 4: '#F24E1E' }` |
| `productivity` | `FileText`, `Video`, `MessageSquare`, `Clipboard`, `UserCheck`, `Book`, `GitBranch`, `Users` | Inherits `DEFAULTS` (`count: 14`, `opacity: 0.05`, `drift: 0.4`, `parallax: 18`) |
| `process` | `Compass`, `Target`, `Hammer`, `TrendingUp`, `Workflow`, `Layers`, `Activity`, `Sparkles` | Inherits `DEFAULTS` |
| `minimal` | `Sparkles` | `count: 6`, `opacity: 0.03`, `drift: 0.25` |

If `slide.ambientBackground` is omitted or `false`, `resolveAmbient` returns `null`. `SlideStage` skips `AmbientBackground` for `StepTimelineSlide`, which mounts its own step-rotating ambient icon field (`6` icons at `36–72px`).

---

## 3. Sub-Pixel Text-Weight Bevels & Typography Scale

### 3.1 Text-Weight Shadow Tokens & Opt-Out Surfaces

On dark surfaces, light display glyphs receive a subtle 45-degree sub-pixel bevel defined in `:root` (never hardcoded in components):

| Token | Value | Utility Class |
|---|---|---|
| `--text-shadow-weight-light` | `0.7px 0.7px 0px hsl(0 0% 0% / 0.35), 1.4px 1.4px 4px hsl(0 0% 0% / 0.18)` | `.text-weight` |
| `--text-shadow-weight-light-strong` | `1px 1px 0px hsl(0 0% 0% / 0.40), 2px 2px 6px hsl(0 0% 0% / 0.22), 3px 3px 14px hsl(0 0% 0% / 0.10)` | `.text-weight-strong` |
| `--text-shadow-weight-dark` | `-0.5px -0.5px 0px hsl(0 0% 100% / 0.6), 0.5px 0.5px 1px hsl(220 10% 30% / 0.10)` | `.text-weight-dark` |
| `--text-shadow-weight-dark-strong` | `-0.5px -0.5px 0px hsl(0 0% 100% / 0.7), 1px 1px 2px hsl(220 10% 25% / 0.14), 2px 2px 6px hsl(220 10% 25% / 0.06)` | `.text-weight-dark-strong` |

- **Reduced-Transparency Fallback (`@media (prefers-reduced-transparency: reduce)`):** Drops the soft blur shadows and keeps only the `0.7px` / `1px` / `-0.5px` hairline edge.
- **Auto-Application (`.slide-content`):** Sets `--slide-text-shadow: var(--text-shadow-weight-light)` and applies it to `.slide-content h1`, `.slide-content h2`, and `.slide-content .text-weight-auto`.
- **Mandatory Opt-Out Surfaces (`text-shadow: none`):**
  - Themes: `[data-theme='github-light']`, `[data-theme='paper-ink']`, and `[data-theme='macos-sonoma']` force `text-shadow: none` on `.slide-title-display`, `.slide-title-content`, `.slide-eyebrow`, `.slide-subtitle`, and `--slide-text-shadow: none` inside `.slide-content`.
  - Components: `.slide-content [class*="capsule-"]`, `.slide-content code`, `.slide-content pre`, `.controller-pill`, `.chrome-surface`, and `.text-weight-none`.
  - Brand logo halo: `.brand-logo-shadow` (`drop-shadow(0 2px 8px rgba(0, 0, 0, 0.55))`) is cleared (`filter: none`) on `github-light` and `macos-sonoma`.

### 3.2 Semantic Slide Typography & `titleClassFor(spec)`

| Class | Font & Weight | Sizing & Rhythm | Color & Shadow |
|---|---|---|---|
| `.slide-title-display` | `Ubuntu`, `Inter`, `sans-serif`, `700` | `var(--preset-title-display-size, clamp(2.95rem, 7.08vw, 7.08rem))`, `line-height: 0.95`, `letter-spacing: -0.02em`, `max-width: 92vw` | `titleClassFor(spec)`, `--text-shadow-weight-light-strong` |
| `.slide-title-content` | `Ubuntu`, `Inter`, `sans-serif`, `700` | `var(--preset-title-content-size, clamp(2.83rem, 5.9vw, 5.31rem))`, `line-height: 1.05`, `letter-spacing: -0.02em`, `max-width: 92vw` | `titleClassFor(spec)`, `--text-shadow-weight-light-strong` |
| `.slide-eyebrow` | `Inter`, `sans-serif`, `700` | `1.08rem`, `letter-spacing: 0.35em`, `text-transform: uppercase` | `hsl(var(--gold))`, `--text-shadow-weight-light` |
| `.slide-subtitle` | `var(--preset-body-font, 'Inter', sans-serif)`, `400` | `clamp(1.18rem, 1.89vw, 1.77rem)`, `line-height: 1.5` | `hsl(var(--foreground) / 0.7)`, `--text-shadow-weight-light` |

`darkroom-slidecraft/src/slides/preset.ts` resolves headline color classes deterministically via `resolveTitleStyle(slide)` and `titleClassFor(spec)`:

1. Explicit `slide.titleStyle` (`'cream' | 'gold' | 'gradient' | 'white'`) always wins.
2. Under `deck.preset ?? 'premium'`:
   - `TitleSlide` and `SectionDividerSlide` auto-pick `'white'` (`text-title-white`).
   - `slide.titleShimmer === true` auto-picks `'gold'` (`text-title-gold`) and appends `.shimmer-sweep`.
   - All other slide types auto-pick `'cream'` (`text-title-cream`).
3. `'gradient'` maps to `.text-gold-gradient` (`background: var(--gradient-text-gold); background-clip: text; color: transparent`).

---

## 4. 10-Theme System, Light-Theme Radial Wash & Pinned Chrome

### 4.1 Complete 10-Theme Matrix (`themes.ts`)

`DEFAULT_THEME` is `'bright-gold'`. Calling `applyTheme(id)` sets `data-theme={id}` on `<html>`, clears all `THEME_VAR_KEYS`, applies `preset.vars`, and writes or clears `--preset-display-font`, `--preset-body-font`, and `--preset-mono-font`. External theme JSON overlays (`front-end/themes/<id>/colors.json` and `themes.json`) merge on module initialization only for keys already declared in `preset.vars`.

| Theme ID | Label | Appearance | `--gold` | `--cream` / `--foreground` | `--gradient-noir` / Canvas |
|---|---|---|---|---|---|
| `bright-gold` (default) | Bright Gold | `dark` | `40 96% 48%` (`#f3a502`) | `42 100% 94%` / `42 100% 96%` | `40 40% 10%` -> `0 0% 5%` |
| `noir-gold` | Noir & Gold | `dark` | `43 56% 54%` (`#C9A84C`) | `40 75% 84%` / `40 70% 90%` | `43 30% 9%` -> `0 0% 5%` |
| `vscode-dark` | VS Code Dark+ | `dark` | `207 100% 50%` | `0 0% 83%` / `0 0% 90%` | `207 30% 12%` -> `0 0% 12%` |
| `dracula` | Dracula | `dark` | `265 89% 78%` (`#bd93f9`) | `60 30% 96%` / `60 30% 96%` | `232 14% 22%` -> `231 15% 18%` |
| `monokai` | Monokai | `dark` | `80 76% 53%` (`#a6e22e`) | `60 30% 96%` / `60 30% 96%` | `70 8% 18%` -> `70 8% 14%` |
| `navy-blue` | Navy Blue | `dark` | `188 95% 43%` (`#06b6d4`) | `210 40% 96%` / `210 40% 96%` | `222 40% 18%` -> `222 35% 10%` (Poppins body, JetBrains Mono code, cyan/orange capsules & `--chart-1..5`) |
| `macos-sonoma` | macOS Sonoma | `dark` | `212 100% 50%` (`#007aff`) | `240 7% 97%` / `240 7% 97%` | `240 25% 18%` -> `240 10% 11%` (`--ember: 14 80% 45%`) |
| `windows-11` | Windows 11 | `dark` | `199 100% 69%` (`#60cdff`) | `0 0% 100%` / `0 0% 96%` | `210 15% 16%` -> `0 0% 12%` |
| `github-light` | GitHub Light | `light` | `212 92% 45%` (`#0969da`) | `210 12% 16%` / `210 12% 16%` | Radial cool-blue wash over `hsl(212 40% 97%)` |
| `paper-ink` | Paper & Ink | `light` | `38 80% 30%` (`#8A5A0E`) | `36 25% 12%` / `36 25% 12%` | Radial warm-cream wash over `hsl(42 60% 95%)` |

### 4.2 Non-White Light-Theme Radial Wash Mandate

Light themes **never** render flat `#ffffff` slide sheets (`src/index.css` & `themes.ts`):

- **`github-light`:** `body` applies layered radial washes (`ellipse 90% 60% at 50% 0%` of `hsl(212 60% 94%)` + `ellipse 70% 50% at 50% 100%` of `hsl(210 50% 95%)`) over `hsl(212 40% 97%)`; `--white` remaps to `210 12% 16%` (`#1f2328`), `--gold-glow` remaps to `212 92% 35%`, `--slide-bloom` switches to cool `210 30% 92%` (`strength: 0.55`), and `.metric-accent-*` values darken for `>= 4.5:1` contrast.
- **`paper-ink`:** `body` applies layered warm-cream radial washes (`hsl(42 70% 92%)` top + `hsl(38 65% 93%)` bottom) over `hsl(42 60% 95%)` (`#FAF6EC`); `--white` remaps to `36 25% 12%`, `--gold-glow` remaps to `38 80% 32%`, and `--slide-bloom` switches to `42 60% 90%` (`strength: 0.55`).

### 4.3 Theme Boot Precedence

`getInitialTheme(deckTheme, deckSlug)` resolves in strict descending priority:

1. **`?theme=<id>` URL override** (`getUrlThemeOverride()`) — session-only; does not mutate `localStorage`.
2. **`?testMode=1` + `deckTheme`** (`isTestMode()`, matches `1|true|yes|on` case-insensitive) — deterministic test/audit boot; ignores `localStorage` on read and suppresses `localStorage` writes in `setTheme`.
3. **Per-deck `localStorage`** (`riseup.theme.byDeck.v1[deckSlug]`) — restores the last theme used inside that specific deck.
4. **Global `localStorage`** (`riseup.theme.v1`).
5. **`DEFAULT_THEME`** (`'bright-gold'`).

### 4.4 Permanently Dark Pinned Controller Chrome

Presenter chrome (`ControllerBar`, `ThemeMenu`, `ShareMenu`, `ThumbnailStrip`, `AnimationScrubber`, `TransitionInspector`) lives on an always-dark surface regardless of active slide theme:

- Declared on `:root, [data-theme]` so light themes cannot override:
  - `--chrome-bg: 0 0% 7%`
  - `--chrome-fg: 0 0% 98%`
  - `--chrome-fg-muted: 0 0% 98% / 0.78`
  - `--chrome-fg-subtle: 0 0% 98% / 0.72`
  - `--chrome-border: 0 0% 100% / var(--chrome-divider-strength, 0.12)`
  - `--chrome-hover: 0 0% 100% / 0.08`
- **Per-Palette Hairline Tuning:** Default `--chrome-border-strength: 0.22` and `--chrome-divider-strength: 0.12`; `noir-gold` bumps `--chrome-border-strength` to `0.26`; dimmer-accent themes (`vscode-dark`, `github-light`, `paper-ink`, `macos-sonoma`, `navy-blue`) bump to `--chrome-border-strength: 0.36` and `--chrome-divider-strength: 0.18`.
- **Scope Reset inside `.controller-pill`:** Re-scopes `--foreground: var(--chrome-fg)`, `--muted-foreground: var(--chrome-fg-muted)`, and `--border: var(--chrome-border)`, plus an opaque gradient fallback under `@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px)))`.

---

## 5. 9-Color Capsule System

All 9 colors in `CapsuleColor` (`gold`, `ember`, `cream`, `ink`, `outline`, `violet`, `teal`, `rose`, `sky`) render via `.capsule` (`Ubuntu` 500, `0.95rem`, `rounded-full`, `px-4 py-2`, antialiased):

| Variant | Background Plate (Dark Default) | Foreground Ink (Dark vs Light Theme) | Border & Shadow |
|---|---|---|---|
| `gold` | `linear-gradient(135deg, hsl(var(--gold)), hsl(var(--gold-glow)))` | `hsl(var(--ink))` (`#171717`); `github-light`/`paper-ink`/`macos-sonoma` flip to solid `hsl(var(--gold))` or `hsl(212 100% 45%)` with `#ffffff` | `hsl(var(--gold) / 0.9)` + gold drop shadow |
| `ember` | `linear-gradient(135deg, hsl(22 85% 60%), hsl(28 90% 70%))` (warm amber-shifted to avoid red-on-black) | `hsl(var(--ink))`; `github-light`/`paper-ink`/`macos-sonoma` flip to `hsl(var(--ember))` with `#ffffff` | `hsl(22 85% 60% / 0.9)` |
| `cream` | `hsl(var(--capsule-cream-bg))` (`--cream` on dark; pale chip on light themes) | `hsl(var(--capsule-cream-fg))` (`--ink` on dark; dark ink on light) | `hsl(var(--capsule-cream-border))` |
| `ink` | `hsl(var(--capsule-ink-bg))` (`--surface-2` on dark; solid dark chip on light) | `hsl(var(--capsule-ink-fg))` (`--cream` on dark; white/cream on light) | `hsl(var(--capsule-ink-border))` (`--gold / 0.55` on dark) |
| `outline` | `linear-gradient(180deg, hsl(var(--white)/0.04), hsl(var(--white)/0.01)), var(--capsule-outline-bg)` | `hsl(var(--capsule-outline-fg))` | `1.5px` `hsl(var(--capsule-outline-border))` |
| `violet` | `linear-gradient(135deg, hsl(var(--capsule-violet-start)), hsl(var(--capsule-violet-end)))` (`265 75% 66%` -> `280 80% 72%`) | `0 0% 4%` (dark AA ink on dark themes; `0 0% 100%` on darkened light-theme stops) | `hsl(var(--capsule-violet-start) / 0.9)` |
| `teal` | `linear-gradient(135deg, hsl(176 70% 42%), hsl(168 78% 55%))` | `hsl(var(--ink))` | `hsl(176 70% 42% / 0.9)` |
| `rose` | `linear-gradient(135deg, hsl(var(--capsule-rose-start)), hsl(var(--capsule-rose-end)))` (`340 80% 60%` -> `352 85% 70%`) | `0 0% 4%` (`0 0% 100%` on darkened light-theme stops) | `hsl(var(--capsule-rose-start) / 0.9)` |
| `sky` | `linear-gradient(135deg, hsl(var(--capsule-sky-start)), hsl(var(--capsule-sky-end)))` (`205 85% 55%` -> `195 90% 65%`) | `0 0% 4%` (`0 0% 100%` on darkened light-theme stops) | `hsl(var(--capsule-sky-start) / 0.9)` |

- **WCAG AA Ink Flip:** Gradient capsules (`violet`, `rose`, `sky`) switched on dark themes from white to near-black `0 0% 4%` so every stop clears `>= 4.5:1`; `github-light` and `paper-ink` darken those stops and re-assert `0 0% 100%` white ink.
- **Icon Affordances (`Capsule.tsx`):**
  - `.capsule-icon-badge` (`iconBadge: true`): `1.6em x 1.6em` circular contrast plate (`hsl(var(--ink) / 0.16)` on bright pills; `hsl(var(--white) / 0.10)` inside `.capsule-ink` / `.capsule-outline`). Drops `overflow-hidden` and applies `pl-1.5`.
  - `.capsule-icon-inline` (`iconBadge: false`): `0.9` opacity leading glyph (`margin-right: 0.35em`).
- **Active Step State (`[data-capsule-state="active"] > .capsule-outline`):** Shifts foreground to `hsl(var(--foreground))`, border to `hsl(var(--gold) / 0.55)`, adds a subtle gold top-wash gradient and `0 0 0 1px hsl(var(--gold) / 0.18)` ring, and tints `.capsule-icon-badge` with `hsl(var(--gold) / 0.20)` + `hsl(var(--gold))`.

---

## 6. Brand Chrome Coupling & Layout Grid Presets

### 6.1 Brand Chrome Coupling (`presetSettings.ts` & `BrandHeader.tsx`)

`applyPresetSettings(s)` writes CSS variables directly onto `<html>` (`riseup.presetSettings.v1`):

| CSS Variable | Formula / Bounds | Consumer |
|---|---|---|
| `--brand-logo-scale` | Clamped `[0.6, 1.2]` (`DEFAULT_PRESET_SETTINGS.logoScale = 0.765`, CSS fallback `0.85`) | `BrandHeader` logo `height: calc(64px * var(--brand-logo-scale, 0.85))` & presenter avatar `28px * scale` |
| `--brand-inset-x` | When `autoInsetFromLogo`: `clamp(48, 360, round(218 * logoScale / 0.85))`. Wrapped in `max(48px, safeInset)` unless `pixelSnap` is active | `BrandHeader` left/right padding + `header-anchored` body grid |
| `--brand-inset-y` | `Math.round(136.5 * safeLogoScale)` px (`:root` fallback `116px`) | `BrandHeader` baseline & `.step-timeline-content` / `StepsChain3DSlide` `padding-top` |
| `--body-grid-margin-left` / `right` | `'header-anchored'`: `var(--brand-inset-x)` (plus responsive `bodyGridNudge` `0–8px`) / `auto`. `'centered'`: `auto` / `auto` | `.step-timeline-content` master container (`width: 75%; max-width: 1440px`) |
| `--brand-logo-offset-x/y`, `--brand-chip-offset-x/y`, `--step-timeline-shift-x` | Clamped `[-80, +80]px` (`DEFAULT_PRESET_SETTINGS`: `logoOffsetY: 18`, `chipOffsetY: 18`, others `0`) | Live `translate()` fine-tune offsets in `BrandHeader` & `StepTimelineSlide` |
| `--step-number-size-3d` | `calc(var(--step-number-size, 96px) * ratio)` (`ratio` `[0.25, 1.0]`, default `0.65`) | `StepsChain3DSlide` numeric marker sizing |

### 6.2 Layout Grid Presets & Stage Wrapper

Spacing tokens in `:root`: `--slide-grid-gutter: 2.5rem`, `--slide-grid-padding-x: 6rem`, `--slide-grid-padding-y: 5rem`. Used by `LayoutSlide` (`content.layout`) and any slide opting into `content.gridPreset` via `SlideStage` (`.slide-grid-wrapper`):

| `LayoutGridPreset` | CSS Utility Class | Grid / Flex Definition |
|---|---|---|
| `'split-5-7'` | `.slide-grid-5-7` | `display: grid; grid-template-columns: 5fr 7fr; gap: var(--slide-grid-gutter);` |
| `'split-4-8'` | `.slide-grid-4-8` | `display: grid; grid-template-columns: 4fr 8fr; gap: var(--slide-grid-gutter);` |
| `'split-3-9'` | `.slide-grid-3-9` | `display: grid; grid-template-columns: 3fr 9fr; gap: var(--slide-grid-gutter);` |
| `'split-2-equal'` | `.slide-grid-2-equal` | `display: grid; grid-template-columns: 1fr 1fr; gap: var(--slide-grid-gutter);` |
| `'3-panel'` | `.slide-grid-3-panel` | `display: grid; grid-template-columns: 1fr 1fr 1fr; gap: var(--slide-grid-gutter);` |
| `'12-column'` | `.slide-grid-12-column` | `display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: var(--slide-grid-gutter);` |
| `'card-grid-2x3'` | `.slide-grid-card-2x3` | `display: grid; grid-template-columns: 1fr 1fr; gap: calc(var(--slide-grid-gutter) - 0.5rem);` |
| `'card-grid-3x3'` | `.slide-grid-card-3x3` | `display: grid; grid-template-columns: 1fr 1fr 1fr; gap: calc(var(--slide-grid-gutter) - 0.5rem);` |
| `'centered-hero'` | `.slide-grid-centered` | `display: flex; flex-direction: column; align-items: center; justify-content: center;` |

---

## 7. Explicit Reconciliation with `52`–`59` Anti-Slop Rules

Because `darkroom-slidecraft` is a dedicated 16:9 presentation runtime while [`52-anti-slop-floor.md`](./52-anti-slop-floor.md)–[`59-strictly-avoid.md`](./59-strictly-avoid.md) govern general web applications, forms, and marketing pages, implementers **must** apply the boundary rules below rather than mixing them blindly:

| Mechanism | `darkroom-slidecraft` Slide Decks | General Web UI (`52`–`59`) & `StepsChain3DSlide` |
|---|---|---|
| **Hover Lift (`.lift-hover`, `.lift-hover-subtle`)** | Defined in `src/index.css` for interactive slide `Capsule` triggers (`translateY(-1.5px)`, gold shadow, `brightness(1.04)`) and chrome pill buttons (`translateY(-1px)`). | **Banned** on general buttons, inputs, labels, cards, fact cells, and slider arrows (`59-strictly-avoid.md` mandates `transform: none` on hover/active and only color/border/opacity/box-shadow over `300ms`). Inside slide decks, `StepsChain3DSlide` (`.chain3d-card`) also enforces **click-only zero-hover** (`:hover` omitted; `:focus-visible` ring + click-triggered WAAPI springs only). |
| **Shimmer Sweep (`.shimmer-sweep`)** | Opt-in title highlight (`titleShimmer: true`) playing one-shot `shimmer-slide` (`1.6s`, `0.4s` delay) across `.slide-title-*` elements. | **Banned** on marketing call pairs, form buttons, and cards (`.shine-sweep` explicitly forbidden in `59-strictly-avoid.md`). |
| **Shadow Blur & Glow** | `--shadow-elegant` (`80px`), `--shadow-gold` (`40px`), and `.slide-stage-ambient` warm halo belong strictly to the dark 16:9 stage. | Light-surface UI cards cap `box-shadow` blur at `2px` (`59-strictly-avoid.md`), and light-theme slides (`github-light`, `paper-ink`) drop text bevels and use subtle radial page washes instead of `#ffffff`. |
| **Focus Visibility** | Global `:focus-visible` rule applies `outline: 2px solid hsl(var(--gold)); outline-offset: 2px` with zero delay (`[data-focus-skin]` opts out). | Matches `59-strictly-avoid.md` (`:focus-visible` ring with no delay). |

---

## 8. Curated CSS & Token Usage Examples

```css
/* Token-driven custom slide surface + capsule + zero-hover anti-slop web control */
.my-slide-panel {
  background: hsl(var(--surface-1));
  border: 1px solid hsl(var(--border));
  border-radius: var(--radius);
  padding: var(--slide-grid-padding-y) var(--slide-grid-padding-x);
  color: hsl(var(--foreground));
}

/* Dark-surface heading inherits sub-pixel bevel; light themes opt out automatically */
.my-slide-panel h2 {
  font-family: var(--preset-display-font, 'Ubuntu', 'Inter', sans-serif);
  text-shadow: var(--slide-text-shadow);
}

/* Slide-deck interactive capsule (uses .capsule + .capsule-gold + .lift-hover) */
.my-deck-cta {
  background: linear-gradient(135deg, hsl(var(--gold)), hsl(var(--gold-glow)));
  color: hsl(var(--ink));
  border: 1px solid hsl(var(--gold) / 0.9);
}

/* General web UI button/card governed by 59-strictly-avoid.md: zero hover transform */
.web-ui-card-action {
  background-color: hsl(var(--surface-2));
  border: 1px solid hsl(var(--border));
  color: hsl(var(--foreground));
  transition: background-color 300ms ease, border-color 300ms ease, box-shadow 300ms ease;
}
.web-ui-card-action:hover {
  background-color: hsl(var(--surface-3));
  border-color: hsl(var(--gold) / 0.55);
  transform: none;
}
```

---

## Acceptance Criteria

1. **HSL Triplet Completeness:** All `:root` semantic, surface, brand, chart, shadow, gradient, and text-weight bevel tokens match `darkroom-slidecraft/src/index.css` verbatim with zero hardcoded component hex colors.
2. **Theme Matrix & Boot Precedence:** All 10 `ThemeId` presets, light-theme radial background washes (`github-light`, `paper-ink`), 5-step boot precedence (`?theme=` > `?testMode=1` > per-deck `localStorage` > global `localStorage` > `'bright-gold'`), and permanently dark `.controller-pill` chrome tokens are documented without ambiguity.
3. **Capsule & Chrome Coupling Fidelity:** All 9 `CapsuleColor` variants, WCAG AA `--ink` / `#ffffff` contrast flips, `.capsule-icon-badge` / `[data-capsule-state="active"]` selectors, and `brandInsetX` / `brandInsetY` coupling math (`max(48px, 218px)` and `Math.round(136.5 * safeLogoScale)`) match `Capsule.tsx` and `presetSettings.ts`.
4. **Anti-Slop Boundary Clarity:** Differences between slide-deck `.lift-hover` / `.shimmer-sweep`, `StepsChain3DSlide` click-only zero-hover, and general UI rules in [`59-strictly-avoid.md`](./59-strictly-avoid.md) are explicitly reconciled.
5. **Hygiene Compliance:** Uses strictly relative paths, UNIX LF endings, and passes markdown heading and forbidden-path linters.

---

## Cross-References

| Reference | Location |
|---|---|
| Design System Index | [`./readme.md`](./readme.md) |
| Darkroom Slide Architecture | [`./60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md) |
| Darkroom Step Slides & 3D Chain | [`./61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md) |
| Darkroom Slide Animations, Preview & Examples | [`./63-darkroom-slide-animations-preview-and-examples.md`](./63-darkroom-slide-animations-preview-and-examples.md) |
| Slide Canvas & Themes | [`./27-slide-canvas-and-themes.md`](./27-slide-canvas-and-themes.md) |
| Slide Palette, Type & Shell | [`./30-slide-palette-type-and-shell.md`](./30-slide-palette-type-and-shell.md) |
| Strictly Avoid Guardrails | [`./59-strictly-avoid.md`](./59-strictly-avoid.md) |
| Spec Authoring Guide | [`../01-spec-authoring-guide/readme.md`](../01-spec-authoring-guide/readme.md) |
