# 61 — Darkroom Step Slides & 3D Chain Specification

> **/goal** Provide a complete Blind-AI replication manual for all four step-slide engines in `darkroom-slidecraft` (`StepTimelineSlide`, `StepsChain3DSlide`, `FocusTimelineSlide`, `AdvanceStepSlide`), including shared handles, WAAPI spring math, CSS keyframes, and copyable JSON/TSX/CSS artifacts.
> **/learn** Keep [`02`](./02-design-principles.md)–[`59`](./59-strictly-avoid.md) intact; cross-reference [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md) for stage scaling, Zod contracts, and `SlideDeckPage` input routing.

**Version:** 1.0.0
**Status:** Active
**AI Confidence:** Production-Ready
**Ambiguity:** None
**Source of Truth:** `darkroom-slidecraft/src/slides/types/{StepTimelineSlide,StepsChain3DSlide,FocusTimelineSlide,AdvanceStepSlide}.tsx`, `src/slides/stepTiming.ts`, `src/slides/hooks/useFocusTimeline.ts`, `src/index.css`

---

## 1. Shared Step Contract (`FocusTimelineHandle`, `StepSpec`, Sound)

All four step-slide engines share one imperative navigation contract so `SlideDeckPage.tsx` and `PresenterPage.tsx` treat every step sequence uniformly.

### 1.1 `useFocusTimeline` & `FocusTimelineHandle`

Defined in `darkroom-slidecraft/src/slides/hooks/useFocusTimeline.ts`:

```ts
export interface FocusTimelineHandle {
  tryAdvance: (dir: 'forward' | 'backward') => boolean;
  setStep?: (index: number) => void;
  getStep?: () => number;
  getStepCount?: () => number;
  replay?: () => void;
}
```

- **Boundary Short-Circuit:** `SlideDeckPage.next()` and `prev()` invoke `focusRef.current?.tryAdvance(dir)` before advancing `linearSlides`. Returning `true` consumes the press internally; returning `false` at step `0` (backward) or `total - 1` (forward) hands navigation back to the deck.
- **Scrubber Integration:** `AnimationScrubber` uses optional `setStep(idx)` (`-1` resets `StepTimelineSlide` to pre-reveal), `getStep()`, `getStepCount()`, and `replay()`.

### 1.2 `StepSpec` & `Step3DDescription`

Defined in `darkroom-slidecraft/src/slides/types.ts` and validated by `darkroom-slidecraft/src/slides/contracts.ts`:

| Field | Type | Used By | Notes |
|---|---|---|---|
| `label` | `string` (min 1) | All 4 engines | Short eyebrow/pill (`"Step 1"`). |
| `title` | `string` (min 1) | All 4 engines | Primary step heading. |
| `subtitle` | `string?` (req. on `StepTimeline` / `3D` / `Focus` / `Advance` per Zod) | All 4 engines | One-line caption under `title`. |
| `description` | `string \| Step3DDescription` | All 4 engines | String prose in `StepTimelineSlide` / `FocusTimelineSlide` / `AdvanceStepSlide`; `{ title?, bullets?: string[1..6], meta?, body? }` in `StepsChain3DSlide`. |
| `capsule` | `CapsuleSpec?` | All 4 engines | Supporting badge (`color` + `text`). |
| `cta` | `StepCtaSpec?` | `StepTimelineSlide` | `{ text, href?, revealSlide?, variant?: 'gold' \| 'outline' }`. |
| `revealSlide` / `expand` / `revealLabel` | `ClickRevealTrigger` | `StepTimelineSlide` | Opt-in click-reveal; `expand` wins over `revealSlide`. |
| `leftOffsetPx` / `rightOffsetPx` / `topOffsetPx` | `number?` | `StepTimelineSlide` | Clamped `[0, 80]`, `[0, 160]`, `[-160, 160]`. |
| `enter` / `exit` | `StepAnimOverride?` | `StepTimelineSlide` | `{ durationMs?: 0..4000, delayMs?: 0..4000, easing?, offsetPx?: -200..200 }`. |
| `revealMode` | `'fade' \| 'slide' \| 'pushLeft' \| 'timelineLand'` | `StepTimelineSlide` | Orthogonal row entrance shape. |

### 1.3 Sound Triggers (`slideSound.play`)

