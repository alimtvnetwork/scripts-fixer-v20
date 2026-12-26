# 63 — Darkroom Slide Animations, Preview Chrome & Examples

> **/goal** Document the complete `darkroom-slidecraft` animation choreography, 5-layer transition precedence, CSS `@keyframes` catalog, HTML mode flags and JS reduced-motion flatteners, live preview/export chrome, and copyable CSS, JSON, and React reference implementations.
> **/learn** Keep `02-spec/07-design-system/02` through `59` intact; pair this document with [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md), [`61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md), and [`62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md).

**Version:** 1.0.0
**Status:** Active
**AI Confidence:** Production-Ready
**Ambiguity:** None
**Source of Truth:** `darkroom-slidecraft/src/slides/transitions.ts`, `darkroom-slidecraft/src/slides/textAnimations.ts`, `darkroom-slidecraft/src/slides/motionPreferences.ts`, `darkroom-slidecraft/src/slides/transitionOverride.ts`, `darkroom-slidecraft/src/slides/scrubOverride.ts`, `darkroom-slidecraft/src/slides/types/TitleSlide.tsx`, `darkroom-slidecraft/src/slides/controls/`, `darkroom-slidecraft/src/pages/HandoutPage.tsx`, `darkroom-slidecraft/src/slides/exportPptx.ts`, `darkroom-slidecraft/src/index.css`

---

## 1. 5-Layer `resolveSlideTransitionConfig` Precedence

`resolveSlideTransitionConfig(override, deckDefault, extras)` (`darkroom-slidecraft/src/slides/transitions.ts`) merges `durationMs`, `delayMs`, and `easing` **field by field**, clamping numeric timings to `[0, 4000]ms` and resolving `'enter'` and `'exit'` phases independently:

1. **Live Inspector Override (`transitionOverride.ts`):** When `TransitionInspector` pins a value in scope (`scope === 'deck'` or `scopeSlideNumber === slideNumber`), `transitionDurationOverride` / `transitionEasingOverride` (or `transitionExitDurationOverride` / `transitionExitEasingOverride` for `phase: 'exit'`) wins over every authored layer below.
2. **Layer 1 — Per-Slide All-Transition (`slide.content.transitionTiming.{field}`):** Highest authored JSON priority.
3. **Layer 2 — Per-Slide Per-Type (`slide.content.transitionTimingByType[T].{field}`):** Consulted only when `T === effectiveTransition`.
4. **Layer 3 — Deck Per-Type (`deck.transitionTimingByType[T].{field}`):** Deck-level rhythm per transition family.
5. **Layer 4 — Deck-Wide (`deck.transitionTiming.{field}`):** Merged upstream in `SlideDeckPage` via `mergeDeckTiming(deck.transitionTiming, resolveDeckTransitionOverride(presetSettings))` so `/settings` presenter overrides win over `deck.transitionTiming` while still yielding to per-slide overrides.
6. **Layer 5 — Built-In Fallback (`SLIDE_TRANSITION_CONFIG`):** `{ duration: 0.55, ease: [0.22, 1, 0.36, 1] }` (`550ms`, expo-out cubic, no delay).

- **Reduced-Motion Short-Circuit:** If `prefersReducedMotion()` is `true` at resolution time, `resolveSlideTransitionConfig` ignores all durations/easings and returns `{ duration: 0.15, ease: 'linear' }`, preserving `delay` clamped to `Math.min(clamp(rawDelay, 0, 4000) / 1000, 0.05)`.

---

## 2. Slide Variants, `NAMED_EASINGS`, Text Presets & `TitleSlide` Cadence

### 2.1 Slide Transition Variants (`getSlideVariants`)

| Variant | `initial` | `animate` | `exit` |
|---|---|---|---|
| `FadeIn` | `{ opacity: 0 }` | `{ opacity: 1 }` | `{ opacity: 0 }` |
| `SlideIn` | `{ opacity: 0, y: 40 }` | `{ opacity: 1, y: 0 }` | `{ opacity: 0, y: -40 }` |
| `PushIn` | `{ opacity: 0, scale: 0.92 }` | `{ opacity: 1, scale: 1 }` | `{ opacity: 0, scale: 1.04 }` |
| `PushLeft` | `{ opacity: 0, x: fwd ? '8%' : '-8%' }` | `{ opacity: 1, x: 0 }` | `{ opacity: 0, x: fwd ? '-8%' : '8%' }` |
| `PushRight` | `{ opacity: 0, x: fwd ? '-8%' : '8%' }` | `{ opacity: 1, x: 0 }` | `{ opacity: 0, x: fwd ? '8%' : '-8%' }` |

