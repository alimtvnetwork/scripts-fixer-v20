# Acceptance Criteria

**Version:** 3.2.0
**Updated:** 2026-04-16

---

## Overview

Testable criteria for validating design system compliance across all components and pages.

---

## Theme & Variables

| # | Criterion | Source |
|---|-----------|--------|
| AC-001 | No component uses hardcoded hex, rgb, or literal Tailwind color classes [SUPERSEDED BY `00-universal-ai-contract.md` & `59-strictly-avoid.md` — explicit 16-token palette permitted] | `02-design-principles.md` |
| AC-002 | All colors reference CSS custom properties via `hsl(var(--token))` | `03-theme-variable-architecture.md` |
| AC-003 | Changing `--primary` in `:root` updates all primary-colored elements | `03-theme-variable-architecture.md` |
| AC-004 | Both `:root` and `.dark` blocks define all tokens | `03-theme-variable-architecture.md` |
| AC-005 | Dark mode toggle changes all surfaces, text, and borders correctly | `03-theme-variable-architecture.md` |
| AC-006 | Text on colored backgrounds meets WCAG AA contrast ratio (4.5:1) | `02-design-principles.md` |

## Typography

| # | Criterion | Source |
|---|-----------|--------|
| AC-007 | Headings use Ubuntu font family | `04-typography.md` |
| AC-008 | Body text uses Poppins font family | `04-typography.md` |
| AC-009 | Code blocks use Ubuntu Mono / JetBrains Mono | `04-typography.md` |
| AC-010 | H1 and H2 use gradient text effect | `04-typography.md` |
| AC-011 | No heading level is skipped (H1 → H2 → H3) | `14-page-creation-rules.md` |

## Motion & Transitions

| # | Criterion | Source |
|---|-----------|--------|
| AC-012 | All hover transitions complete within 300ms | `08-motion-transitions.md` |
| AC-013 | No JavaScript animation libraries used for visual effects [SUPERSEDED BY `00-universal-ai-contract.md` — Framer Motion permitted inside slide decks under `reducedMotion="user"`] | `08-motion-transitions.md` |
| AC-014 | `prefers-reduced-motion` media query disables animations | `08-motion-transitions.md` |
| AC-015 | Link underline sweeps right-to-left on hover | `08-motion-transitions.md` |
| AC-016 | CTA buttons use slide text animation, not simple color change [SUPERSEDED BY `00-universal-ai-contract.md` & `59-strictly-avoid.md` — calm `300ms` still-shade / glossy-hover] | `11-button-system.md` |

## Code Blocks

| # | Criterion | Source |
|---|-----------|--------|
| AC-017 | Code blocks maintain dark background in both themes | `09-code-blocks.md` |
| AC-018 | Language badge shows correct color dot per language | `09-code-blocks.md` |
| AC-019 | Font size controls adjust between 12px and 32px | `09-code-blocks.md` |
| AC-020 | Line click pins/unpins with primary-colored background | `09-code-blocks.md` |
| AC-021 | Shift-click selects line range | `09-code-blocks.md` |
| AC-022 | Fullscreen mode fills viewport with 2rem inset | `09-code-blocks.md` |
| AC-023 | Escape key exits fullscreen | `09-code-blocks.md` |
| AC-024 | Copy button shows "Copied ✓" state for 2 seconds | `09-code-blocks.md` |
| AC-025 | Tree/structure blocks show 📁/📄 prefixes | `09-code-blocks.md` |

## Navigation

| # | Criterion | Source |
|---|-----------|--------|
| AC-026 | Header icon hover shows scale(1.05) effect [SUPERSEDED BY `00-universal-ai-contract.md` & `59-strictly-avoid.md` — `transform: none` on hover; `scale(1.05)` drag-only] | `10-header-navigation.md` |
| AC-027 | Menu item hover shows gradient underline sweep | `10-header-navigation.md` |
| AC-028 | Dropdown items show primary-tinted hover background | `10-header-navigation.md` |
| AC-029 | Sidebar collapses to sheet on mobile (< 768px) | `12-sidebar-system.md` |
| AC-030 | Ctrl+B toggles sidebar visibility | `12-sidebar-system.md` |

## Page Consistency

| # | Criterion | Source |
|---|-----------|--------|
| AC-031 | New pages follow section pattern templates | `14-page-creation-rules.md` |
| AC-032 | No page introduces fonts not in the design system | `14-page-creation-rules.md` |
| AC-033 | All interactive elements follow the state language | `14-page-creation-rules.md` |
| AC-034 | Responsive at mobile/tablet/desktop breakpoints | `14-page-creation-rules.md` |