- **`StepTimelineSlide` & `StepsChain3DSlide`:** Fire `slideSound.play(kind ?? 'whoosh', volume ?? 0.6)` on focus change, skipping the initial `active === 0` mount via a `skippedInitialFocusSound` / `skippedInitial` ref so opening the slide never double-fires audio.
- **`StepTimelineSlide` CTA / Click-Reveal:** Fires `slideSound.play('click', 0.18)` before opening `href`, calling `onOpenExpand`, or navigating to `revealSlide`.
- **`AdvanceStepSlide`:** Defaults to `{ on: 'focus', kind: 'whoosh', volume: 0.45 }` and plays on every `focusIndex` change including initial arrival.

---

## 2. Engine 1 — `StepTimelineSlide`

`StepTimelineSlide` (`darkroom-slidecraft/src/slides/types/StepTimelineSlide.tsx`) presents 3–6 steps in a vertical timeline beside a synchronized right detail panel.

### 2.1 Layered Stage Geometry & Controls

1. **Layer 0 (`AmbientBackground`):** Rotates a 6-icon slice (`AMBIENT_PER_STEP = 6`, `sizeRange = [36, 72]`) from the 12-icon `STEP_AMBIENT_POOL` (`Code2`, `Terminal`, `GitBranch`, `Github`, `Figma`, `Boxes`, `Container`, `Cpu`, `Cloud`, `Database`, `Braces`, `Bug`) or `slide.ambientBackground` preset, overridden when `content.stepAmbient` supplies `iconPool` or explicit `positions[]`.
2. **Layer 1 (Ghost Numeral Watermark):** `01`–`0N` positioned at `right: max(2vw, calc((100vw - 1440px) / 2 + 1rem))`, `top: 22vh`, `fontSize: clamp(18rem, 30vw, 36rem)`, `color: hsl(var(--gold) / 0.045)`, alternating entrance (`i % 3 === 0` `fade`, `1` `slide-right`, `2` `slide-up`) over `1.2s` `[0.19, 1, 0.22, 1]`.
3. **Layer 2 (`.step-timeline-content`):** `w-[75%] max-w-[1440px]` anchored via `marginLeft: var(--body-grid-margin-left, auto)`, `marginRight: var(--body-grid-margin-right, auto)`, `paddingTop: var(--brand-inset-y, 116px)`. Header (`eyebrow` + `title`) supports horizontal `content.headerOffsetPx` (`[-160, 160]`), vertical `content.topOffsetPx` (`[-160, 160]`), and `--step-timeline-shift-x`.
4. **Autoplay Toggle & Progress Pill:** Play/Pause icon button (`h-7 w-7 rounded-full`, `P` shortcut, `STEP_INTERVAL_MS = 2200`, manual interaction pause `PAUSE_MS = 6000`) beside a `Step NN of MM` pill whose digit swaps vertically (`y: 8 -> 0 -> -8`, `220ms`).
5. **Two-Column Grid (`.step-timeline-grid`):** `grid-cols-1 lg:grid-cols-[minmax(0,560fr)_minmax(0,800fr)]` (`gap-10 xl:gap-14`, `items-center`), promoted to full two-column ratio in `:fullscreen` or when `wideStage` (`width >= 1180 && height >= 680`).

### 2.2 Left Rail, Badges & Zero-Reflow Step Rows

- **Three Stacked Vertical Rails (`left-[14px] top-2 w-px`):**
  1. Base dim rail (`bg-gold/20`, `scaleY` `0 -> 1` over `0.8s`).
  2. Active gold glow rail (`bg-gold shadow-[0_0_8px_hsl(var(--gold)/0.6)]`), height interpolating cleanly across `active`.
  3. Hover-preview rail (`data-timeline-hover-rail="true"`, `bg-cream/55`), hidden when `hoveredIndex == null || hoveredIndex === active`.
- **Step Marker Badge:** Active row renders `h-9 w-9 bg-gold text-ink step-badge-bubble step-badge-radiate`; completed rows (`active >= 0 && i < active`) render `h-7 w-7 bg-gold/30 text-gold border-gold/50` with `<Check />`; upcoming rows render transparent `h-7 w-7 border-gold/30`.
- **Zero-Reflow Row Slot:** `.step-row` locks `min-height: calc(var(--step-title-active) * 1.05)` so transitioning between `--step-title-far`, `--step-title-adjacent`, and `--step-title-active` never reflows sibling rows.
- **Distance Depth Attributes (`data-state`):**