### 2.2 `NAMED_EASINGS` Table

Authors may supply a 4-tuple `[x1, y1, x2, y2]` or any key in `NAMED_EASINGS` (`transitions.ts`):

| Name | Curve Value | Family |
|---|---|---|
| `linear`, `easeIn`, `easeOut`, `easeInOut` | Framer Motion named string | Standard CSS / Framer |
| `expoIn` / `expoOut` / `expoInOut` | `[0.7, 0, 0.84, 0]` / `[0.16, 1, 0.3, 1]` / `[0.87, 0, 0.13, 1]` | Exponential |
| `circIn` / `circOut` / `circInOut` | `[0.55, 0, 1, 0.45]` / `[0, 0.55, 0.45, 1]` / `[0.85, 0, 0.15, 1]` | Circular |
| `backIn` / `backOut` / `backInOut` | `[0.36, 0, 0.66, -0.56]` / `[0.34, 1.56, 0.64, 1]` / `[0.68, -0.6, 0.32, 1.6]` | Anticipation / Overshoot |

### 2.3 `TEXT_ANIMATION_PRESETS` & Per-Block Overrides

`darkroom-slidecraft/src/slides/textAnimations.ts` defines 12 presets resolved via `resolvePreset(nameOrOverride, fallback)` (plus legacy capitalised bridges `FadeIn -> fadeIn`, `Bounce -> bounce`, `SlideUp -> slideUp`, `Stagger -> stagger`):

| Preset Key | Initial State | Animate State & Transition |
|---|---|---|
| `none` | `{ opacity: 1 }` | `{ opacity: 1 }` |
| `fadeIn` | `{ opacity: 0, y: 8 }` | `{ opacity: 1, y: 0, transition: { duration: 0.45, ease: [0.22, 1, 0.36, 1] } }` |
| `slideUp` | `{ opacity: 0, y: 24 }` | `{ opacity: 1, y: 0, transition: { duration: 0.5, ease: [0.22, 1, 0.36, 1] } }` |
| `slideInLeft` / `slideInRight` | `{ opacity: 0, x: -48 \| 48 }` | `{ opacity: 1, x: 0, transition: { duration: 0.5, ease: [0.22, 1, 0.36, 1] } }` |
| `pushLeft` / `pushRight` | `{ opacity: 0, x: -120 \| 120 }` | `{ opacity: 1, x: 0, transition: { duration: 0.6, ease: [0.16, 1, 0.3, 1] } }` |
| `bounce` | `{ opacity: 0, scale: 0.8, y: 20 }` | `{ opacity: 1, scale: 1, y: 0, transition: { type: 'spring', stiffness: 260, damping: 16 } }` |
| `stagger` | `{ opacity: 0, y: 8 }` | `{ opacity: 1, y: 0, transition: { duration: 0.45 } }` (paired with `getContainerVariants`: `staggerChildren: 0.08, delayChildren: 0.15`; default `0.05 / 0.10`) |
| `cinematicCapsules` | `{ opacity: 0, y: 32, scale: 0.92, filter: 'blur(8px)' }` | `{ opacity: 1, y: 0, scale: 1, filter: 'blur(0px)' }` (`duration: 0.55`, `ease: [0.22, 1, 0.36, 1]`, `scale: { type: 'spring', stiffness: 220, damping: 18 }`) |
| `titleSlide` | `{ opacity: 0, scale: 0.94 }` | `{ opacity: 1, scale: 1, transition: { type: 'spring', stiffness: 240, damping: 18, mass: 0.9 } }` |
| `reducedFade` | `{ opacity: 0 }` | `{ opacity: 1, transition: { duration: 0.18, ease: 'linear' } }` |

### 2.4 `TitleSlide` Canonical `DELAY` Schedule

`TitleSlide.tsx` uses explicit per-element delays (`withDelay`, never container stagger) so conditional blocks and `useReducedMotion()` swaps preserve exact rhythm:

