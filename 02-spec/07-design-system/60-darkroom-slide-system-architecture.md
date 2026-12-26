# 60 — Darkroom Slide System Architecture

> **/goal** Provide a complete, Blind-AI-reproducible architectural reference for the `darkroom-slidecraft` 16:9 presentation engine (`FitStage`, `SlideStage`, 22-type Zod v5 contracts, Vite glob deck loader, `BroadcastChannel` sync, and keyboard/touch routing).
> **/learn** Preserve `02-spec/07-design-system/02` through `59` intact; treat this specification as the additive reverse-engineered runtime architecture companion beside [`24-slide-presentation-system.md`](./24-slide-presentation-system.md) through [`44-slide-presenter-inspector-and-handouts.md`](./44-slide-presenter-inspector-and-handouts.md).

**Version:** 1.0.0
**Status:** Active
**AI Confidence:** Production-Ready
**Ambiguity:** None
**Source of Truth:** `darkroom-slidecraft/src/slides/` & `darkroom-slidecraft/src/pages/SlideDeckPage.tsx`

---

## 1. Additive Role & Scope

This specification documents the exact runtime architecture of `darkroom-slidecraft` without modifying or superseding existing design system specifications [`02`](./02-design-principles.md)–[`59`](./59-strictly-avoid.md). Where files [`24-slide-presentation-system.md`](./24-slide-presentation-system.md)–[`44-slide-presenter-inspector-and-handouts.md`](./44-slide-presenter-inspector-and-handouts.md) define foundational slide concepts, this document locks the concrete implementation contracts observed in:

- Stage & preview scaling: `darkroom-slidecraft/src/slides/components/FitStage.tsx`, `SlidePreview.tsx`, `src/index.css`
- Stage composition: `darkroom-slidecraft/src/slides/SlideStage.tsx`
- Schema & validation: `darkroom-slidecraft/src/slides/enums.ts`, `types.ts`, `contracts.ts`, `densityCheck.ts`
- Deck discovery & preprocessors: `darkroom-slidecraft/src/slides/loader.ts`, `normalize3DBullets.ts`
- Dual-screen sync, URL routing, & input handlers: `darkroom-slidecraft/src/slides/sync.ts`, `src/App.tsx`, `src/pages/SlideDeckPage.tsx`

Companion specifications in this series:

- [`61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md) — All 4 step-slide engines (`StepTimelineSlide`, `StepsChain3DSlide`, `FocusTimelineSlide`, `AdvanceStepSlide`), WAAPI spring physics, and CSS keyframes.
- `62-darkroom-themes-capsules-and-tokens.md` — 10-theme token matrix, 9 capsule variants, and light-theme contrast rules.
- `63-darkroom-motion-sound-and-inspector-overlays.md` — Transition timing precedence, Web Audio synthesis, reduced-motion parity, and presenter/debug overlays.

---

## 2. Virtual `1920x1080` Canvas & Scaling Math

Every slide in `darkroom-slidecraft` targets a fixed `1920x1080` (16:9) virtual design canvas (`STAGE_W = 1920`, `STAGE_H = 1080`) so coordinates such as `--brand-inset-x: max(48px, 218px)` and `--brand-inset-y: 116px` never decouple across viewports.

### 2.1 `FitStage` Uniform Viewport Scaling

`FitStage` (`darkroom-slidecraft/src/slides/components/FitStage.tsx`) measures its outer letterbox container in `useLayoutEffect` (plus `ResizeObserver` and `orientationchange` listener) to avoid a single-frame unscaled flash:

```text
scale   = Math.min(clientWidth / 1920, clientHeight / 1080)
scaledW = 1920 * scale
scaledH = 1080 * scale
```

1. **CSS Variable Publication:** Writes `--stage-scale` (`next.toFixed(6)`) to `document.documentElement.style` on every resize, and removes `--stage-scale` on unmount so non-deck routes (`/settings`, `/builder`) never inherit a stale scale.
2. **Centered Letterbox Wrapper:** An outer `100% x 100%` `overflow-hidden bg-background` container holds a `scaledW x scaledH` wrapper positioned at `left: 50%; top: 50%; transform: translate(-50%, -50%)`.
3. **Inner Stage Transform:** Inside that wrapper, `<div data-fit-stage="true" className="absolute top-0 left-0 origin-top-left">` renders at exact `width: 1920px; height: 1080px` with `transform: scale(${scale})`.
4. **Honest Typography Compensation (`1.18x`):** Because scaling `1920x1080` down to typical laptop viewports (`~0.55x`) makes standard Tailwind utilities read too small, `darkroom-slidecraft/src/index.css` bumps every `.text-*` utility by `1.18x` inside `[data-fit-stage="true"]` using explicit `font-size` and `line-height` declarations rather than nested CSS `transform: scale()`:

| Utility | Standard `rem` | `[data-fit-stage="true"]` `font-size` | `[data-fit-stage="true"]` `line-height` |
|---|---|---|---|
| `.text-xs` | `0.75rem` | `0.885rem` | `1.18rem` |
| `.text-sm` | `0.875rem` | `1.033rem` | `1.475rem` |
| `.text-base` | `1.00rem` | `1.18rem` | `1.77rem` |
| `.text-lg` | `1.125rem` | `1.328rem` | `1.918rem` |
| `.text-xl` | `1.25rem` | `1.475rem` | `2.065rem` |
| `.text-2xl` | `1.50rem` | `1.77rem` | `2.36rem` |
| `.text-3xl` | `1.875rem` | `2.213rem` | `2.655rem` |
| `.text-4xl` | `2.25rem` | `2.655rem` | `2.95rem` |
| `.text-5xl` | `3.00rem` | `3.54rem` | `1` |
| `.text-6xl` | `3.75rem` | `4.425rem` | `1` |
| `.text-7xl` | `4.50rem` | `5.31rem` | `1` |
| `.text-8xl` | `6.00rem` | `7.08rem` | `1` |
| `.text-9xl` | `8.00rem` | `9.44rem` | `1` |

### 2.2 `SlidePreview` Thumbnail Scaling

`SlidePreview` (`darkroom-slidecraft/src/slides/components/SlidePreview.tsx`) renders pixel-accurate thumbnails for `GridOverview`, `PresenterPage`, and `ThumbnailStrip` from a fixed `width` prop:

```text
scale  = width / 1920
height = width * (1080 / 1920)
```

Unlike `FitStage`, `SlidePreview` does **not** set `data-fit-stage="true"` or `--stage-scale`, omits `AnimatePresence` transitions, omits `focusRef` navigation, and mounts `SlidePreviewAlignmentOverlay` inside the scaled `1920x1080` stage.

---

## 3. `SlideStage` 6-Layer Z-Stack Composition

`SlideStage` (`darkroom-slidecraft/src/slides/SlideStage.tsx`) wraps the stage in `<MotionConfig transition={speed === 1 ? undefined : { duration: 0.5 / speed }}>` (driven by the live `AnimationScrubber` speed multiplier) and renders a `relative h-full w-full overflow-hidden noise` container with six deterministic visual layers from back to front:

| Layer | Element / Component | Z-Index / Stacking | Activation & Rules |
|---|---|---|---|
| **1** | `.slide-stage-ambient` | `z-0` (`pointer-events: none`) | Rendered on every slide except `QrMeetingSlide`. Appends `.with-dot-lattice` (`24px x 24px` gold dot grid masked by an ellipse) on `StepTimelineSlide` and `TitleSlide`. |
| **2** | `AmbientBackground` | Base flow behind chrome | Rendered when `resolveAmbient(slide.ambientBackground)` is non-null, **except** `StepTimelineSlide` (which owns its own step-rotating `AmbientBackground` instance to prevent double-rendering). |
| **3** | `BrandHeader` | `z-20` (`pointer-events-none`, presenter chip `pointer-events-auto`) | Rendered when `slide.showBrandHeader` is true. Reads `--brand-inset-x`, `--brand-inset-y`, `--brand-logo-scale`, and applies a `64px` top nudge for `2500ms` upon entering browser fullscreen to clear OS fullscreen banners. `resolveBrandStrip()` unconditionally returns `null`. |
| **4** | `ClickRevealBadge` | `z-30` (`top-20 left-1/2 -translate-x-1/2`) | Rendered when `slide.isClickReveal && slide.parentSlide`. Displays `"Hidden detail"` pill plus `"Back to {parentLabel}"` button calling `onBackToParent`. |
| **5** | `AnimatePresence mode="wait"` (`motion.div` + `SlideBody` + `HotspotLayer`) | Stage body (`inset-0`); `HotspotLayer` at `z-20` | Keys on `${slide.slideNumber}-${replayNonce}`. Resolves `enterCfg` and `exitCfg` independently via `resolveSlideTransitionConfig`. Wraps `renderSlideBody(...)` in `.slide-grid-wrapper .slide-grid-*` when `content.gridPreset` is set (skipped for `LayoutSlide`). Overlays `HotspotLayer` if `slide.content.hotspots` exists. |
| **6** | `ClickRevealExpandPanel` | `z-40` (below controller chrome `z-50`) | Slide-level modal dialog (`ClickRevealExpandPanel.tsx`) triggered via `onOpenExpand` from step rows, capsules, or hotspots; traps `Tab` focus and closes on `Escape` or backdrop click. |

### 3.1 `content.gridPreset` Stage Wrapper Classes

When `slide.content.gridPreset` is authored on any slide other than `LayoutSlide`, `SlideStage` applies `<div className="slide-grid-wrapper {class}" data-grid-preset={preset}>` using shared tokens (`--slide-grid-gutter: 2.5rem`, `--slide-grid-padding-x: 6rem`, `--slide-grid-padding-y: 5rem`):

- `'split-5-7'` -> `.slide-grid-5-7` (`5fr 7fr`)
- `'split-4-8'` -> `.slide-grid-4-8` (`4fr 8fr`)
- `'split-3-9'` -> `.slide-grid-3-9` (`3fr 9fr`)
- `'split-2-equal'` -> `.slide-grid-2-equal` (`1fr 1fr`)
- `'3-panel'` -> `.slide-grid-3-panel` (`1fr 1fr 1fr`)
- `'12-column'` -> `.slide-grid-12-column` (`repeat(12, minmax(0, 1fr))`)
- `'card-grid-2x3'` -> `.slide-grid-card-2x3` (`1fr 1fr`, `gutter - 0.5rem`)
- `'card-grid-3x3'` -> `.slide-grid-card-3x3` (`1fr 1fr 1fr`, `gutter - 0.5rem`)
- `'centered-hero'` -> `.slide-grid-centered` (`flex-col items-center justify-center`)

---

## 4. Complete 22-Type `SlideType` Catalog & Zod v5 Contracts

`SLIDE_CONTRACTS_VERSION` is pinned to `5` in `darkroom-slidecraft/src/slides/contracts.ts`. Every slide passes through `Envelope`:

- `slideNumber`: positive integer (`z.number().int().positive()`)
- `slideName`: non-empty string (`z.string().min(1)`)
- `transition`: `FadeIn | SlideIn | PushIn | PushLeft | PushRight`
- `textAnimation`: `FadeIn | Bounce | SlideUp | Stagger`
- `slideType`: discriminated literal across all 22 `SlideType` members

| # | `SlideType` | `REQUIRED_FIELDS` | Zod `SLIDE_CONTENT_CONTRACTS` Constraints |
|---|---|---|---|
| 1 | `TitleSlide` | `['title']` | `title: string.min(1)` |
| 2 | `MiddleTitleSlide` | `['title']` | `title: string.min(1)` |
| 3 | `SectionDividerSlide` | `['title']` | `title: string.min(1)` |
| 4 | `KeywordSlide` | `['title', 'keywords']` | `title: string.min(1)`, `keywords: string[].min(3)` |
| 5 | `CapsuleListSlide` | `['title', 'capsules']` | `title: string.min(1)`, `capsules: Capsule[].min(3)` (color in 9-enum) |
| 6 | `StepTimelineSlide` | `['title', 'steps']` | `title: string.min(1)`, `steps: Step[].min(3).max(6)` (`label`, `title`, `subtitle` required) |
| 7 | `FocusTimelineSlide` | `['title', 'steps']` | `title: string.min(1)`, `steps: Step[].min(1)` |
| 8 | `AdvanceStepSlide` | `['title', 'steps']` | `title: string.min(1)`, `steps: Step[].min(1)` |
| 9 | `StepsChain3DSlide` | `['title', 'steps']` | `title: string.min(1)`, `steps: Step3D[].min(2).max(8)` with strict `Step3DDescription` (`title?`, `bullets?: string[1..6]`, `meta?`, legacy `body?`) |
| 10 | `ImageSlide` | `['image']` | `image: string.min(1)` |
| 11 | `QrMeetingSlide` | `['meetingUrl\|qrUrl\|qrAsset']` | Refinement requires one of `meetingUrl`, `qrUrl`, or `qrAsset` |
| 12 | `MetricGridSlide` | `['title', 'metrics']` | `title: string.min(1)`, `metrics: Metric[].min(2).max(6)` (`value`, `label`) |
| 13 | `TableSlide` | `['title', 'tableColumns', 'tableRows']` | `tableColumns: min(2).max(8)`, `tableRows: min(1).max(12)` (`name`, `cells: Record<string, string>`) |
| 14 | `CodeBlockSlide` | `['title', 'code\|codeTokens']` | `title: string.min(1)` + refinement `Boolean(c.code) \|\| Array.isArray(c.codeTokens)` |
| 15 | `BoxDiagramSlide` | `['title', 'diagramNodes']` | `diagramNodes: min(2).max(20)` (`id`, `title`, `x: 0..100`, `y: 0..100`), `diagramEdges?` |
| 16 | `ERDiagramSlide` | `['title', 'entities\|diagramNodes']` | Refinement requires `(entities ?? diagramNodes)` array length `2..20` |
| 17 | `LayoutSlide` | `['title', 'layoutSlots']` | `title: string.min(1)`, `layoutSlots: LayoutSlot[].min(1).max(6)` |
| 18 | `DatabaseDiagramSlide` | `['title', 'dbEntities']` | `(dbEntities[2..5] & dbRelationships[0..6])` OR Mermaid `diagram: string.min(10)` |
| 19 | `DataTableSlide` | `['title', 'dataColumns', 'dataRows']` | `dataColumns: min(1).max(5)`, `dataRows: min(1).max(8)` |
| 20 | `NumberCalloutSlide` | `['number']` | `number: { to, from?, unit?, easing?: 'linear'\|'easeOutQuint'\|'spring', duration?: 'fast'\|'slow', decimals?: 0..6 }` |
| 21 | `EquationSlide` | `['tex\|equationHtml']` | Refinement requires `Boolean(c.tex) \|\| Boolean(c.equationHtml)` |
| 22 | `ChecklistSlide` | `['title', 'items']` | `items: ChecklistItem[].min(2).max(7)` (`text`, `detail? <= 120`, `capsule?`), `progressColor?` |

Note: `SlideContract` is built via `z.discriminatedUnion('slideType', [...])` (22 branches). `ClickRevealSlide` exists as a `SlideType` enum value (`'ClickRevealSlide'`) for legacy catalog completeness, while `SlideStage` falls back to `TitleSlide` in `default:` and `REQUIRED_FIELDS` validates the 22 concrete schemas listed above.

### 4.1 Narrow-Idea `densityCheck` Enforcement

`darkroom-slidecraft/src/slides/densityCheck.ts` runs as a **second validation pass** after `validateSlide`:

- Every slide JSON may declare an opt-in `densityCheck` object containing soft caps: `capColumns`, `capRows`, `capEntities`, `capRelationships`, `capKeywords`, `capCapsules`, `capSteps`, `capMetrics`, `capNumbers`, `capTerms`, `capItems`.
- `checkDensity(slides)` inspects each cap against `COUNTERS[key](slide)` and returns `DensityViolation[]` whenever `actual > cap`.
- `assertDensity(slides)` throws a multi-line error prefixed with `[deck] Density-cap violations (Narrow Idea Per Slide rule):` when called in strict pipelines.

---

## 5. Vite Glob Deck Loader & Boot Pipeline

`darkroom-slidecraft/src/slides/loader.ts` discovers decks and templates at build/HMR time using three eager Vite globs:

```text
../../front-end/project/*/data/slides.json     -> manifestModules
../../front-end/project/*/data/slides/*.json   -> slideModules
../../front-end/slide-template/*.json          -> templateModules
```

Boot executes in the following deterministic pipeline:

1. **Template Merge (`applyTemplateDefaults`):** Reads `front-end/slide-template/<Type>.json` `defaults` (`transition`, `textAnimation`). Any slide omitting `transition` or `textAnimation` inherits the template default; explicit slide fields always win.
2. **Deck Resolution (`resolveActiveSlug`):** Reads `?deck=<slug>` from `window.location.search`, falling back to `'showcase'` (or the first alphabetical slug).
3. **Manifest vs LocalStorage (`loadActive`):** Checks `localStorage.getItem('riseup.deck.imported.v1')` via `parseManifest(...)` (`ManifestVersion` `1 | 2`). If absent or invalid, loads the bundled manifest (`raw.Name`, `raw.config`, `raw.Slides[]` paths). If `Slides[]` resolves zero entries, falls back to sorting discovered slides by `slideNumber`.
4. **BrandStrip Purge (`stripRejectedBrandStrip`):** Strips any `deck.brandStrip` and sets non-false `slide.brandStrip` to `false`, recording an immutable `brandStripAudit` entry.
5. **3D Bullet Normalization (`normalize3DBullets`):** Mutates `StepsChain3DSlide` steps before schema validation—coercing string `description` to `{ body }` and splitting legacy `description.body` on `[.;,]+` (deduped, max 6) into `description.bullets[]`, then deleting `body`. Emits `bulletNormalizationAudit`.
6. **Asset Registry (`initAssetRegistry` / `initAssetRegistrySoft`):** Bundled decks hard-fail on missing audio, QR, brand, or icon slugs unless `deck.assetPolicy.softFail === true` or the deck was imported via localStorage (which records issues in `BrokenAssetReport`).
7. **Contract & Density Checks (`validationMode`):** In `'strict'` mode (`?validation=strict` or `/settings`), non-empty `slideContractIssues` or `slideDensityViolations` throw before React mounts; in `'warn'` mode (default), issues log via `console.warn` and render in `ContractIssuesOverlay`.
8. **Linear Flow & Motion Collisions:** Filters `linearSlides = allSlides.filter(s => !s.isClickReveal && s.enabled !== false)` and computes `motionCollisionWarnings = detectMotionCollisions(linearSlides)` in dev/boot.

---

## 6. Sync, URL Routing & Navigation Architecture

### 6.1 Dual-Screen `BroadcastChannel('riseup-deck-sync')`

`darkroom-slidecraft/src/slides/sync.ts` coordinates the audience deck (`SlideDeckPage`) and presenter console (`PresenterPage`) over `new BroadcastChannel('riseup-deck-sync')` using an exhaustive discriminated union (`SyncMessage`):

- `{ type: 'slide'; n: number }` — Emitted by `SlideDeckPage` whenever `current` changes; ignored on inbound by `SlideDeckPage` to prevent echo loops.
- `{ type: 'nav'; dir: 'next' | 'prev' }` — Sent by `PresenterPage` to drive `h.next()` / `h.prev()` (which honors `FocusTimelineHandle`).
- `{ type: 'nav'; dir: 'jump'; n: number }` — Sent by `PresenterPage` to call `h.goTo(msg.n, ...)`.
- `{ type: 'request-state' }` — Sent by `PresenterPage` on mount; `SlideDeckPage` replies with `{ type: 'slide', n: h.current }`.
- `{ type: 'theme'; id: string }` — Emitted by `ThemePicker` so sibling windows re-apply the selected theme.

`isSyncMessage(value)` validates raw `MessageEvent.data`, and `handleSyncMessage(msg, handlers)` enforces compile-time exhaustiveness via `assertNever(msg)`.

### 6.2 URL Routing & Query Parameters

Defined in `darkroom-slidecraft/src/App.tsx` and `SlideDeckPage.tsx`:

- Canonical deck route: `/:slideNumber` (eagerly loaded `SlideDeckPage`).
- Aliases: `/slide/:slideNumber` and `/?slide=N` redirect to `/${Math.floor(n)}`.
- Off-hot-path lazy routes: `/present`, `/builder`, `/style-guide`, `/settings`, `/handout`, `/motion-demo`, `/click-reveal-audit`, `/theme-preview`, `/image-placement`, `/preview-diagnostics`, `/release`, `/release/:version`, `/analytics`.
- Query flags preserved across `navigate('/${n}${location.search}')`: `?deck=<slug>`, `?theme=<id>`, `?scrub=1`, `?inspect=transition`, `?validation=strict`, `?reduceMotion=1`, `?colorDebug=1`, `?qa=images`, `?cmyk=1`, `?print=1`, `?debug=brandstrip|constraints`.

### 6.3 Keyboard, Digit-Buffer, Touch & `FocusTimelineHandle` Routing

`SlideDeckPage.tsx` registers global navigation with strict input-field guards (`INPUT`, `TEXTAREA`, `SELECT`, `isContentEditable`) and routes `next()` / `prev()` through `focusRef.current?.tryAdvance(dir)` **first**:

1. **Short-Circuit Step Routing:** If `focusRef.current?.tryAdvance('forward' | 'backward')` returns `true`, the active step-slide (`StepTimelineSlide`, `StepsChain3DSlide`, `FocusTimelineSlide`, `AdvanceStepSlide`) consumes the press and `SlideDeckPage` does not change slides. Only when `tryAdvance` returns `false` (chain boundary) does the deck advance/retreat along `linearSlides` (or return from an `isClickReveal` slide to `slide.parentSlide`).
2. **Primary Bindings:** `ArrowRight` / `Space` / `Enter` -> `next()`; `ArrowLeft` / `Backspace` -> `prev()`.
3. **Hold-to-Autoplay (`Enter`):** First press calls `next()`. Holding `Enter` past `autoplayHoldMs` (default `400ms`) ticks `next()` every `autoplayTickMs` (default `900ms`) until `keyup` or window `blur`. **Exception:** Disabled automatically on `StepsChain3DSlide` (`if (slide?.slideType === 'StepsChain3DSlide') stopAutoplay()`).
4. **Digit-Buffer Quick Jump:** Typing `0`–`9` (without modifiers) accumulates up to 4 digits (stripping leading zeros; separators `Space`, `,`, `.` reset the `1600ms` inactivity timer without firing shortcuts). `Enter` jumps to `linearSlides[n - 1]` (or flashes `zero`/`range` toast feedback); `Escape` clears; `Backspace` pops one digit.
5. **Deck & Presenter Shortcuts:** `G` (grid overview), `F` / `Escape` (fullscreen), `T` (thumbnail strip), `J` (top slide jumper), `Ctrl+1` / `Cmd+1` (TOC sidebar), `Shift+S` (animation scrubber), `Shift+R` (transition inspector), `Shift+I` (webcam toggle), `Shift+M` (webcam minimize), `O` (webcam circle/rect toggle, 250ms debounce), `P` / `[` / `]` (webcam fullscreen & 3-state cycle).
6. **Double-Tap Touch Navigation:** `touchend` with 1 finger outside interactive elements (`button`, `a`, `input`, `[data-deck-overlay]`, `[data-controller]`, `[data-no-deck-tap]`) within `350ms` and `40px` radius navigates `next()` on the right half of the viewport (`clientX >= innerWidth / 2`) or `prev()` on the left half.

---

## 7. Runnable TypeScript & JSON Reference Implementations

### 7.1 Deck Manifest Example (`front-end/project/<slug>/data/slides.json`)

```json
{
  "Name": "Riseup Asia LLC — Showcase",
  "config": {
    "deckSlug": "showcase",
    "presenter": "MD ALIM UL KARIM",
    "theme": "noir-gold",
    "preset": "premium",
    "meeting": {
      "url": "https://meet.rasia.pro/intro-call",
      "label": "meet.rasia.pro/intro-call",
      "qrAsset": "riseup-meeting"
    },
    "assets": {
      "audio": {
        "whoosh": "/sounds/fade_swoosh_v4.mp3",
        "click": "/sounds/click.mp3",
        "fadeClick": "/sounds/click.mp3",
        "zoom": "/sounds/zoom.mp3",
        "fadeZoom": "/sounds/fade_zoom.mp3"
      },
      "qr": {
        "riseup-meeting": "/assets/brand/meeting-qr.png"
      },
      "brand": {
        "logo": "/assets/brand/riseup-asia-logo.png",
        "logo-trimmed": "/assets/brand/riseup-asia-logo-trimmed.png",
        "presenter": "/assets/brand/alim-presenter.png"
      }
    }
  },
  "Slides": [
    { "title": "title", "path": "./slides/01-title.json" },
    { "title": "capabilities", "path": "./slides/02-capabilities.json" },
    { "title": "process", "path": "./slides/03-process.json" },
    { "title": "process-3d", "path": "./slides/04-process-3d.json" }
  ]
}
```

### 7.2 Zod v5 Discriminated Slide Contract Snippet (`contracts.ts`)

```ts
import { z } from 'zod';

export const SLIDE_CONTRACTS_VERSION = 5 as const;

const Step3DDescription = z.object({
  title: z.string().min(1).optional(),
  bullets: z.array(z.string().min(1)).min(1).max(6).optional(),
  meta: z.string().min(1).optional(),
  body: z.string().optional(),
}).strict();

const Step3D = z.object({
  label: z.string().min(1),
  title: z.string().min(1),
  subtitle: z.string().min(1),
  description: Step3DDescription.optional(),
}).passthrough();

const Envelope = z.object({
  slideNumber: z.number().int().positive(),
  slideName: z.string().min(1),
  transition: z.string(),
  textAnimation: z.string(),
}).passthrough();

export const StepsChain3DContract = Envelope.extend({
  slideType: z.literal('StepsChain3DSlide'),
  content: z.object({
    title: z.string().min(1),
    steps: z.array(Step3D).min(2).max(8),
  }).passthrough(),
});
```

### 7.3 `FitStage.tsx` Virtual `1920x1080` Stage Scaling

```tsx
import { useEffect, useLayoutEffect, useRef, useState, type ReactNode } from 'react';

const STAGE_W = 1920;
const STAGE_H = 1080;

export function FitStage({ children, className }: { children: ReactNode; className?: string }) {
  const outerRef = useRef<HTMLDivElement>(null);
  const [scale, setScale] = useState(1);

  useLayoutEffect(() => {
    const el = outerRef.current;
    if (!el) return;
    const measure = () => {
      const w = el.clientWidth;
      const h = el.clientHeight;
      if (w <= 0 || h <= 0) return;
      const next = Math.min(w / STAGE_W, h / STAGE_H);
      setScale(next);
      document.documentElement.style.setProperty('--stage-scale', next.toFixed(6));
    };
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    window.addEventListener('orientationchange', measure);
    return () => {
      ro.disconnect();
      window.removeEventListener('orientationchange', measure);
    };
  }, []);

  useEffect(() => () => {
    document.documentElement.style.removeProperty('--stage-scale');
  }, []);

  return (
    <div
      ref={outerRef}
      className={`relative overflow-hidden bg-background ${className ?? ''}`}
      style={{ width: '100%', height: '100%' }}
    >
      <div
        className="absolute"
        style={{
          width: STAGE_W * scale,
          height: STAGE_H * scale,
          left: '50%',
          top: '50%',
          transform: 'translate(-50%, -50%)',
        }}
      >
        <div
          data-fit-stage="true"
          className="absolute top-0 left-0 origin-top-left"
          style={{
            width: STAGE_W,
            height: STAGE_H,
            transform: `scale(${scale})`,
          }}
        >
          {children}
        </div>
      </div>
    </div>
  );
}
```

### 7.4 `SlideStage` Layer Composition Snippet

```tsx
<MotionConfig transition={speed === 1 ? undefined : { duration: 0.5 / speed }}>
  <div className="relative h-full w-full overflow-hidden noise">
    {showStageAmbient && <div aria-hidden="true" className={ambientClass} />}
    {ambient && (
      <AmbientBackground
        seed={`stage-${slide.slideNumber}-${slide.slideName}`}
        icons={ambient.icons}
        count={ambient.count}
        opacity={ambient.opacity}
        drift={ambient.drift}
        glow={ambient.glow}
        parallax={ambient.parallax}
        accentColors={ambient.accentColors}
      />
    )}
    {slide.showBrandHeader && (
      <BrandHeader showPresenter={slide.showPresenterChip} offsetTop={0} />
    )}
    <ClickRevealBadge slide={slide} onBack={onBackToParent} />
    <AnimatePresence mode="wait" custom={direction}>
      <motion.div
        key={`${slide.slideNumber}-${replayNonce}`}
        variants={variantsWithExit}
        initial="initial"
        animate="animate"
        exit="exit"
        transition={enterCfg}
        className="absolute inset-0"
      >
        <SlideBody
          slide={slide}
          onCapsuleClickReveal={onCapsuleClickReveal}
          highlightReveal={highlightReveal}
          onOpenExpand={openExpand}
          focusRef={focusRef}
        />
        {slide.content.hotspots && (
          <HotspotLayer
            hotspots={slide.content.hotspots}
            onReveal={onCapsuleClickReveal}
            onExpand={openExpand}
            layoutScope={slide.slideNumber}
          />
        )}
      </motion.div>
    </AnimatePresence>
    <ClickRevealExpandPanel
      payload={expandPayload}
      onClose={closeExpand}
      onCtaReveal={onCapsuleClickReveal}
    />
  </div>
</MotionConfig>
```

---

## 8. Cross-References

| Reference | Location |
|---|---|
| Design System Index | [`./readme.md`](./readme.md) |
| Step Slides & 3D Chain | [`./61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md) |
| Legacy Slide Presentation Spec | [`./24-slide-presentation-system.md`](./24-slide-presentation-system.md) |
| Slide Canvas & Themes | [`./27-slide-canvas-and-themes.md`](./27-slide-canvas-and-themes.md) |
| Slide Step & Sound System | [`./42-slide-step-and-sound-system.md`](./42-slide-step-and-sound-system.md) |
| Spec Authoring Guide | [`../01-spec-authoring-guide/readme.md`](../01-spec-authoring-guide/readme.md) |