| `data-state` | Distance | Opacity Token | Blur | Title Size Token |
|---|---|---|---|---|
| `active` | `0` | `--step-opacity-active` (`1`) | `0px` | `--step-title-active` (`clamp(2.93rem, 5.46vw, 4.88rem)`) |
| `adjacent` | `1` | `--step-opacity-adjacent` (`0.55`) | `1.2px` | `--step-title-adjacent` (`clamp(1.95rem, 2.86vw, 2.6rem)`) |
| `far` | `>= 2` | `--step-opacity-far` (`0.30`) | `2.5px` | `--step-title-far` (`clamp(1.46rem, 2.08vw, 1.95rem)`) |

- **Deterministic Motion Variant Rotation (`data-motion-variant`):** `stepMotionVariant(i)` rotates `lift` -> `slide` -> `parallax` (`i % 3`), activating `.step-row[data-motion-variant="…"][data-state="active"] .step-title` plus the `.step-title::before` one-shot `900ms` gold/ember swipe (`step-row-swipe`).

### 2.3 `stepTiming.ts` Presets, `revealMode` & Right Detail Panel

`darkroom-slidecraft/src/slides/stepTiming.ts` resolves row entrance and exit timing with a 4-tier precedence chain:

1. `step.enter` / `step.exit` (highest priority)
2. `content.stepTiming.enter` / `content.stepTiming.exit`
3. `content.stepTiming.preset` (`stepTiming` string or `{ preset }`)
4. Default preset `'smooth'`

| Preset | Enter (`durationMs`, `ease`) | Exit (`durationMs`, `ease`) |
|---|---|---|
| `instant` | `0ms`, `'linear'` | `0ms`, `'linear'` |
| `snappy` | `220ms`, `[0.22, 1, 0.36, 1]` | `180ms`, `[0.22, 1, 0.36, 1]` |
| `smooth` | `480ms`, `[0.16, 1, 0.3, 1]` | `320ms`, `[0.16, 1, 0.3, 1]` |
| `cinematic` | `900ms`, `[0.16, 1, 0.3, 1]` | `600ms`, `[0.16, 1, 0.3, 1]` |
| `dramatic` | `1400ms`, `[0.16, 1, 0.3, 1]` | `900ms`, `[0.16, 1, 0.3, 1]` |

- **Cascade Order:** `baseDelayMs` (default `300`, clamped `[0, 4000]`) + `i * staggerMs` (default `180`, clamped `[0, 2000]`). After `stepRevealDelayMs(c.stepTiming, total - 1) + 500`, `active` transitions from `-1` (pre-reveal) to `0`.
- **Orthogonal `revealMode`:**
  - `'fade'`: opacity `0 -> 1` (`initialX = 0`).
  - `'slide'`: `initialX = -24 -> 0` (legacy default when `leftOffsetPx === 0`).
  - `'pushLeft'`: `initialX = +24 -> 0`.
  - `'timelineLand'`: `initialX = -(max(leftOffsetPx, 24) + 32) -> 0` over `1.1s` `[0.16, 1, 0.3, 1]` with `.step-row--snap-reveal` `64px` gold trace underline (default when `leftOffsetPx > 0` unless `step.enter.durationMs === 0`).
- **Interaction-Aware Right Detail Panel:** `focusedIndex = hoveredIndex ?? (active < 0 ? 0 : active)`. Keyed by `${focusedIndex}-${lastInteraction}` inside `<AnimatePresence mode="wait">`:
  - `'click'` (also keyboard arrows): spring snap `y: 22 -> 0`, `scale: 0.985 -> 1` (`stiffness: 420, damping: 30/28, mass: 0.7`), `opacity: 320ms`, `blur(4px -> 0)` in `180ms`.
  - `'hover'`: light preview `x: -16 -> 0` (`240ms`), `opacity: 220ms`, `blur(2px -> 0)` (`180ms`).
  - `'auto'`: cinematic glide `x: -48 -> 0`, `y: 14 -> 0`, `1.0s` `[0.19, 1, 0.22, 1]`, `blur(6px -> 0)` in `0.7s`.
  - Inner stagger: white eyebrow (`+0.05s`) -> `56px` gold rule (`+0.18s`) -> description (`+0.28s`) -> optional `<Capsule />` (`+0.26s`) -> explicit `step.cta` or auto-rendered click-reveal pill (`+0.38s`).

---