| Element | Delay (seconds) | Default Preset |
|---|---|---|
| `glow` (`AmbientBackground` wrapper) | `0.20` | Opacity `0 -> 1` (`0.8s easeOut`; `0s` when reduced) |
| `eyebrow` | `0.25` | `fadeIn` |
| `title` | `0.40` | `titleSlide` |
| `subtitle` | `0.85` | `fadeIn` |
| `capsulesBase` + `capsuleStep * i` | `1.10 + 0.09 * i` | `cinematicCapsules` |

---

## 3. Complete CSS `@keyframes` Catalog

Every pure-CSS `@keyframes` rule in `darkroom-slidecraft/src/index.css` (plus the 3 local keyframes inside `StepsChain3DSlide.tsx`):

| Keyframe Name | Motion & Duration | Consumer Class / Selector |
|---|---|---|
| `ambient-float-a` / `ambient-float-b` | `translate3d(0, -10px, 0)` (`7.5s`) / `translate3d(4px, 8px, 0)` (`9.5s`) infinite | `.ambient-float-a`, `.ambient-float-b` |
| `equation-term-in` | `opacity: 0; translateY(8px)` -> `opacity: 1; translateY(0)` (`320ms`) | `.equation-host .equation-term` |
| `step-bubble-in` | `scale(0.6) -> 1.15 -> 0.96 -> 1` (`520ms` `cubic-bezier(0.34, 1.56, 0.64, 1)`) | `.step-badge-bubble` |
| `step-glow-pulse` | `box-shadow` gold ring `0 -> 6px` (`520ms`) | `.step-badge-bubble` |
| `step-text-slide-in-left` | `translateX(-32px)` -> `0` (`--step-text-duration: 1000ms` expo-out) | `.step-text-slide` |
| `step-badge-radiate` | Breathing outer halo `0 -> 10px` transparent (`2400ms` infinite) | `.step-badge-radiate` |
| `step-reveal-hint-pulse` | Gold dashed/border ring opacity `0.35 <-> 0.85` (`2.4s` infinite) | `.step-row--reveal-hint > button::after` |
| `step-row-lift-in` | `translateY(6px) scale(0.985) -> -1px/1.005 -> 0/1` (`700ms`) | `.step-row[data-motion-variant="lift"][data-state="active"] .step-title` |
| `step-row-slide-in` | `translate3d(-22px, 0, 0) -> 0` (`700ms`) | `.step-row[data-motion-variant="slide"][data-state="active"] .step-title` |
| `step-row-parallax-in` | `perspective(800px) translate3d(0, 4px, -16px) rotateY(-6deg) -> 0` (`720ms`) | `.step-row[data-motion-variant="parallax"][data-state="active"] .step-title` |
| `step-row-swipe` | Background gold/ember sheen `-120% -> 220%` (`900ms`, `120ms` delay) | `.step-row[data-state="active"] .step-title::before` |
| `step-snap-rail-trace` | `width: 0 -> 64px` gold rule (`1100ms`, `250ms` delay) | `.step-row--snap-reveal::after` |
| `webcam-shape-pop` | `scale: 1 -> 0.965 -> 0.985 -> 1.018 -> 1` + gold glow (`360ms`) | `.animate-webcam-shape-pop` |
| `webcam-halo-pulse` | `brightness(1 -> 1.32 -> 1)` + `saturate(1 -> 1.25 -> 1)` (`360ms`) | `.animate-webcam-halo-pulse` |
| `presenter-cam-squiggle` | Periodic idle tilt `-3deg -> 2.5deg -> -1.5deg -> 0` (`6s` infinite) | `.presenter-cam-button[data-state="off"]` |
| `camTrayPulse` | Live ember dot opacity `1 -> 0.45 -> 1` + glow (`8px -> 14px`) | Minimized webcam tray live dot |
| `shimmer-slide` | `translateX(-120%) -> translateX(120%)` (`1.6s`, `0.4s` delay) | `.shimmer-sweep::after` |
| `bounce-in` / `slide-up` / `fade-in` | Scale-bounce (`0.7s`), Y-24px (`0.6s`), opacity (`0.5s`) | `.animate-bounce-in`, `.animate-slide-up`, `.animate-fade-in` |
| `jump-reject-shake` / `jump-confirm-pulse` | Horizontal jiggle (`0.45s`) / gold scale pulse `1.06` (`0.45s`) | `.animate-jump-reject`, `.animate-jump-confirm` |
| `chain3d-detail-in` / `chain3d-ghost-fade` / `chain3d-capsule-in` | `StepsChain3DSlide.tsx` scoped keyframes (`-120px rotateY(8deg)` `620ms`, watermark `700ms`, click capsule stamp `420ms`) | `StepsChain3DSlide` right panel |