## Compact App UI, Contrast Play & Restraint (681)

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-681-01` | Notification Bars, Stacked Toast Deck (`#121214/[0.98]`), Modal Panels (`#0c0d12` / `#101218`), and Instance/Tree bars maintain `1px` hairlines and `>= 4.5:1` contrast across all 5 severities and 8 categories without `richColors` overrides | [`46-contrast-play-notification-and-instance-bars.md`](./46-contrast-play-notification-and-instance-bars.md) |
| `AC-DS-681-02` | Sibling path rows (`DataDirRow` and `ExePathRow`) render symmetric trailing action slots (`w-[44px]`, Reveal + Copy) with pixel-aligned right edges across dark and light themes | [`46-contrast-play-notification-and-instance-bars.md`](./46-contrast-play-notification-and-instance-bars.md) |
| `AC-DS-681-03` | All interactive sections (cards, rows, buttons, dropdowns, tree nodes, tabs) standardize on `300ms cubic-bezier(0.4, 0, 0.2, 1)` transitions with `prefers-reduced-motion` fallbacks and ZERO hover icon coordinate shifts (`translate-x`, `pl-*`, `border-2`) | [`47-css3-03s-motion-waterdrop-and-glow-restraint.md`](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| `AC-DS-681-04` | Action buttons use fade-in reveal, surface/border tint, or contained `overflow: hidden` internal water-drop radial highlights (`.ds-btn-waterdrop`) without overflowing shadows | [`47-css3-03s-motion-waterdrop-and-glow-restraint.md`](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| `AC-DS-681-05` | Subtle hover glow (`<= 8px` rim) is permitted strictly on Tree View / Instance row hover items; wide neon box-shadows and `.agm-hover-shade` standalone purple washes are banned, while compact badges use `0 1px 1px rgba(0, 0, 0, 0.35)` pinch-of-salt `text-shadow` (preserving `42-` slide deck contracts) | [`47-css3-03s-motion-waterdrop-and-glow-restraint.md`](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| `AC-DS-681-06` | Generic action buttons (`Send`, `Deploy All`, `Rerun`, `Calendar`), view switchers, navbar utility capsules, and project cards contain zero `#40285e`, `#171025`, `purple-*`, `pink-*`, or rainbow gradients outside `SubagentInstruction` or explicit Royal Violet theme scopes | [`47-css3-03s-motion-waterdrop-and-glow-restraint.md`](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| `AC-DS-681-07` | Compact toolbars use `h-6` / `h-7` / `h-8`, icon-led controls with `aria-label` + dark-glass `Tooltip`, `rounded-[3px]` / `rounded-[4px]` outer capsules (`rounded-none` inner items, zero `p-0.5` pill gaps), borderless `CapsuleSelect`, and `<= 268px` `TreePanel` row budgets | [`48-compact-buttons-border-radius-and-icon-grouping.md`](./48-compact-buttons-border-radius-and-icon-grouping.md) |
| `AC-DS-681-08` | Duplicated segmented pill variants converge into parameterized `SegmentedCapsule` + `CapsuleSelect` and `PathActionRow` primitives driven by `--ds-*` / `--ui-*` CSS variables without `!important` theme override blocks, verified by DOM/CSS regression tests and checklist gates | [`49-design-system-dry-architecture-and-anti-patterns.md`](./49-design-system-dry-architecture-and-anti-patterns.md), [`50-ai-and-reviewer-design-checklist.md`](./50-ai-and-reviewer-design-checklist.md) |

---

## Highlight Headline and Mind Map (682)

These criteria sit beside `AC-001` through `AC-DS-681-08`. They do not replace them.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-682-01` | The highlight chip fill is flat `#ffda46` and the chip ink is `#181208` on the dark canvas `#0d0e12` | [`51-neuromarketing-highlight-and-mind-map.md`](./51-neuromarketing-highlight-and-mind-map.md) |
| `AC-DS-682-02` | The headline is three live-DOM lines: `96px` lead, `94px` tension word `#FF0000`, `64px` decision chip, with `160px` and `360px` indents only on a `1920×1080` canvas | [`51-neuromarketing-highlight-and-mind-map.md`](./51-neuromarketing-highlight-and-mind-map.md) |
| `AC-DS-682-03` | Mind-map nodes use fill `#f8fafc`, ink `#181208`, and `1px solid #e2e8f0`. The branch color is a `2px` connector and an `8px` dot. A saturated border of `2px` or thicker on every node fails | [`51-neuromarketing-highlight-and-mind-map.md`](./51-neuromarketing-highlight-and-mind-map.md) |
| `AC-DS-682-04` | Files `02` through `50` still contain their previous rules after this addition | [`51-neuromarketing-highlight-and-mind-map.md`](./51-neuromarketing-highlight-and-mind-map.md) |

---

## Hover, Quota Bar, and Design Logger (683)

These criteria sit beside `AC-001` through `AC-DS-682-04`. They do not replace them.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-683-01` | A control declares one hover kind. A dark instance card hover shows a `3px` `#facc15` left stripe, fill `#131722`, and `transform: none` | [`53-hover-progress-and-design-logger.md`](./53-hover-progress-and-design-logger.md) |
| `AC-DS-683-02` | A white choice card uses `shade` (`#e8eef6`), a right `3px` `#1d4ed8` stripe, or `invert` (`#0e1017` fill, `#f4f4f5` title). It does not use all three | [`53-hover-progress-and-design-logger.md`](./53-hover-progress-and-design-logger.md) |
| `AC-DS-683-03` | The quota bar is `10px` tall with `8px` nodes at `20/40/60/80` and fill stops `#ef4444`, `#f97316`, `#eab308`, `#10b981`, `#1af18d`. Track `#171025` / border `#40285e` stay on this bar only | [`53-hover-progress-and-design-logger.md`](./53-hover-progress-and-design-logger.md) |
| `AC-DS-683-04` | The design logger mounts only when `isDesignLoggerEnabled` is true in development. A click records `SourceFile`, `PointerKind`, and `ChangeStack` | [`53-hover-progress-and-design-logger.md`](./53-hover-progress-and-design-logger.md) |
| `AC-DS-683-05` | Files `02` through `52` still contain their previous rules after this addition | [`54-weak-ai-build-checklist.md`](./54-weak-ai-build-checklist.md) |

---

## Small Card Groups (684)

These criteria sit beside `AC-001` through `AC-DS-683-05`. They do not replace them.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-684-01` | A peer card group shows `1`, `2`, or `4` cards. `3` is present only with `data-card-reason="decision-trio"` | [`55-small-card-groups.md`](./55-small-card-groups.md) |
| `AC-DS-684-02` | A group of `5` or more peer cards fails. Overflow is one remainder control with a count, or the next page | [`55-small-card-groups.md`](./55-small-card-groups.md) |
| `AC-DS-684-03` | Principles section 13 still bans a generic three-card grid with circular icons. The three choice cards, the three prices, and the mind map stay | [`55-small-card-groups.md`](./55-small-card-groups.md) |
| `AC-DS-684-04` | The running AI returns the completion report with `Asked` and `Completed` for tasks `C1` through `C8` | [`../../01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md`](../../01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md) |

---

## Form Hover Strict Avoid (685)

These criteria sit beside `AC-001` through `AC-DS-684-04`. They do not replace them.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-685-01` | A button, an input, a label, and a choice card keep `transform: none` on hover and on active | [`56-input-hover-and-strict-avoid.md`](./56-input-hover-and-strict-avoid.md) |
| `AC-DS-685-02` | The solid button rests at `#16A34A` / `#FFFFFF` and hovers to fill `#166534`. Shadow blur on that control is at most `2px` | [`56-input-hover-and-strict-avoid.md`](./56-input-hover-and-strict-avoid.md) |
| `AC-DS-685-03` | An input radius is `12px` or `16px`. Hover border is `#16A34A` with one `3px` side `#166534` and no inset glow | [`56-input-hover-and-strict-avoid.md`](./56-input-hover-and-strict-avoid.md) |
| `AC-DS-685-04` | `#F0FDF4` and `#DCFCE7` use ink `#13201B`. A field label is `14px`. A stage chip is `12px` and does not move | [`56-input-hover-and-strict-avoid.md`](./56-input-hover-and-strict-avoid.md) |

---

## Builder Record (686)

These criteria sit beside `AC-001` through `AC-DS-685-04`. They do not replace them.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-686-01` | A content edit keeps the original `before`, the current `after`, and a `history` stack of `at`, `from`, and `to` | [`57-builder-record.md`](./57-builder-record.md) |
| `AC-DS-686-02` | The export names `where`, `source` as file and key, and a `context` line marked with `→ ` | [`57-builder-record.md`](./57-builder-record.md) |
| `AC-DS-686-03` | File `36` still contains the builder gate and the zip export | [`36-website-content-builder-mode.md`](./36-website-content-builder-mode.md) |

---

## Fact Panel, Call Pair, and Slider (687)

These criteria sit beside `AC-001` through `AC-DS-686-03`. They do not replace them.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-687-01` | A fact panel is `2×2` on `#0d0e12` with white numbers and a `#4ade80` kicker | [`58-fact-panel-call-pair-and-slider.md`](./58-fact-panel-call-pair-and-slider.md) |
| `AC-DS-687-02` | One accent phrase. Pale page uses `#166534`. Black page uses `#FFFFFF` or `#4ade80`. `#16A34A` on black fails | [`58-fact-panel-call-pair-and-slider.md`](./58-fact-panel-call-pair-and-slider.md) |
| `AC-DS-687-03` | The call pair is white, an OR disc, and `#16A34A` hovering to `#166534`, with no translate | [`58-fact-panel-call-pair-and-slider.md`](./58-fact-panel-call-pair-and-slider.md) |
| `AC-DS-687-04` | The slider shows one slide, advances every `7000ms`, pauses on hover, focus, and builder mode, uses counter `01 of NN` and `10px` frame radius without `--shadow-lift`, its arrows do not translate, and reduced motion is opacity only | [`58-fact-panel-call-pair-and-slider.md`](./58-fact-panel-call-pair-and-slider.md) |
| `AC-DS-687-05` | The logo rail runs `38s` linear (`translate3d` `0` to `-50%`) across two rows (second reversed), pauses on hover, fades `8%` edges, uses `12px` tiles (not `20px`), and renders a horizontal scroller of real items under `prefers-reduced-motion: reduce` | [`58-fact-panel-call-pair-and-slider.md`](./58-fact-panel-call-pair-and-slider.md) |
| `AC-DS-687-06` | Files `02` through `57` remain in place (`55` keeps the short row-of-four exception), and the running AI returns the `F1`–`F8` completion report | [`58-fact-panel-call-pair-and-slider.md`](./58-fact-panel-call-pair-and-slider.md) |

---

## Strictly Avoid Index (688)

These criteria sit beside `AC-001` through `AC-DS-687-06`. They do not replace them.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-688-01` | The ban list in file `59` names cards, the chip, black-headline ink, hover, CSS3, the slider, and the call pair | [`59-strictly-avoid.md`](./59-strictly-avoid.md) |
| `AC-DS-688-02` | `.ai-memory/strictly-avoid.md` links file `59`. Files `46` through `58` remain the contracts | [`59-strictly-avoid.md`](./59-strictly-avoid.md) |

---

## Darkroom Slidecraft & Step-Slide Criteria

These criteria sit beside `AC-001` through `AC-DS-688-02`. They codify the additive `60`–`63` runtime contracts without replacing `02`–`59`.

| # | Criterion | Source |
|---|-----------|--------|
| `AC-DS-DARKROOM-01` | `FitStage` scales every deck uniformly inside a `1920×1080` virtual stage (`Math.min(w/1920, h/1080)`), publishes/cleans `--stage-scale`, applies `1.18x` typography compensation on `[data-fit-stage="true"]`, and leaves `SlidePreview` thumbnails scaled via `width / 1920` without `--stage-scale` | [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md) |
| `AC-DS-DARKROOM-02` | All deck slides pass the closed 22-type Zod v5 `SLIDE_CONTENT_CONTRACTS` (`SLIDE_CONTRACTS_VERSION = 5`), `normalize3DBullets` (`description.bullets[]` 1–6), and second-pass `densityCheck` (`checkDensity` / `assertDensity`) | [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md) |
| `AC-DS-DARKROOM-03` | All four step-slide engines implement `FocusTimelineHandle` (`tryAdvance`, `setStep`, `getStep`, `getStepCount`, `replay`) so `SlideDeckPage` consumes step navigation internally before advancing `linearSlides` at boundaries | [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md), [`61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md) |
| `AC-DS-DARKROOM-04` | `StepTimelineSlide` renders `.with-dot-lattice`, three vertical rails (`base`, `active` glow, `hover-preview`), zero-reflow `data-state="active\|adjacent\|far"` depth tokens (`blur(0\|1.2px\|2.5px)`), rotating `lift`/`slide`/`parallax` variants, and `STEP_TIMING_PRESETS` | [`61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md), [`62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md) |
| `AC-DS-DARKROOM-05` | `StepsChain3DSlide` animates `STEPS_CHAIN_3D_DEPTH` strictly via WAAPI `sampleSpringProgress` (`damping: 14, stiffness: 180, mass: 1`) with `+80ms` marker overshoot, traveling rail light pulse, `rotateX` tilt, zero layout-property animation, and strict click-only zero-hover (`:focus-visible` ring only, autoplay disabled) | [`61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md) |
| `AC-DS-DARKROOM-06` | Light themes (`github-light`, `paper-ink`) use non-white radial washes (`hsl(212 40% 97%)`, `hsl(42 60% 95%)`), remap `--cream`/`--white` to dark ink, and enforce `text-shadow: none` opt-outs alongside `.brand-logo-shadow` suppression | [`62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md) |
| `AC-DS-DARKROOM-07` | Presenter chrome (`.controller-pill`, `.chrome-surface`) isolates permanently dark `--chrome-bg` (`0 0% 7%`), `--chrome-fg`, and `--chrome-border-strength` tokens regardless of active theme, while all 9 `.capsule-*` variants meet WCAG AA `>= 4.5:1` without inline color styles | [`62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md) |
| `AC-DS-DARKROOM-08` | `resolveSlideTransitionConfig` resolves enter/exit motion via the 5-layer precedence (`slide.content.transitionTiming` -> `slide.content.transitionTimingByType[T]` -> `deck.transitionTimingByType[T]` -> `deck.transitionTiming` -> `SLIDE_TRANSITION_CONFIG`) with all 13 `NAMED_EASINGS` and live `TransitionInspector` overrides | [`63-darkroom-slide-animations-preview-and-examples.md`](./63-darkroom-slide-animations-preview-and-examples.md) |
| `AC-DS-DARKROOM-09` | `data-reduce-motion="true"` (and `prefers-reduced-motion: reduce`) flattens Framer variants (`flattenVariants`), clamps transitions to linear crossfades, and suppresses WAAPI overshoot/ambient drift, while `data-export-mode="true"` freezes final frames for handout/PDF capture | [`63-darkroom-slide-animations-preview-and-examples.md`](./63-darkroom-slide-animations-preview-and-examples.md) |
| `AC-DS-DARKROOM-10` | Dual-screen sync uses `BroadcastChannel('riseup-deck-sync')` (`isSyncMessage` + exhaustive `handleSyncMessage`), while `.lift-hover`/`.shimmer-sweep` remain scoped to slide-stage opt-in surfaces and general UI keeps `transform: none` per file `59` | [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md), [`62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md), [`63-darkroom-slide-animations-preview-and-examples.md`](./63-darkroom-slide-animations-preview-and-examples.md) |

---

## Cross-References

| Reference | Location |
|-----------|----------|
| Full Design System | [readme.md](./readme.md) |
| Consistency Report | [99-consistency-report.md](./99-consistency-report.md) |
| Compact App UI Guidelines | [../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md](../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md) |
| Highlight and mind map | [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) |
| Anti-slop floor | [52-anti-slop-floor.md](./52-anti-slop-floor.md) |
| Hover, quota bar, design logger | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) |
| Weak-AI build checklist | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
| Small card groups | [55-small-card-groups.md](./55-small-card-groups.md) |
| Form hover strict avoid | [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md) |
| Builder record | [57-builder-record.md](./57-builder-record.md) |
| Fact panel, call pair, slider | [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md) |
| Strictly avoid index | [59-strictly-avoid.md](./59-strictly-avoid.md) |
| Darkroom slide system architecture | [60-darkroom-slide-system-architecture.md](./60-darkroom-slide-system-architecture.md) |
| Darkroom step slides and 3D chain | [61-darkroom-step-slides-and-3d-chain.md](./61-darkroom-step-slides-and-3d-chain.md) |
| Darkroom slide tokens, surfaces, and capsules | [62-darkroom-slide-tokens-surfaces-and-capsules.md](./62-darkroom-slide-tokens-surfaces-and-capsules.md) |
| Darkroom slide animations, preview, and examples | [63-darkroom-slide-animations-preview-and-examples.md](./63-darkroom-slide-animations-preview-and-examples.md) |