## 3. Engine 2 — `StepsChain3DSlide`

`StepsChain3DSlide` (`darkroom-slidecraft/src/slides/types/StepsChain3DSlide.tsx`) renders 2–8 steps in a true 3D perspective stage driven by the Web Animations API (WAAPI) with **zero layout-property animation** (`transform`, `opacity`, `filter`, and `boxShadow` only).

### 3.1 Perspective Depth Tiers (`STEPS_CHAIN_3D_DEPTH`)

Container applies `perspective: 1200px`, `perspectiveOrigin: "${railLeftPx}px center"`, `transformStyle: 'preserve-3d'`, `isolation: 'isolate'`. Cards scale around `transformOrigin: "${railLeftPx}px center"` so numeric markers stay locked to the rail axis:

| Tier | Distance | `scale` | `translateZ` | `blur` | `opacity` |
|---|---|---|---|---|---|
| `active` | `0` | `1.00` | `0px` | `0px` | `1.00` |
| `adjacent` | `1` | `0.85` | `-60px` | `0.5px` | `0.55` |
| `distant` | `>= 2` | `0.70` | `-140px` | `1.2px` | `0.30` |

Layout defaults (`content.layout`, clamped): `markerSize = 72` (`[32, 120]`), `railOffset = 8` (`[0, 48]`), `textGap = 8` (`[0, 64]`), `rowSpacing = 20` (`[0, 80]`), `railLeftPx = markerSize / 2`, `railTopPx = railBottomPx = markerSize / 2`.

### 3.2 WAAPI Spring Physics, Revolver Tilt & Traveling Light Pulse

1. **60fps Spring Integrator (`sampleSpringProgress`):** Integrates `F = -k(x - 1) - cv` with default `{ damping: 14, stiffness: 180, mass: 1 }`, `FRAME_MS = 1000 / 60`, `SETTLE_EPSILON = 0.001`, capped at `1200ms`, producing `SPRING_CURVE`.
2. **Cause-Tagged Emphasis Envelope (`causeRef`):**
   - `'click'`: `cardOvershoot: 0.06`, `markerOvershoot: 0.30`, `tiltDeg: 5`
   - `'keyboard'` / `'controller'`: `cardOvershoot: 0.04`, `markerOvershoot: 0.25`, `tiltDeg: 4`
   - `'programmatic'`: `cardOvershoot: 0.03`, `markerOvershoot: 0.18`, `tiltDeg: 3`
3. **Chain Revolver Tilt:** `chainRef` animates `rotateX(0deg) -> rotateX(${tiltDeg}deg) [0.45] -> rotateX(0deg)` over `SPRING_DURATION_MS`.
4. **Card Depth & Flourish Layers:**
   - `visualRefs[i]` animates `translate3d(0, 0, z) scale(s)` + `opacity` + `blur` along `SPRING_CURVE` (`easing: 'linear'`), adding `+cardOvershoot * sin(PI * t)` when becoming active.
   - `cardRefs[active]` layers a `460ms` click-only variant (`FadeIn`, `SlideIn`, `PushLeft`, `PushRight`, `PushIn`) plus a `320ms` deterministic `stepMotionVariant(active)` (`lift`, `slide`, `parallax`), cancelling inline styles on `.finished`.
5. **Delayed Marker Bubble (`+80ms` default):** `markerRefs[i]` runs `markerSpring` (`delayMs: 80` `[0, 600]`, `overshoot: 0.25` `[0, 1]`) scaling `0.85 -> 1 + overshoot -> 1.0` for becoming-active and `1.0 -> 0.85` for becoming-inactive.
6. **Traveling Vertical Light Pulse & `320ms` Ignite Flash:**
   - Rail (`zIndex: 0`, `width: 2px`, `bg-[hsl(var(--gold)/0.18)]`) sits behind `travelPulseRef` (`zIndex: 1`, `width: 4px`, `height: 28px`, vertical gold gradient + glow), which sits behind `card` (`zIndex: 2`) and `marker` (`zIndex: 3`).
   - Pulse travels from `fromY` to `toY` (measured marker centers), arriving at `peakAtMs = markerSpring.delayMs + markerSpring.durationMs * 0.5` (`pulseDuration = peakAtMs + 140ms`), triggering a `320ms` `boxShadow` ignite flash on `toMarker` at `igniteAtMs`.

### 3.3 Strict Click-Only, Zero-Hover Policy & Autoplay Override