---

## 4. HTML Mode Flags & JS Motion Flattening

### 4.1 `<html>` Attribute Mode Flags

| Attribute on `<html>` | Trigger Source | CSS & Runtime Effect |
|---|---|---|
| `data-reduce-motion="true"` | `reducedMotionToggle.ts` (chrome toggle, `?reduceMotion=1`, `localStorage['riseup.reduceMotion']`) | Mirrors `@media (prefers-reduced-motion: reduce)`: sets `--dur-count-fast/slow: 0ms`, collapses keyframe animations to `0.01ms`, preserves `120ms` opacity cross-fades on `[data-state="open|closed"]`, `.lift-hover*`, and `.controller-pill`, and makes `prefersReducedMotion()` return `true`. |
| `data-export-mode="true"` | `HandoutPage.tsx` on mount | Freezes every `*`, `*::before`, `*::after` `animation-duration: 0s` and `transition-duration: 0s` with `animation-fill-mode: forwards`, hides `[data-alignment-guide="true"]` and `[data-preview-alignment-guide="true"]`, print-hardens `[aria-label="Branded strip"]`, and triggers `prefersReducedMotion() === true`. |
| `data-pixel-snap="true"` | `presetSettings.ts` (`pixelSnap: true`) | Freezes CSS animations/transitions to `0s`, forces `translateZ(0)` GPU integer snapping on `header`, integer-rounds `--brand-inset-x`, draws a `1px` gold header bottom marker, and triggers `prefersReducedMotion() === true`. |
| `data-export-cmyk="true"` | `HandoutPage.tsx` when `?cmyk=1` | Applies `filter: saturate(0.86) contrast(1.04) hue-rotate(-2deg)` to `.handout-stage` (both screen and `@media print`) to preview offset CMYK gamut compression. |

### 4.2 JS `flattenVariants` & `flattenTransition` (`motionPreferences.ts`)

Because CSS media/attribute selectors cannot override inline Web Animations API values driven by Framer Motion, `motionPreferences.ts` pairs CSS rules with pure JS transform strippers:

- **`prefersReducedMotion()`:** Returns `true` if `data-export-mode="true"`, `data-pixel-snap="true"`, `data-reduce-motion="true"`, or `window.matchMedia('(prefers-reduced-motion: reduce)').matches` is active.
- **`SAFE_TRANSITION`:** `{ duration: 0.15, ease: 'linear' }` (`150ms` — preserves a legible cross-fade without triggering vestibular motion).
- **`flattenVariants(variants)`:** Clones each variant state without mutating `as const` presets, strips all `TRANSFORM_KEYS` (`x`, `y`, `z`, `rotate`, `rotateX/Y/Z`, `scale`, `scaleX/Y`, `skew`, `skewX/Y`, `filter`), keeps `opacity`, and rewrites `transition` to `SAFE_TRANSITION`.
- **`flattenTransition(t)`:** Returns `{ duration: 0.15, ease: 'linear' }`, clamping `delay` and `delayChildren` to `<= 0.05s` and `staggerChildren` to `0.03s`.

---

## 5. Live Preview, Presenter Chrome & Export Architecture

1. **`ControllerBar` (`src/slides/controls/ControllerBar.tsx`):** Fixed bottom-right (`right: 24, bottom: 24` or draggable via `useDragControls`, persisted in `localStorage['riseup.controller.pos.v1']`). Idles at `0.35` opacity (`48x48` arrow pill) and expands via Framer `layout` (`0.32s` `[0.22, 1, 0.36, 1]`) on hover, pinned mode, or open submenus (`ThemeMenu`, `ShareMenu`, `DeckMenu`, hamburger). Marked `data-print-hide="true"`.
2. **`AnimationScrubber` (`src/slides/controls/AnimationScrubber.tsx`):** Opened via `Shift+S` or `?scrub=1`. Fixed `top-6 right-6` (`340px` wide). Controls: step index slider (`-1..stepCount-1`) via `focusRef`, `Replay entrance`, playback speed chips (`0.25x`, `0.5x`, `1x`, `1.5x`, `2x` routed to `<MotionConfig transition={{ duration: 0.5 / speed }}>` in `SlideStage`), and `STEP_TIMING_PRESETS` override. Ephemeral; closing calls `resetScrubState()`.
3. **`TransitionInspector` (`src/slides/controls/TransitionInspector.tsx`):** Opened via `Shift+R` (`SlideDeckPage.tsx`) or `?inspect=transition`. Tunes `enter` and `exit` durations (`[0, 4000]ms`) and `TRANSITION_EASING_NAMES` independently, scopes to `deck` or `slide` (`scopeSlideNumber`), swaps `TRANSITION_TYPE_NAMES` live, loads/saves `BUILTIN_PRESETS` (`Slick Fade` `320ms`, `Expo Pop` `700ms`, `Snap` `180ms`, `Cinematic` `1100ms`, `Back Bounce` `620ms`) + JSON import/export, and optionally persists to `localStorage['riseup.transitionOverride']`.
4. **`GridOverview` (`src/slides/controls/GridOverview.tsx`):** Toggled via `G` (`Esc` closes). Full-viewport `z-[60]` backdrop rendering `320px`-wide `16:9` scaled slide thumbnails (`TILE_W = 320`).
5. **`ThumbnailStrip` (`src/slides/controls/ThumbnailStrip.tsx`):** Toggled via `T` (`localStorage['riseup.thumbStrip']`). Left-edge `LayoutPanelTop` pill reveals a bottom-center horizontal scroller of `SlidePreview` tiles (`TILE_WIDTH = 200`) that auto-scrolls the active tile into view.
6. **`SlideTocSidebar` (`src/slides/controls/SlideTocSidebar.tsx`):** Toggled via `Ctrl+1` / `Cmd+1` (`localStorage['riseup.tocSidebar']`). Left-edge gold handle opens a `300px` searchable drawer filtering by `1`-based index, `title`, `eyebrow`, or `slideType`.
7. **`ClickRevealExpandPanel` (`src/slides/components/ClickRevealExpandPanel.tsx`):** Stage-level modal (`z-40`) with `layoutId` spring morph (`stiffness: 320, damping: 32, mass: 0.7`), `Tab` / `Shift+Tab` focus trap, `Escape` & backdrop dismissal, focus restoration to the trigger element, and `recordEvent('click-reveal', ...)` analytics.
8. **`HotspotLayer` (`src/slides/components/HotspotLayer.tsx`):** `z-20` overlay mapping percentage coordinates (`x`, `y`, `width`, `height`) to native `<button>` regions (`ghost` or `outline` style), supporting geometric `ArrowUp/Down/Left/Right` + `Home/End` neighbor focus and `expand` > `revealSlide` precedence.
9. **`BrandHeader` Fullscreen Safeguard (`src/slides/components/BrandHeader.tsx`):** Listens to `fullscreenchange` and adds `BANNER_HEIGHT_PX = 64` to `top` for `BANNER_DURATION_MS = 2500` (`transition: top 320ms cubic-bezier(0.22, 1, 0.36, 1)`) so browser fullscreen toast banners never cover the brand logo.
10. **`HandoutPage` (`/handout`) & `exportDeckToPptx` (`src/slides/exportPptx.ts`):**
    - `/handout` mounts all `linearSlides` (plus click-reveals when `?reveals=1`) inside A4 landscape `@page { size: A4 landscape; margin: 0; }` `.handout-page` wrappers with letterboxed `16:9` `.handout-stage` frames, optional cover sheet, 3-zone footer (`presenterName`, `confidentialityLabel`, slide numbers), and `?print=1` / `?cmyk=1` flags.
    - `exportDeckToPptx()` uses `pptxgenjs` to generate editable native PowerPoint shapes and textboxes in the Noir & Gold `PALETTE` with animations statically resolved to final state.

---

## 6. Copyable Reference Examples

### 6.1 Full `:root` + `.slide-stage-ambient` + `.capsule-*` + `@keyframes` CSS Block