- **No Hover States:** `.chain3d-card` explicitly bans hover transitions/highlights; only `:focus-visible` renders a `3px` noir + `6px` gold ring.
- **No Internal Timer:** `StepsChain3DSlide` never starts an autoplay interval. `SlideDeckPage.tsx` calls `stopAutoplay()` whenever `slide.slideType === 'StepsChain3DSlide'` and blocks `e.repeat` on `Enter` / `ArrowRight` / `Space` / `ArrowLeft` / `Backspace`.
- **Roving Tabindex & Keyboard Rove:** Only the active card has `tabIndex={0}`; siblings use `tabIndex={-1}`. Focused arrow keys (`ArrowDown/Right`, `ArrowUp/Left`, `Home`, `End`, `Enter`/`Space`) call `e.stopPropagation()` and update focus via `requestAnimationFrame`.
- **Right Detail Panel & Staggered Pill Bullets:** Anchored with a `rgba(243, 165, 2, 0.20)` ghost numeral (`chain3d-ghost-fade` `700ms`), `chain3d-detail-in` (`-120px` + `rotateY(8deg) -> 0` over `620ms`), and `deriveBullets()` pills cycling `['gold', 'ember', 'cream', 'outline']` with `chain3d-capsule-in` (`420ms`, `260 + i * 90ms` delay) on `'click'` causes only.
- **Dev Overlays:** `Shift+D` (`SpringDebugOverlay` Gantt), `Shift+I` (`SpringInspector` sliders for `delayMs`, `overshoot`, `damping`, `stiffness`, `mass`), `Shift+M` (cycle `'auto' | 'full' | 'reduced'` motion pill), `Shift+L` / `#centerlines` (SVG rail-vs-marker delta HUD).

---

## 4. Engines 3 & 4 — `FocusTimelineSlide` & `AdvanceStepSlide`

### 4.1 `FocusTimelineSlide` (3/5-Step Windowed Carousel)

Defined in `darkroom-slidecraft/src/slides/types/FocusTimelineSlide.tsx`:

- **Window Geometry:** `half = content.windowSize === 5 ? 2 : 1` (default `3`-step window). Supports `direction: 'horizontal' | 'vertical'`.
- **Track & Dots:** Top status pill (`Step {focusIndex + 1} / {total}` with pulsing gold dot), clickable dot buttons (`w-6 bg-gold` when focused, `w-2.5 bg-gold/70` passed, `bg-gold/20` upcoming), and animated `h-px` / `w-px` progress track animating to `(focusIndex / (total - 1)) * 100%` over `500ms`.
- **Slot Transforms:** Off-window (`Math.abs(offset) > half`) collapses to `opacity: 0, scale: 0.6, x/y: ±240, pointerEvents: 'none'`; neighbors sit at `opacity: 0.35, scale: 0.78`; hero sits at `opacity: 1, scale: 1` (`480ms` `[0.22, 1, 0.36, 1]`).
- **Description Reveal:** `FocusStepCard` keeps neighbor descriptions collapsed (`opacity: 0, height: 0`) and reveals the focused card's description with a `200ms` delay (`opacity: 300ms`, `height: 320ms`).

### 4.2 `AdvanceStepSlide` (Vertical Camera-Dolly Reel)

Defined in `darkroom-slidecraft/src/slides/types/AdvanceStepSlide.tsx`:

- **Camera Reel:** Full-viewport stacked frames inside a reel translating `animate={{ y: "${-focusIndex * 100}%" }}` via `{ type: 'spring', stiffness: 90, damping: 20, mass: 1 }`. Fixed deck header (`top-12 left-12 z-20`) and right-edge vertical dot column (`right-8 top-1/2`) stay pinned outside the dolly.
- **Frame Visual States (`STATE_VISUALS`):**

| `FrameState` | Distance | `scale` | `opacity` | Transition |
|---|---|---|---|---|
| `far-prev` / `far-next` | `< -1` / `> 1` | `0.65` | `0` | `550ms` `[0.22, 1, 0.36, 1]` |
| `prev` / `next` | `-1` / `+1` | `0.78` | `0.40` | `550ms` `[0.22, 1, 0.36, 1]` |
| `active` | `0` | `1.00` | `1.00` | Spring `{ stiffness: 220, damping: 22 }` |