```css
:root {
  --background: 0 0% 5%;
  --foreground: 42 100% 96%;
  --surface-1: 0 0% 7%;
  --surface-2: 0 0% 10%;
  --surface-3: 0 0% 14%;
  --border: 42 25% 22%;
  --gold: 40 88% 50%;
  --gold-glow: 42 100% 62%;
  --ember: 14 80% 57%;
  --cream: 42 100% 94%;
  --white: 0 0% 100%;
  --ink: 0 0% 9%;
  --transition-smooth: cubic-bezier(0.22, 1, 0.36, 1);
  --chrome-bg: 0 0% 7%;
  --chrome-fg: 0 0% 98%;
  --chrome-border-strength: 0.22;
}

.slide-stage-ambient {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 0;
  --stage-halo-inner: 38 84% 44% / 0.38;
  --stage-halo-mid: 38 76% 36% / 0.22;
  --stage-halo-outer: 38 60% 24% / 0.10;
  background-image: radial-gradient(
    ellipse 72% 56% at 48% 54%,
    hsl(var(--stage-halo-inner)) 0%,
    hsl(var(--stage-halo-mid)) 28%,
    hsl(var(--stage-halo-outer)) 54%,
    transparent 78%
  );
}

.slide-stage-ambient.with-dot-lattice::after {
  content: "";
  position: absolute;
  inset: 0;
  --stage-dot: var(--gold) / 0.098;
  background-image: radial-gradient(circle at center, hsl(var(--stage-dot)) 1.3px, transparent 2px);
  background-size: 24px 24px;
  mask-image: radial-gradient(
    ellipse 74% 58% at 48% 54%,
    rgba(0, 0, 0, 0.56) 0%,
    rgba(0, 0, 0, 0.385) 45%,
    rgba(0, 0, 0, 0) 84%
  );
}

.capsule {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  padding: 0.5rem 1rem;
  border-radius: 9999px;
  border: 1px solid transparent;
  font-family: 'Ubuntu', 'Inter', sans-serif;
  font-weight: 500;
  font-size: 0.95rem;
}

.capsule-gold {
  background: linear-gradient(135deg, hsl(var(--gold)), hsl(var(--gold-glow)));
  color: hsl(var(--ink));
  border-color: hsl(var(--gold) / 0.9);
}

.capsule-outline {
  background: linear-gradient(180deg, hsl(var(--white) / 0.04), hsl(var(--white) / 0.01));
  color: hsl(var(--cream));
  border-color: hsl(var(--gold) / 0.7);
  border-width: 1.5px;
}

@keyframes step-bubble-in {
  0%   { transform: scale(0.6); opacity: 0.4; }
  55%  { transform: scale(1.15); opacity: 1; }
  80%  { transform: scale(0.96); opacity: 1; }
  100% { transform: scale(1); opacity: 1; }
}

@keyframes shimmer-slide {
  to { transform: translateX(120%); }
}

:root[data-reduce-motion="true"] *,
:root[data-export-mode="true"] *,
:root[data-pixel-snap="true"] * {
  animation-duration: 0.01ms !important;
  transition-duration: 0.01ms !important;
}
```

### 6.2 Multi-Slide Deck JSON (`slides.json` + 5 Contract-Valid Slides)

Manifest `front-end/project/platform-demo/data/slides.json`:

```json
{
  "Name": "Platform Architecture Demo",
  "config": {
    "deckSlug": "platform-demo",
    "presenter": "Platform Team",
    "theme": "bright-gold",
    "preset": "premium",
    "transitionTiming": { "durationMs": 550, "easing": "expoOut" },
    "transitionTimingByType": {
      "PushIn": { "durationMs": 850, "easing": "expoOut" }
    }
  },
  "Slides": [
    { "title": "title", "path": "./slides/01-title.json" },
    { "title": "capabilities", "path": "./slides/02-capabilities.json" },
    { "title": "token-contract", "path": "./slides/03-token-contract.json" },
    { "title": "readiness", "path": "./slides/04-readiness.json" },
    { "title": "latency", "path": "./slides/05-latency.json" }
  ]
}
```

Slide `01-title.json` (`TitleSlide`):

```json
{
  "slideNumber": 1,
  "slideName": "title",
  "slideType": "TitleSlide",
  "transition": "PushIn",
  "textAnimation": "FadeIn",
  "isClickReveal": false,
  "showBrandHeader": true,
  "showPresenterChip": true,
  "ambientBackground": "devtools",
  "content": {
    "eyebrow": "Architecture Briefing",
    "title": "Zero-Drift Slide Runtime",
    "subtitle": "Tokenized surfaces, 22 typed slide contracts, and reduced-motion parity.",
    "capsules": [
      { "text": "1920x1080 Stage", "color": "gold", "icon": "Monitor", "iconBadge": true },
      { "text": "10 Themes", "color": "outline", "icon": "Palette" },
      { "text": "A4 & PPTX Export", "color": "sky" }
    ]
  }
}
```