- **`FrameText` Micro-Stagger Timings (seconds):**
  1. `Step NN / MM` eyebrow (`fadeUp`, delay `0.55s`, `y: 8 -> 0`)
  2. Display title `7.5rem`–`11rem` (`fadeBlurUp`, delay `0.62s`, `blur(6px -> 0)`, `450ms`)
  3. `88px x 2px` gold rule (`ruleGrow`, delay `0.78s`, `width: 0 -> 88`, `350ms`)
  4. Subtitle (`fadeUp`, delay `0.88s`)
  5. Description (`fadeUp`, delay `0.96s`)
  6. Top-right capsule (`top-12 right-12`, delay `0.92s`, `300ms`)

---

## 5. Copyable Artifacts (JSON, TSX, CSS)

### 5.1 Deck Slide JSON — `03-process.json` (`StepTimelineSlide`)

```json
{
  "slideNumber": 3,
  "slideName": "process",
  "slideType": "StepTimelineSlide",
  "transition": "SlideIn",
  "textAnimation": "SlideUp",
  "enabled": true,
  "isClickReveal": false,
  "showBrandHeader": true,
  "showPresenterChip": true,
  "brandStrip": false,
  "titleStyle": "white",
  "titleShimmer": false,
  "sound": { "on": "focus", "kind": "whoosh", "volume": 0.6 },
  "content": {
    "eyebrow": "How we work",
    "title": "Engagement Process",
    "headerOffsetPx": 8,
    "stepAmbient": {
      "count": 5,
      "opacity": 0.05,
      "drift": 0.5,
      "parallax": 22,
      "sizeRange": [40, 78],
      "positions": [
        { "icon": "vscode",      "top": 22, "left": 78, "size": 64, "accent": "#007ACC", "float": true },
        { "icon": "database",    "top": 36, "left": 92, "size": 52 },
        { "icon": "boxes",       "top": 62, "left": 88, "size": 56 },
        { "icon": "github-mark", "top": 78, "left": 70, "size": 60, "accent": "#FFFFFF", "float": true },
        { "icon": "code2",       "top": 88, "left": 92, "size": 44 }
      ]
    },
    "steps": [
      {
        "label": "Step 1",
        "title": "Discovery",
        "subtitle": "Listen, audit, align",
        "description": "Two-week intake — stakeholder interviews, asset audit, alignment workshop. We leave with a one-page brief signed by everyone in the room.",
        "capsule": { "text": "Week 1", "color": "gold" },
        "revealLabel": "See discovery details",
        "expand": {
          "eyebrow": "Phase 01",
          "title": "Discovery",
          "body": "Stakeholder interviews, asset audit, and an alignment workshop. We leave with a one-page brief signed by everyone in the room.",
          "capsules": [
            { "text": "Interviews", "color": "gold" },
            { "text": "Asset audit", "color": "ember" },
            { "text": "Workshop", "color": "cream" }
          ]
        }
      },
      {
        "label": "Step 2",
        "title": "Strategy",
        "subtitle": "Frame the bet",
        "description": "We narrow to a single, measurable bet. One page, one team, one number to move.",
        "capsule": { "text": "Week 2-3", "color": "ember" },
        "revealSlide": 4,
        "revealLabel": "Open strategy page"
      },
      {
        "label": "Step 3",
        "title": "Build",
        "subtitle": "Ship in increments",
        "description": "Two-week increments, demo every Friday. Each increment must be shippable on its own.",
        "capsule": { "text": "Week 4-8", "color": "cream" }
      },
      {
        "label": "Step 4",
        "title": "Scale",
        "subtitle": "Compound the wins",
        "description": "Ongoing optimisation, expansion into adjacent surfaces, and quarterly review against the original bet.",
        "capsule": { "text": "Ongoing", "color": "outline" }
      }
    ]
  }
}
```

### 5.2 Deck Slide JSON — `04-process-3d.json` (`StepsChain3DSlide`)

```json
{
  "slideNumber": 4,
  "slideName": "process-3d",
  "slideType": "StepsChain3DSlide",
  "transition": "FadeIn",
  "textAnimation": "SlideUp",
  "enabled": true,
  "isClickReveal": false,
  "showBrandHeader": true,
  "showPresenterChip": true,
  "brandStrip": false,
  "titleStyle": "white",
  "titleShimmer": false,
  "sound": { "on": "focus", "kind": "whoosh", "volume": 0.6 },
  "content": {
    "eyebrow": "How we work",
    "title": "Engagement Process — Cinematic",
    "steps": [
      {
        "label": "Step 1",
        "title": "Discovery",
        "subtitle": "Listen, audit, align",
        "capsule": { "text": "Week 1", "color": "gold" },
        "description": {
          "title": "Discovery & alignment",
          "bullets": ["Stakeholder interviews", "System audit", "Written brief", "Framed the bet"],
          "meta": "Week 1"
        }
      },
      {
        "label": "Step 2",
        "title": "Strategy",
        "subtitle": "Frame the bet",
        "capsule": { "text": "Week 2-3", "color": "ember" },
        "description": {
          "title": "Strategy & architecture",
          "bullets": ["Sequenced plan", "Sharpest increments", "Compound outcome"],
          "meta": "Week 2-3"
        }
      },
      {
        "label": "Step 3",
        "title": "Build",
        "subtitle": "Ship in increments",
        "capsule": { "text": "Week 4-8", "color": "cream" },
        "description": {
          "title": "Build in the open",
          "bullets": ["Working software weekly", "Tight feedback loops", "Transparent metrics", "No demo-day surprises"],
          "meta": "Week 4-8"
        }
      },
      {
        "label": "Step 4",
        "title": "Scale",
        "subtitle": "Compound the wins",
        "capsule": { "text": "Ongoing", "color": "outline" },
        "description": {
          "title": "Scale & compound",
          "bullets": ["Operate, measure, refine", "Sharper releases", "Quarterly compounding"],
          "meta": "Ongoing"
        }
      }
    ]
  }
}
```

### 5.3 TSX Step-Row & WAAPI Spring Driver Snippets

```ts
interface SpringConfig {
  damping: number;
  stiffness: number;
  mass: number;
}

const SPRING: SpringConfig = { damping: 14, stiffness: 180, mass: 1 };
const FRAME_MS = 1000 / 60;
const SETTLE_EPSILON = 0.001;

export function sampleSpringProgress(cfg: SpringConfig = SPRING): number[] {
  const { stiffness: k, damping: c, mass: m } = cfg;
  let x = 0;
  let v = 0;
  const target = 1;
  const out: number[] = [0];
  const maxFrames = Math.ceil(1200 / FRAME_MS);
  for (let i = 0; i < maxFrames; i++) {
    const dt = FRAME_MS / 1000;
    const a = (-k * (x - target) - c * v) / m;
    v += a * dt;
    x += v * dt;
    out.push(x);
    if (Math.abs(v) < SETTLE_EPSILON && Math.abs(target - x) < SETTLE_EPSILON) break;
  }
  out.push(1);
  return out;
}

export const STEPS_CHAIN_3D_DEPTH = {
  active:   { scale: 1.00, translateZ:    0, blur: 0,   opacity: 1.00 },
  adjacent: { scale: 0.85, translateZ:  -60, blur: 0.5, opacity: 0.55 },
  distant:  { scale: 0.70, translateZ: -140, blur: 1.2, opacity: 0.30 },
} as const;
```

```tsx
<motion.div
  role="listitem"
  aria-setsize={total}
  aria-posinset={i + 1}
  initial={{ opacity: 0, x: initialX, y: enterOffsetY }}
  animate={{ opacity: 1, x: 0, y: 0 }}
  exit={exitOffsetY !== 0 ? { opacity: 0, y: exitOffsetY } : undefined}
  transition={enterTiming}
  className={`step-row${isTimelineLand ? ' step-row--snap-reveal' : ''}`}
  data-state={stateAttr}
  data-motion-variant={stepMotionVariant(i)}
  data-reveal-mode={resolvedRevealMode}
>
  <button type="button" onClick={() => handleStepClick(i)} aria-current={isActive ? 'step' : undefined}>
    <div
      key={isActive ? `active-${i}-${active}` : `chip-idle-${i}`}
      className={isActive
        ? 'h-9 w-9 text-sm bg-gold text-ink step-badge-bubble step-badge-radiate'
        : 'h-7 w-7 text-xs bg-transparent text-gold/50 border border-gold/30'}
    >
      {isComplete ? <Check className="h-3.5 w-3.5" strokeWidth={2.5} /> : i + 1}
    </div>
    <div key={isActive ? `text-active-${i}-${active}` : `text-idle-${i}`} className={isActive ? 'step-text-slide' : ''}>
      <h3 className="step-title font-display font-bold leading-[1.05]">{s.title}</h3>
    </div>
  </button>
</motion.div>
```