Slide `02-capabilities.json` (`CapsuleListSlide` with `hoverText` & `expand`):

```json
{
  "slideNumber": 2,
  "slideName": "capabilities",
  "slideType": "CapsuleListSlide",
  "transition": "FadeIn",
  "textAnimation": "Stagger",
  "isClickReveal": false,
  "showBrandHeader": true,
  "showPresenterChip": false,
  "content": {
    "eyebrow": "Core Primitives",
    "title": "Interactive Surface Vocabulary",
    "animations": { "capsules": "cinematicCapsules" },
    "capsules": [
      {
        "text": "HSL Triplets",
        "hoverText": "Inspect Tokens",
        "color": "gold",
        "expand": {
          "eyebrow": "Token Layer",
          "title": "Single-Source HSL Triplets",
          "body": "Every theme overrides bare HSL variables so alpha composition and WCAG AA ink flips stay deterministic.",
          "animation": "morph",
          "labelAnimation": "stagger",
          "capsules": [
            { "text": "bright-gold", "color": "cream" },
            { "text": "github-light", "color": "ink" }
          ]
        }
      },
      { "text": "Motion Parity", "hoverText": "150ms Safe Fade", "color": "violet" },
      { "text": "Live Inspector", "color": "teal" }
    ]
  }
}
```

Slide `03-token-contract.json` (`CodeBlockSlide`):

```json
{
  "slideNumber": 3,
  "slideName": "token-contract",
  "slideType": "CodeBlockSlide",
  "transition": "SlideIn",
  "textAnimation": "FadeIn",
  "isClickReveal": false,
  "showBrandHeader": true,
  "showPresenterChip": false,
  "content": {
    "eyebrow": "Runtime Resolver",
    "title": "5-Layer Transition Resolution",
    "codeLanguage": "typescript",
    "codeSyntax": "shiki",
    "codeShowLineNumbers": true,
    "codeHighlightLines": [2, 3],
    "code": "const cfg = resolveSlideTransitionConfig(\n  slide.content.transitionTiming,\n  deck.transitionTiming,\n  { transition: slide.transition, phase: 'enter' }\n);"
  }
}
```

Slide `04-readiness.json` (`ChecklistSlide`):

```json
{
  "slideNumber": 4,
  "slideName": "readiness",
  "slideType": "ChecklistSlide",
  "transition": "FadeIn",
  "textAnimation": "FadeIn",
  "isClickReveal": false,
  "showBrandHeader": true,
  "showPresenterChip": false,
  "content": {
    "eyebrow": "Release Gate",
    "title": "Deck Verification Checklist",
    "progressColor": "gold",
    "items": [
      { "text": "Zod v5 contract validation green", "detail": "All 22 slide types pass strict boot checks.", "capsule": { "color": "teal", "text": "Schema" } },
      { "text": "Light-theme radial wash verified", "detail": "No flat #ffffff surfaces on github-light or paper-ink.", "capsule": { "color": "gold", "text": "WCAG AA" } },
      { "text": "Reduced-motion parity confirmed", "detail": "CSS 0.01ms collapse aligns with 150ms JS cross-fade.", "capsule": { "color": "violet", "text": "A11y" } }
    ]
  }
}
```

Slide `05-latency.json` (`DataTableSlide`):

```json
{
  "slideNumber": 5,
  "slideName": "latency",
  "slideType": "DataTableSlide",
  "transition": "PushLeft",
  "textAnimation": "FadeIn",
  "isClickReveal": false,
  "showBrandHeader": true,
  "showPresenterChip": false,
  "content": {
    "eyebrow": "Telemetry",
    "title": "Mode Comparison",
    "dataColumns": [
      { "key": "mode", "label": "Mode", "align": "left" },
      { "key": "duration", "label": "Duration", "align": "right" },
      { "key": "easing", "label": "Curve", "align": "left" }
    ],
    "dataRows": [
      { "mode": "Default Slide", "duration": "550ms", "easing": "[0.22, 1, 0.36, 1]", "accent": "gold" },
      { "mode": "Reduced Motion", "duration": "150ms", "easing": "linear", "accent": "ember" },
      { "mode": "Handout Export", "duration": "0ms", "easing": "frozen", "accent": "cream" }
    ]
  }
}
```