### 5.4 CSS Step Classes & Keyframes (`src/index.css` & `StepsChain3DSlide.tsx`)

```css
@keyframes step-bubble-in {
  0%   { transform: scale(0.6);  opacity: 0.4; }
  55%  { transform: scale(1.15); opacity: 1;   }
  80%  { transform: scale(0.96); opacity: 1;   }
  100% { transform: scale(1);    opacity: 1;   }
}

@keyframes step-text-slide-in-left {
  0%   { transform: translateX(-32px); opacity: 0; }
  100% { transform: translateX(0);     opacity: 1; }
}

@keyframes step-badge-radiate {
  0%, 100% { box-shadow: 0 0 0 0 hsl(var(--gold) / 0.55), 0 0 24px -2px hsl(var(--gold) / 0.55); }
  50%      { box-shadow: 0 0 0 10px hsl(var(--gold) / 0), 0 0 36px -2px hsl(var(--gold) / 0.85); }
}

.step-row {
  min-height: calc(var(--step-title-active) * 1.05);
  display: flex;
  align-items: center;
  filter: blur(0px);
  transition:
    opacity 1300ms var(--step-text-ease),
    color   1300ms var(--step-text-ease),
    filter  900ms  var(--step-text-ease);
}

.step-row[data-state="active"]   { opacity: var(--step-opacity-active);   filter: blur(0px); }
.step-row[data-state="adjacent"] { opacity: var(--step-opacity-adjacent); filter: blur(1.2px); }
.step-row[data-state="far"]      { opacity: var(--step-opacity-far);      filter: blur(2.5px); }

.step-row[data-motion-variant="lift"][data-state="active"] .step-title {
  animation: step-row-lift-in 700ms cubic-bezier(0.22, 1, 0.36, 1) both;
}

@keyframes step-row-lift-in {
  0%   { transform: translateY(6px) scale(0.985); }
  60%  { transform: translateY(-1px) scale(1.005); }
  100% { transform: translateY(0) scale(1); }
}

.step-row[data-state="active"] .step-title::before {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: 4px;
  pointer-events: none;
  background: linear-gradient(
    100deg,
    transparent 0%,
    transparent 38%,
    hsl(var(--gold) / 0.18) 50%,
    hsl(var(--ember) / 0.10) 58%,
    transparent 70%
  );
  background-size: 220% 100%;
  background-position: -120% 0;
  animation: step-row-swipe 900ms cubic-bezier(0.22, 1, 0.36, 1) 120ms 1 forwards;
  mix-blend-mode: screen;
  z-index: -1;
}

@keyframes step-row-swipe {
  0%   { background-position: -120% 0; opacity: 0; }
  20%  { opacity: 1; }
  80%  { opacity: 1; }
  100% { background-position: 220% 0; opacity: 0; }
}

.step-text-slide {
  animation: step-text-slide-in-left var(--step-text-duration) var(--step-text-ease) both;
}

.step-badge-bubble {
  animation:
    step-bubble-in var(--step-bubble-duration) var(--step-bubble-ease) both,
    step-glow-pulse var(--step-bubble-duration) var(--step-bubble-ease) both;
}

@keyframes chain3d-detail-in {
  from { transform: translate3d(-120px, 0, 0) rotateY(8deg); opacity: 0; }
  60%  { opacity: 1; }
  to   { transform: translate3d(0, 0, 0) rotateY(0deg); opacity: 1; }
}

@keyframes chain3d-capsule-in {
  0%   { transform: translate3d(0, 12px, 0) rotate(-4deg) scale(0.92); opacity: 0; }
  70%  { transform: translate3d(0, -2px, 0) rotate(0deg) scale(1.04); opacity: 1; }
  100% { transform: translate3d(0, 0, 0) rotate(0deg) scale(1); opacity: 1; }
}
```

---

## 6. Cross-References

| Reference | Location |
|---|---|
| Darkroom Slide Architecture | [`./60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md) |
| Legacy Step & Sound System | [`./42-slide-step-and-sound-system.md`](./42-slide-step-and-sound-system.md) |
| Design System Index | [`./readme.md`](./readme.md) |
| Spec Authoring Guide | [`../01-spec-authoring-guide/readme.md`](../01-spec-authoring-guide/readme.md) |