### 6.3 Custom Framer Motion + `useReducedMotion` / `prefersReducedMotion` Wrapper Component

```tsx
import { motion, useReducedMotion, type Variants } from 'framer-motion';
import type { ReactNode } from 'react';
import { flattenVariants, prefersReducedMotion } from '@/slides/motionPreferences';
import { resolvePreset, type TextAnimationAuthored, type TextAnimationPreset } from '@/slides/textAnimations';

interface SafeMotionBlockProps {
  animation?: TextAnimationAuthored;
  fallback?: TextAnimationPreset;
  delaySeconds?: number;
  className?: string;
  children: ReactNode;
}

export function SafeMotionBlock({
  animation,
  fallback = 'fadeIn',
  delaySeconds = 0,
  className,
  children,
}: SafeMotionBlockProps) {
  const osReduced = useReducedMotion();
  const isReduced = Boolean(osReduced) || prefersReducedMotion();

  const resolved: Variants = resolvePreset(animation, fallback);
  const safeVariants: Variants = isReduced ? flattenVariants(resolved) : resolved;
  const animateState = (safeVariants.animate ?? {}) as Record<string, unknown>;
  const baseTransition = (animateState.transition ?? {}) as Record<string, unknown>;

  const finalVariants: Variants = {
    ...safeVariants,
    animate: {
      ...animateState,
      transition: {
        ...baseTransition,
        delay: isReduced ? Math.min(delaySeconds, 0.05) : delaySeconds,
      },
    },
  };

  return (
    <motion.div
      variants={finalVariants}
      initial="initial"
      animate="animate"
      exit="exit"
      className={className}
    >
      {children}
    </motion.div>
  );
}
```

---

## Acceptance Criteria

1. **Transition & Timing Completeness:** `resolveSlideTransitionConfig` 5-layer precedence, live inspector override, `[0, 4000]ms` clamping, `SLIDE_TRANSITION_CONFIG` (`550ms`, `[0.22, 1, 0.36, 1]`), all 5 variants, `NAMED_EASINGS`, 12 `TEXT_ANIMATION_PRESETS`, and `TitleSlide` `DELAY` timings match the runtime files verbatim.
2. **CSS `@keyframes` & Mode Flag Fidelity:** Every `@keyframes` rule and HTML mode flag (`data-reduce-motion`, `data-export-mode`, `data-pixel-snap`, `data-export-cmyk`) plus JS `flattenVariants` / `flattenTransition` (`SAFE_TRANSITION = { duration: 0.15, ease: 'linear' }`) are documented accurately.
3. **Preview & Export Coverage:** `ControllerBar`, `AnimationScrubber` (`Shift+S`), `TransitionInspector` (`Shift+R`), `GridOverview` (`G`), `ThumbnailStrip` (`T`), `SlideTocSidebar` (`Ctrl+1`), `ClickRevealExpandPanel`, `HotspotLayer`, `BrandHeader` fullscreen `64px / 2500ms` safeguard, `HandoutPage`, and `exportDeckToPptx` are accurately specified.
4. **Runnable Examples:** Copyable CSS, 5-slide JSON deck, and React `SafeMotionBlock` wrapper conform to Zod v5 contracts and reduced-motion rules.
5. **Hygiene Compliance:** Uses strictly relative paths, UNIX LF endings, and passes markdown heading and forbidden-path linters.

---

## Cross-References

| Reference | Location |
|---|---|
| Design System Index | [`./readme.md`](./readme.md) |
| Darkroom Slide Architecture | [`./60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md) |
| Darkroom Step Slides & 3D Chain | [`./61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md) |
| Darkroom Tokens, Surfaces & Capsules | [`./62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md) |
| Modern Motion & Sliding Interactions | [`./19-modern-motion-and-sliding-interactions.md`](./19-modern-motion-and-sliding-interactions.md) |
| Slide Presenter Inspector & Handouts | [`./44-slide-presenter-inspector-and-handouts.md`](./44-slide-presenter-inspector-and-handouts.md) |
| Spec Authoring Guide | [`../01-spec-authoring-guide/readme.md`](../01-spec-authoring-guide/readme.md) |
