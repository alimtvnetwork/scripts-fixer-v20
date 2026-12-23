# AI-Adaptable Design System

> **/goal** Master and enforce the architectural standards, specifications, and CI/CD validation rules for 07 Design System.
> **/learn** Read the sequentially ordered specification files in this directory, follow the actionable CI/CD checklist, and apply mandatory rules before generating code.

## 🎯 Actionable AI Agent Reading & Learning Checklist

Before authoring components or generating code, AI agents MUST read and master the specifications in this directory in the following sequence:

- [ ] `/learn` **Phase 1: Visual Fundamentals**
  - Read [`02-design-principles.md`](./02-design-principles.md) — 60/30/10 visual balance, 4-plane depth hierarchy, single-accent Von Restorff.
  - Read [`03-theme-variable-architecture.md`](./03-theme-variable-architecture.md) — CSS custom properties single source of truth.
  - Read [`04-typography.md`](./04-typography.md) — Fluid typography scale (`clamp()`), line height ratios, tabular numerals.
- [ ] `/learn` **Phase 2: Core Components & Layout**
  - Read [`05-spacing-layout.md`](./05-spacing-layout.md) — Spacing scale, container max-widths, responsive breakpoints.
  - Read [`06-borders-shapes.md`](./06-borders-shapes.md) — Border radii tokens, hairlines over drop shadows.
  - Read [`08-motion-transitions.md`](./08-motion-transitions.md) & [`11-button-system.md`](./11-button-system.md) — Deceleration curves, button variants.
- [ ] `/learn` **Phase 3: Multi-Theme Catalog & Machine-Readable Tokens**
  - Read [`16-theme-catalogue-and-palettes.md`](./16-theme-catalogue-and-palettes.md) — 8 distinct theme families.
  - Inspect [`tokens/design-tokens.json`](./tokens/design-tokens.json) & [`17-theme-tokens.json`](./17-theme-tokens.json) — Programmatic token data.
  - Master [`tokens/theme-palette.less`](./tokens/theme-palette.less) — Parametric LESS mixins (**LESS is explicitly preferred over CSS**).
- [ ] `/learn` **Phase 4: Materiality, Interactions & AI Training**
  - Read [`18-dark-mode-and-materiality.md`](./18-dark-mode-and-materiality.md) — 4-plane depth steps, grain overlays, progressive blur.
  - Read [`19-modern-motion-and-sliding-interactions.md`](./19-modern-motion-and-sliding-interactions.md) — Multi-card sliding carousels, reset loops.
  - Read [`20-ai-training-and-checklist-guide.md`](./20-ai-training-and-checklist-guide.md) — Anti-AI-slop rubric, 5-question above-the-fold contract.
- [ ] `/learn` **Phase 5: Modern CSS3 & Building Blocks**
  - Read [`21-css3-animations-and-interactions.md`](./21-css3-animations-and-interactions.md) — Marquees, fluid accordions, neon borders.
  - Read [`22-native-css-select-and-border-shapes.md`](./22-native-css-select-and-border-shapes.md) — `base-select`, `::picker(select)`, `border-shape`.
  - Read [`23-building-block-components.md`](./23-building-block-components.md) — Curriculum cards, 4-cell subgrids, standalone SVGs.
  - Read [`38-card-and-pricing-components.md`](./38-card-and-pricing-components.md) — 3-tier pricing tables and floating editorial containers.
  - Read [`41-homepage-and-blog-sections.md`](./41-homepage-and-blog-sections.md) — The 15 flagship homepage sections and complete blog editorial templates.
- [ ] `/learn` **Phase 6: Slide Presentation Engine & Canvas Architecture**
  - Read [`24-slide-presentation-system.md`](./24-slide-presentation-system.md) — Fixed 16:9 canvas scaling (`1920×1080`), dual-screen presenter console (`/present`), BroadcastChannel sync, webcam PIP, step reveals, overview grid (`G`), top jumper (`J`).
  - Read [`27-slide-canvas-and-themes.md`](./27-slide-canvas-and-themes.md) — Virtual canvas scale math, 10 production themes (`bright-gold` default, `noir-gold`, `vscode-dark`, `dracula`, `monokai`, `github-light`, `paper-ink`, `macos-sonoma`, `windows-11`, `navy-blue`), and the Light Theme Contract.
  - Read [`40-theme-switch.md`](./40-theme-switch.md) — 8 slide themes, shared color variables, and the runtime color switch.
  - Read [`28-slide-layouts.md`](./28-slide-layouts.md) — Base slot models and closed layout union.
  - Read [`29-slide-navigation-and-builder.md`](./29-slide-navigation-and-builder.md) — HUD, transitions, keys, slide builder.
  - Read [`30-slide-palette-type-and-shell.md`](./30-slide-palette-type-and-shell.md) — Dark amber palette, type scale, shell layers.
  - Read [`31-slide-controller-buttons.md`](./31-slide-controller-buttons.md) — Floating HUD controller pill, action buttons, webcam PIP overlay, timer, dots.
  - Read [`42-slide-quiz-preview-chrome-and-default-shadows.md`](./42-slide-quiz-preview-chrome-and-default-shadows.md) — Default text/box shadow pair, presentation option cards, botanical-light quiz theme, keyboard shortcut matrix, center-stage layout.
  - Read [`32-slide-color-options.md`](./32-slide-color-options.md) — 10-step gradient precision system ($S_0$–$S_9$) across 7 flagship themes, per-slide gradient editor, pill presets, 9-cell align.
  - Read [`42-slide-step-and-sound-system.md`](./42-slide-step-and-sound-system.md) — `StepTimelineSlide` vs `AdvanceStepSlide`, active focus rows, and Web Audio API synthesis engine.
  - Read [`43-slide-webcam-overlay.md`](./43-slide-webcam-overlay.md) — Presenter webcam PIP overlay, squircle gold rim, S/M/L/XL presets, auto-frame, and hotkeys.
  - Read [`44-slide-presenter-inspector-and-handouts.md`](./44-slide-presenter-inspector-and-handouts.md) — Presenter inspector route (`/slides/inspector`), 3-up printable handouts, and print mode.
- [ ] `/learn` **Phase 6b: Master Slide Layout Catalog & Pure DOM Typography**
  - Read [`34-slide-layout-catalog.md`](./34-slide-layout-catalog.md) — Non-Image Text Mandate and 20 master enterprise slide layouts.
- [ ] `/learn` **Phase 6c: Live Slide Builder Mode & Canvas Inspector**
  - Read [`35-slide-builder-canvas-inspector.md`](./35-slide-builder-canvas-inspector.md) — Decoupled dual-store architecture, 7 visual layers, draggable `BuilderPanel`, layout switcher, and headless PDF.
- [ ] `/learn` **Phase 6c2: Darkroom Slidecraft Engine, Step Slides, Tokens & Examples**
  - Read [`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md) — Virtual `1920x1080` `FitStage`, `SlidePreview`, `SlideStage` 6-layer z-stack, 22-type Zod v5 `SLIDE_CONTENT_CONTRACTS`, `densityCheck`, Vite glob loader, and `BroadcastChannel('riseup-deck-sync')`.
  - Read [`61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md) — `FocusTimelineHandle`, `StepTimelineSlide` dot lattice & depth states (`active`/`adjacent`/`far`, `lift`/`slide`/`parallax`), `StepsChain3DSlide` WAAPI `14/180/1` spring + click-only zero-hover, `FocusTimelineSlide`, and `AdvanceStepSlide`.
  - Read [`62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md) — `:root` HSL triplets, 10-theme matrix, light-theme non-white radial washes, text-weight bevels & opt-outs, `--chrome-*` pinned controller isolation, 9-color `.capsule-*` system, and `59-strictly-avoid.md` reconciliation.
  - Read [`63-darkroom-slide-animations-preview-and-examples.md`](./63-darkroom-slide-animations-preview-and-examples.md) — 5-layer `resolveSlideTransitionConfig`, `NAMED_EASINGS`, `TitleSlide` `DELAY` cascade, `SlideSoundManager`, `data-reduce-motion` / `data-export-mode` / `data-pixel-snap`, presenter/dev overlays, and curated JSON/TSX/CSS examples.
- [ ] `/learn` **Phase 6d: Precision Navigation & Mega Menu System**
  - Read [`10-header-navigation.md`](./10-header-navigation.md) & [`33-mega-menu-components.md`](./33-mega-menu-components.md) — Sticky `72px` glass header, `SlideSwapLabel` CSS keyframes, growing left hairline, 3D flip promo card, and safe-region hover mechanics.
- [ ] `/learn` **Phase 6e: Website Content Builder Mode & In-Page Visual Editor**
  - Read [`36-website-content-builder-mode.md`](./36-website-content-builder-mode.md) & [`26-visual-builder.md`](./26-visual-builder.md) — In-page review-only editor: `contentEditable`, media replacement modal, menu editor, and ZIP export.
  - Read [`57-builder-record.md`](./57-builder-record.md) — The live click record: original `before`, current `after`, history stack, breadcrumb, and source file key.
- [ ] `/learn` **Phase 6f0: Bright Gold Tech, Logo & Theme Switch**
  - Read [`05-bright-gold-tech/readme.md`](./05-bright-gold-tech/readme.md), [`39-logo-construction.md`](./39-logo-construction.md), and [`40-theme-switch.md`](./40-theme-switch.md).
- [ ] `/learn` **Phase 6f: Standalone Image & Banner Specifications**
  - Read [`37-image-specifications.md`](./37-image-specifications.md) — Canvas geometries, safe zones, text rules, and image palette.
  - Read [`45-ai-visual-whitespace-discipline.md`](./45-ai-visual-whitespace-discipline.md) — Whitespace-first mandate for AI-generated images: 5-zone text budget, spacing minimums, separated segments, pre-delivery self-check.
- [ ] `/learn` **Phase 7: AI-Adaptable Modern SaaS Design System**
  - Read [`02-ai-system-design/readme.md`](./02-ai-system-design/readme.md) — Variable-driven theme swapping (Pink to Green), sticky nav, search module, "Join Us" CSS3 text-slide animation, "Climate AI" highlight, and "Team Greenhouse" section.
- [ ] `/learn` **Phase 8: Sweet Digs Design System & Interactive Theme Tester**
  - Read [`03-sweet-digs-design-system/readme.md`](./03-sweet-digs-design-system/readme.md) — Master index and token flow for the Sweet Digs system.
  - Live token reference and surface preview: [`src/pages/DesignSystem.tsx`](../../src/pages/DesignSystem.tsx) — Live docs preview for tokens, chip contrast, cards, hover contracts, and quota bar (`theme-tester/index.html` static prototype retired).
- [ ] `/learn` **Phase 9: White Blue Theme Design System (3-Format Color Standard)**
  - Read [`04-white-blue-theme/readme.md`](./04-white-blue-theme/readme.md) — Master index, 4-tier token flow, alternating band rhythm (`light` -> `soft` -> `dark` -> `void`), and blind-AI checklist.
  - Read [`04-white-blue-theme/01-colors-typography-and-tokens.md`](./04-white-blue-theme/01-colors-typography-and-tokens.md) — Complete 3-format color tables (`HEX`, `RGB`/`RGBA`, `HSL` + `OKLCH`), `Ubuntu` + `Poppins` + `JetBrains Mono` typography, gradients, and brand-tinted shadows.
  - Read [`04-white-blue-theme/02-header-mega-menu-and-footer.md`](./04-white-blue-theme/02-header-mega-menu-and-footer.md) — Sticky `72px` glass header, `SlideSwapLabel` nav links, safe-region hover Mega-Menu with 3D Flip Promo Card, and soft-band footer.
  - Read [`04-white-blue-theme/03-buttons-motion-and-interactions.md`](./04-white-blue-theme/03-buttons-motion-and-interactions.md) & [`04-white-blue-theme/04-cards-heroes-and-section-library.md`](./04-white-blue-theme/04-cards-heroes-and-section-library.md) — `WhiteBlueButton`, `.shine-sweep` [SUPERSEDED BY 56- & 59-], `.pointer-fill`, `card-premium`, Split Hero `CapabilityStack`, Sticky-Note Workflow Board, and Fluted Glass `ScrollStack`.
- [ ] `/learn` **Phase 10: Compact Desktop App UI, Contrast Play & Restraint Standards**
  - Read [`46-contrast-play-notification-and-instance-bars.md`](./46-contrast-play-notification-and-instance-bars.md) — Dark-glass Notification Bar & Stacked Toast Deck tokens, 5 severities, 8 categories, WCAG `>= 4.5:1` contrast play, and Instance/Path/Prompt Tree contrast.
  - Read [`47-css3-03s-motion-waterdrop-and-glow-restraint.md`](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) — Mandatory `0.3s` CSS3 transitions, zero icon position shift, fade/tint/water-drop feedback, Tree View hover glow cap, pinch-of-salt `text-shadow`, and anti-purple/pink/gradient rules.
  - Read [`48-compact-buttons-border-radius-and-icon-grouping.md`](./48-compact-buttons-border-radius-and-icon-grouping.md) — `h-6`/`h-7`/`h-8` compact scale, icon-led capsules, `2px`–`4px` reduced radii, borderless `<select>`, and `280px` sidebar width budget.
  - Read [`49-design-system-dry-architecture-and-anti-patterns.md`](./49-design-system-dry-architecture-and-anti-patterns.md) — Parameterized `SegmentedCapsule` + `CapsuleSelect`, symmetric `PathActionRow`, and tokenized mixins replacing `!important` overrides.
  - Read [`50-ai-and-reviewer-design-checklist.md`](./50-ai-and-reviewer-design-checklist.md) — Executable Blind-AI gate checklist, Human Reviewer scorecard, and DOM/CSS contract assertions.
  - Enforce [`../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md`](../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md) — Coding-guideline token enforcement rules.
- [ ] `/learn` **Phase 11: Neuromarketing Highlight and Mind Map (additive — do not drop Phases 1–10)**
  - Read [`51-neuromarketing-highlight-and-mind-map.md`](./51-neuromarketing-highlight-and-mind-map.md) — Approved chip yellow `#ffda46` with ink `#181208`, three-line highlight headline, thin-border mind map, and the ban on deleting older rules.
  - Follow [`../../01-prompts/10-ui-and-design/11-neuromarketing-highlight-and-mind-map.md`](../../01-prompts/10-ui-and-design/11-neuromarketing-highlight-and-mind-map.md) when building that headline or map.
- [ ] `/learn` **Phase 12: Anti-Slop Floor, Hover, Quota Bar, and Design Logger (additive — do not drop Phases 1–11)**
  - Read [`52-anti-slop-floor.md`](./52-anti-slop-floor.md) — Page floor, named exceptions for the file `51` chip and the quota bar, and the ban on installing skill packs.
  - Read [`53-hover-progress-and-design-logger.md`](./53-hover-progress-and-design-logger.md) — One hover kind, the approved dark left stripe, the light shade / right stripe / invert, the quota bar, and the development-only design logger.
  - Execute [`54-weak-ai-build-checklist.md`](./54-weak-ai-build-checklist.md) — Part A then Part B, one box at a time.
  - Follow [`../../01-prompts/10-ui-and-design/12-ui-floor-hover-and-design-logger.md`](../../01-prompts/10-ui-and-design/12-ui-floor-hover-and-design-logger.md) when building a hover, a quota bar, or the design logger.
- [ ] `/learn` **Phase 13: Small Card Groups and the Completion Report (additive — do not drop Phases 1–12)**
  - Read [`55-small-card-groups.md`](./55-small-card-groups.md) — Peer cards are `1`, `2`, or `4`. `3` is a decision trio only. Five or more peer cards fails.
  - Execute Part C of [`54-weak-ai-build-checklist.md`](./54-weak-ai-build-checklist.md).
  - Follow [`../../01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md`](../../01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md) and return its completion report.
- [ ] `/learn` **Phase 14: Form Input Hover and Strict Avoid (additive — do not drop Phases 1–13)**
  - Read [`56-input-hover-and-strict-avoid.md`](./56-input-hover-and-strict-avoid.md) — Input radius ceiling, small labels, solid green button, and the pass/fail hover table.
  - Execute Part D of [`54-weak-ai-build-checklist.md`](./54-weak-ai-build-checklist.md).
  - Follow [`../../01-prompts/10-ui-and-design/14-input-hover-strict-avoid.md`](../../01-prompts/10-ui-and-design/14-input-hover-strict-avoid.md) and return its completion report.
- [ ] `/learn` **Phase 15: Fact Panel, Call Pair, and Awansoft Slider (additive — do not drop Phases 1–14)**
  - Read [`58-fact-panel-call-pair-and-slider.md`](./58-fact-panel-call-pair-and-slider.md) — Four facts in two rows of two, one headline phrase, the joined call pair, and the Awansoft slider.
  - Execute Part F of [`54-weak-ai-build-checklist.md`](./54-weak-ai-build-checklist.md).
  - Follow [`../../01-prompts/10-ui-and-design/16-fact-panel-and-slider.md`](../../01-prompts/10-ui-and-design/16-fact-panel-and-slider.md) and return its completion report.
- [ ] `/learn` **Phase 16: Strictly Avoid Index (additive — do not drop Phases 1–15)**
  - Read [`59-strictly-avoid.md`](./59-strictly-avoid.md) — One ban list for cards, neuromarketing, contrast, hover, CSS3, the fact panel, the call pair, and the slider. Files `46` through `58` stay the contracts.
- [ ] `/learn` **Phase 17: Universal UI Polish, Mind-Map Canvas, Slides & Bug Recorder HUD (additive — do not drop Phases 1–16)**
  - Read [`64-universal-ui-polish-mindmap-and-bug-recorder.md`](./64-universal-ui-polish-mindmap-and-bug-recorder.md) — Contrast dual tokens (`wp-exam`), `Apple-Dark`/`Apple-Light` slide tokens (`<= 2px` shadow blur), interactive Mind-Map Bezier contract, and Universal Bug Recorder `[data-recorder-ui="true"]` exclusion.
- [ ] `/learn` **Phase 18: Spatial Breathing, Proximity & Typography Measure (additive — do not drop Phases 1–17)**
  - Read [`65-spatial-breathing-proximity-and-whitespace-ux.md`](./65-spatial-breathing-proximity-and-whitespace-ux.md) & [`ui-ux-spatial-breathing-and-whitespace.md`](../../.agents/rules/ui-ux-spatial-breathing-and-whitespace.md) — `30%–50%` negative space floor, Wertheimer `Outer >= 2× Inner` proximity, `Focal >= 2× Standard` isolation, Bringhurst `45–75ch` prose measure, subtract-before-squeezing, and native 6-point UX Breathing Audit.
- [ ] `/learn` **Phase 19: Tier-1 Contract & Video-Extracted UI/UX KB Cards (`Plan 569` + `Plan 572`, additive — do not drop Phases 1–18)**
  - Read [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) FIRST on every routine UI task (16 tokens, 6 motion primitives, Krug 7 rules, `z-index` ladder, quick rules table).
  - Read [`72-contrast-color-spacing-and-border-laws.md`](./72-contrast-color-spacing-and-border-laws.md), [`73-linear-density-iconography-and-ux-laws.md`](./73-linear-density-iconography-and-ux-laws.md), [`74-skeletons-speed-and-motion-catalog.md`](./74-skeletons-speed-and-motion-catalog.md), and [`75-css-units-typography-search-ux-and-f-pattern-layout.md`](./75-css-units-typography-search-ux-and-f-pattern-layout.md).

---

## Offered Design Systems & Multi-Theme Catalog

The slide switcher has 8 themes. The procedure, the count, and the CSS are [`40-theme-switch.md`](./40-theme-switch.md). The 9 rows below are reference families. They are not the switcher. Do not add them to `data-theme` unless file 40 is edited with all six colors.

| Short-Form ID | Theme Name | Base Ground | Accent | Mood & Best For |
|:---|:---|:---|:---|:---|
| `WHITE-BLUE` | White Blue Enterprise Editorial | `#FFFFFF` / `rgb(255, 255, 255)` / `hsl(0, 0%, 100%)` | `#2563EB` (`rgb(37, 99, 235)`, `hsl(221, 83%, 53%)`) / `#822EE8` | Light-first B2B SaaS, cloud ERP/CRM platforms, enterprise consulting |
| `LIGHT-TRUST` | Light High-Trust Editorial | `#ffffff` | `#6366f1` / `#f43f5e` | Clean SaaS, education, agency, certification portals |
| `DARK-NAVY` | Dark Obsidian Navy | `#0b1329` | `#8b5cf6` (Electric Violet) | AI engineering, developer tools, technical infrastructure |
| `CORP-GOLD` | Corporate Gold | `#0f172a` | `#facc15` (Gold) / `#10b981` | High-authority corporate events, keynote presentations |
| `CYBER-INDIGO`| Cyber Indigo Slate | `#030712` | `#6366f1` (Neon Indigo) | Dark-first developer dashboards, cyber security |
| `VSCODE-DARK` | VS Code Modern Dark | `#1e1e1e` | `#007acc` (Editor Blue) | Code-heavy developer tools, IDE extensions |
| `TOKYO-NIGHT` | Tokyo Night Storm | `#1a1b26` | `#bb9af7` (Magenta) | Modern developer portals, aesthetic CLI docs |
| `ONEDARK-PRO` | One Dark Pro | `#282c34` | `#61afef` (Chalky Blue) | Syntax themes, terminal output documentation |
| `WARM-PAPER`  | Warm Editorial Craft | `#fbf9f6` | `#ffad01` (Brand Amber) | Long-form reading, book publishers, research specs |

---

## Offered CSS3 Animations & Transitions

All animations are hardware-accelerated (`transform` and `opacity`) and include mandatory `prefers-reduced-motion` fallbacks:

| Animation Name | Keyframe / Method | Timing | Visual Effect & Purpose |
|:---|:---|:---|:---|
| **Hover Card Lift** `[SUPERSEDED BY 56- & 59-]` | `translateY(-4px)` + shadow | 300ms `@ease-emphasized` | Historical note only; active rule bans hover transforms (`transform: none`) |
| **Interactive Row Highlight** `[SUPERSEDED BY 56- & 59-]` | `padding-left` + left pill | 250ms `@ease-emphasized` | Historical note only; active rule keeps layout geometry fixed (`padding-left` static) |
| **Infinite Marquee Ticker** | `translateX(-50%)` | 35s linear infinite | Continuous horizontal drift for tech badges (pauses on hover) |
| **Zero-JS Fluid Accordion** | `grid-template-rows: 0fr -> 1fr` | 300ms `@ease-emphasized` | Smooth height expansion without pixel calculation hacks |
| **Rotating Neon Border** | `conic-gradient` via `@property` | 6s linear infinite | Continuous electric border sweep around hero containers |
| **Ambient Status Glow** | `box-shadow` pulse | 2.5s infinite | Breathing green/violet halo around live system indicators |
| **Masked Text Reveal** | `clip-path: inset()` | 700ms `@ease-emphasized` | Editorial headline reveal sliding upward from mask |

---

## Styling Technology: CSS Custom Properties & Tailwind (`56-`/`64-`)

> [!IMPORTANT]
> **Native CSS custom properties + Tailwind utility tokens are active across React and Go UI views.** (Supersedes historical LESS preference below for all new components.)
> Historical LESS specs preserved:
- [`23-building-block-components.md`](./23-building-block-components.md) — Curriculum cards, 4-cell subgrids, and interactive list rows.
- [`38-card-and-pricing-components.md`](./38-card-and-pricing-components.md) — 3-Tier modular pricing tables and floating editorial cards.

---

> [!IMPORTANT]
> **CRITICAL AI INSTRUCTION:** This `readme.md` file is the primary entry point for this directory. AI agents MUST read this file first before exploring other files in this folder.

**Version:** 4.3.0
**Updated:** 2026-10-02
**Status:** Active
**AI Confidence:** See [`98-confidence-report.md`](./98-confidence-report.md). Bright gold tech is the deck an agent can build today.
**Ambiguity:** The website builder is file 26 only. Slide types `usp-strike` and `bullets` have no component. A black slide catalog is not in this folder.

---

## Overview

This is the **canonical design system specification** for the project. It defines all visual behavior, interaction patterns, multi-theme architecture, color tokens, motion rules, and component construction guidance in a single, portable reference. Any AI agent or human contributor reading this specification should be able to:

1. **Reproduce** the current visual language on a new website
2. **Extend** the system with new pages and components that remain visually consistent
3. **Re-theme** the entire design by selecting from the standardized multi-theme catalog (Navy & Purple, VS Code themes, Heatmaps, or Warm Editorial)
4. **Migrate** the system to WordPress or any other CMS without rewriting component logic

The design system follows a **variable-driven architecture**: all colors, spacing, borders, and visual tokens are defined as CSS custom properties (HSL and OKLCH formats) in a single root file. Components never use hardcoded color values — they reference semantic tokens. Changing a token propagates to every component that uses it.

All animations and transitions prioritize **GPU-composited CSS3 transforms and opacity** — no heavy runtime libraries gating initial content paints.

---

## Design Philosophy

| Principle | Description |
|-----------|-------------|
| **Variable-First** | Every color, spacing, and visual property comes from a CSS custom property. No hardcoded values in components. |
| **Semantic Tokens** | Colors are named by purpose (`--primary`, `--accent`, `--muted`), not by value (`--purple`, `--pink`). |
| **HSL & OKLCH Color Models** | All colors use HSL space-separated format with OKLCH depth calculations for seamless lightness/saturation adjustments. |
| **4-Plane Depth Hierarchy** | Clear optical elevation: Base (Plane 0), Raised (Plane 1), Surface (Plane 2), and Elevated (Plane 3). |
| **60 / 30 / 10 Balance** | 60% dominant neutral, 30% structural surfaces/text, 10% purposeful accent. |
| **Single-Accent Von Restorff** | Exactly one prominent accent action per viewport to maintain unmistakable conversion focus. |
| **CSS3 Motion & Carousels** | High-performance transforms, controlled multi-card sliding loops, and instant reduced-motion fallbacks. |
| **Dark/Light Parity** | Every token has both light and dark values. Components never branch on theme — tokens handle it. |
| **Anti-AI-Slop Governance** | Concrete rejection rubrics that ban generic 3-card grids, unanchored heroes, and purple gradient soup. |
| **Portability** | Platform-agnostic. Works natively with React, Tailwind v4, static HTML, WordPress, or modern SSR frameworks. |

---

## Keywords

`design-system` · `multi-theme` · `navy-purple` · `vscode-themes` · `heatmaps` · `css-variables` · `4-plane-depth` · `sliding-carousels` · `anti-ai-slop` · `60-30-10-rule` · `von-restorff` · `typography` · `motion-system` · `ai-training`

---

## File Inventory

| # | File | Category | Description |
|---|------|----------|-------------|
| 00 | [readme.md](./readme.md) | Overview | This file — design system entry point and index |
| 01 | [02-design-principles.md](./02-design-principles.md) | Principles | Visual philosophy, consistency rules, interaction feel |
| 02 | [03-theme-variable-architecture.md](./03-theme-variable-architecture.md) | Theme | Complete CSS custom property registry — the single source of truth |
| 03 | [04-typography.md](./04-typography.md) | Typography | Font stacks, size hierarchy, weight rules, text spacing |
| 04 | [05-spacing-layout.md](./05-spacing-layout.md) | Layout | Spacing scale, container rules, grid/flex patterns, responsive breakpoints |
| 05 | [06-borders-shapes.md](./06-borders-shapes.md) | Borders | Border thickness, radius, color behavior, state changes |
| 06 | [08-motion-transitions.md](./08-motion-transitions.md) | Motion | CSS3 transition durations, easing, keyframe animations, state transforms |
| 07 | [09-code-blocks.md](./09-code-blocks.md) | Components | Code block rendering, language badges, line interaction, fullscreen |
| 08 | [10-header-navigation.md](./10-header-navigation.md) | Components | Header layout, menu structure, hover underlines, icon transitions |
| 09 | [11-button-system.md](./11-button-system.md) | Components | Button variants, slide text animation, highlight styles |
| 10 | [12-sidebar-system.md](./12-sidebar-system.md) | Components | Sidebar tree, active states, expand/collapse, search |
| 11 | [13-section-patterns.md](./13-section-patterns.md) | Patterns | Reusable section templates (hero, feature, team, CTA) |
| 12 | [14-page-creation-rules.md](./14-page-creation-rules.md) | Guide | Rules for building new pages from the design language |
| 13 | [15-wordpress-migration.md](./15-wordpress-migration.md) | Migration | CMS compatibility notes, block theme mapping, admin theming |
| 14 | [16-theme-catalogue-and-palettes.md](./16-theme-catalogue-and-palettes.md) | Multi-Theme | Navy & Purple, VS Code ecosystem, Heatmaps, and Warm Editorial palettes |
| 15 | [17-theme-tokens.json](./17-theme-tokens.json) | Token Data | Machine-readable theme JSON for programmatic consumption |
| 16 | [18-dark-mode-and-materiality.md](./18-dark-mode-and-materiality.md) | Materiality | 4-plane depth hierarchy, hairlines over shadows, progressive blur, grain, 60/30/10 |
| 17 | [19-modern-motion-and-sliding-interactions.md](./19-modern-motion-and-sliding-interactions.md) | Motion | Controlled sliding carousels, entrance grammar, section rhythm, reduced motion |
| 18 | [20-ai-training-and-checklist-guide.md](./20-ai-training-and-checklist-guide.md) | AI Training | Anti-slop rubric, 5-question above-the-fold contract, step-by-step design checklist |
| 19 | [21-css3-animations-and-interactions.md](./21-css3-animations-and-interactions.md) | Motion & Hover | CSS3 keyframes, cubic-bezier easing, darkish hover shades, line hover highlights |
| 20 | [22-native-css-select-and-border-shapes.md](./22-native-css-select-and-border-shapes.md) | Native Controls | Modern base-select, ::picker(select), and organic border-shape geometry |
| 21 | [23-building-block-components.md](./23-building-block-components.md) | Components | Curriculum card anatomy, 4-cell subgrids, standalone SVGs, LESS mixins |
| 22 | [24-slide-presentation-system.md](./24-slide-presentation-system.md) | Presentation | Webcam PIP, step reveals, dual-screen console |
| 23 | [25-page-assembly.md](./25-page-assembly.md) | Guide | Site and blog shells from the White Blue section library |
| 24 | [26-visual-builder.md](./26-visual-builder.md) | Builder | Review overlay for text, images, menu labels, in-group order |
| 25 | [27-slide-canvas-and-themes.md](./27-slide-canvas-and-themes.md) | Presentation | `1920×1080` canvas, amber tokens, JSON themes, noir-gold |
| 26 | [28-slide-layouts.md](./28-slide-layouts.md) | Presentation | Closed slide layout union |
| 27 | [29-slide-navigation-and-builder.md](./29-slide-navigation-and-builder.md) | Presentation | HUD, transition families, keys, slide builder |
| 30 | [30-slide-palette-type-and-shell.md](./30-slide-palette-type-and-shell.md) | Presentation | Dark amber palette, type scale, spotlight, shell layers |
| 31 | [31-slide-controller-buttons.md](./31-slide-controller-buttons.md) | Presentation | Floating HUD controller pill, 8-position mounting, audio synthesis, webcam PIP |
| 32 | [32-slide-color-options.md](./32-slide-color-options.md) | Presentation | 10-step gradient precision system ($S_0$–$S_9$), pill presets, relative luminance formula, 9-cell align |
| 33 | [33-mega-menu-components.md](./33-mega-menu-components.md) | Navigation | Precision mega panel dropdown, 3D flip card, growing left hairline, link staggers |
| 34 | [34-slide-layout-catalog.md](./34-slide-layout-catalog.md) | Presentation | Pure DOM text mandate and 20 master slide layout models |
| 35 | [35-slide-builder-canvas-inspector.md](./35-slide-builder-canvas-inspector.md) | Slide Builder | Dual-store architecture, 7 visual layers, selection overlays, hotkeys, acoustic audio cues, headless PDF |
| 36 | [36-website-content-builder-mode.md](./36-website-content-builder-mode.md) | Web Builder | In-page review-only builder overlay, `contentEditable` inline text editing, media modal, and ZIP diff exports |
| 37 | [37-image-specifications.md](./37-image-specifications.md) | Images | Exact canvas geometries, safe zones, text rules, and closed image palette |
| 38 | [38-card-and-pricing-components.md](./38-card-and-pricing-components.md) | Components | 3-Tier modular pricing tables, split pricing, What We Do, Ruled Paper workflow, Enterprise Hero |
| 39 | [39-logo-construction.md](./39-logo-construction.md) | Brand | Reusable SVG mark construction rules, archetypes, and theme variables |
| 40 | [40-theme-switch.md](./40-theme-switch.md) | Theme | 8 slide themes, shared color variables, and runtime color switcher |
| 41 | [41-homepage-and-blog-sections.md](./41-homepage-and-blog-sections.md) | Homepage & Blog | 15 modular homepage inspiration sections, blog index, reading progress, and editorial layout |
| 42 | [42-slide-step-and-sound-system.md](./42-slide-step-and-sound-system.md) | Slide Steps & Sound | `StepTimelineSlide` vs `AdvanceStepSlide`, focus row, Web Audio API synthesis engine |
| 42b | [42-slide-quiz-preview-chrome-and-default-shadows.md](./42-slide-quiz-preview-chrome-and-default-shadows.md) | Slide Quiz Chrome | Canonical closed-scope shadow pair (`--text-shadow-rest`, `--elevation-rest`) & presenter shortcuts (`47-` extends app UI badges only, leaving `42-` slide deck contracts intact) |
| 43 | [43-slide-webcam-overlay.md](./43-slide-webcam-overlay.md) | Webcam PIP | Presenter webcam overlay, squircle gold rim, S/M/L/XL presets, auto-frame face tracker |
| 44 | [44-slide-presenter-inspector-and-handouts.md](./44-slide-presenter-inspector-and-handouts.md) | Presenter & Print | Presenter inspector route (`/slides/inspector`), 3-up printable handouts, print mode |
| 45 | [45-ai-visual-whitespace-discipline.md](./45-ai-visual-whitespace-discipline.md) | Images | Whitespace-first mandate for AI-generated visuals |
| 46 | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) | App Contrast | Contrast play tokens, dark-glass Notification Bar & Toast Deck, 5 severities, 8 categories, Instance/Path/Prompt Tree contrast |
| 47 | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) | App Motion & Restraint | `0.3s` CSS3 transitions, zero icon shift, fade/tint/water-drop feedback, Tree View hover glow cap, pinch-of-salt `text-shadow`, anti-purple/pink/gradient rule |
| 48 | [48-compact-buttons-border-radius-and-icon-grouping.md](./48-compact-buttons-border-radius-and-icon-grouping.md) | Compact Controls | `h-6`/`h-7`/`h-8` compact scale, icon-led reduction, `2px`–`4px` radii, borderless `<select>`, `280px` TreePanel budget |
| 49 | [49-design-system-dry-architecture-and-anti-patterns.md](./49-design-system-dry-architecture-and-anti-patterns.md) | DRY Architecture | Unified `SegmentedCapsule` + `CapsuleSelect`, symmetric `PathActionRow`, tokenized mixins replacing `!important` overrides |
| 50 | [50-ai-and-reviewer-design-checklist.md](./50-ai-and-reviewer-design-checklist.md) | Checklists | Executable Blind-AI gate checklist, Human Reviewer summary scorecard, and DOM/CSS regression tests |
| 51 | [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) | Highlight & Map | Additive `#ffda46` chip, `#181208` ink, three-line highlight headline, and thin-border mind map |
| 52 | [52-anti-slop-floor.md](./52-anti-slop-floor.md) | Floor & Exceptions | Page floor rules, named exceptions for file `51`/`53`/`55`/`58`, and ban on installing skill packs |
| 53 | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) | Hover & Telemetry | Closed hover kind (`none`/`shade`/`edge-stripe`/`invert`), `#facc15` dark stripe, quota bar, dev-only design logger |
| 54 | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) | Build Checklist | Step-by-step Parts A–F checklist and Done-when verification gates |
| 55 | [55-small-card-groups.md](./55-small-card-groups.md) | Card Groups | Closed peer card counts (`1`, `2`, `4`, or `3` decision trio only) and remainder overflow control |
| 56 | [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md) | Form Hover | Input radius ceiling (`12px`–`16px`), `14px` label, still hover table, `#16A34A` -> `#166534` solid button |
| 57 | [57-builder-record.md](./57-builder-record.md) | Builder Record | Live content-builder click record (`before`, `after`, `history`, `where`, `source`, `context`) beside file `36` |
| 58 | [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md) | Fact Panel & Slider | `2×2` `#0d0e12` fact panel, one-phrase accent, joined call pair, Awansoft `7000ms` slider & `38s` logo rail |
| 59 | [59-strictly-avoid.md](./59-strictly-avoid.md) | Strictly Avoid | Ban list for cards, neuromarketing, contrast, hover, CSS3, the call pair, and the slider. Files `46`–`58` stay the contracts |
| 60 | [60-darkroom-slide-system-architecture.md](./60-darkroom-slide-system-architecture.md) | Slide Engine | Virtual `1920x1080` `FitStage`, `SlidePreview`, `SlideStage` 6-layer z-stack, 22-type Zod v5 contracts, `densityCheck`, loader, and `BroadcastChannel` sync |
| 61 | [61-darkroom-step-slides-and-3d-chain.md](./61-darkroom-step-slides-and-3d-chain.md) | Step & 3D Slides | `FocusTimelineHandle`, `StepTimelineSlide`, `StepsChain3DSlide` WAAPI `14/180/1` spring & click-only zero-hover, `FocusTimelineSlide`, and `AdvanceStepSlide` |
| 62 | [62-darkroom-slide-tokens-surfaces-and-capsules.md](./62-darkroom-slide-tokens-surfaces-and-capsules.md) | Slide Tokens & Capsules | `:root` HSL triplets, 10 themes, light-theme radial washes, text-weight bevels, `--chrome-*` isolation, 9-color `.capsule-*` variants, and `59-` reconciliation |
| 63 | [63-darkroom-slide-animations-preview-and-examples.md](./63-darkroom-slide-animations-preview-and-examples.md) | Slide Motion & Examples | 5-layer `resolveSlideTransitionConfig`, `NAMED_EASINGS`, `TitleSlide` `DELAY` cascade, `SlideSoundManager`, `data-reduce-motion` / `data-export-mode`, overlays, and examples |
| 64 | [64-universal-ui-polish-mindmap-and-bug-recorder.md](./64-universal-ui-polish-mindmap-and-bug-recorder.md) | Mind-Map & Recorder | Contrast dual tokens (`wp-exam`), `Apple-Dark`/`Apple-Light` slide tokens, interactive Mind-Map Bezier contract, and Bug Recorder HUD exclusion |
| 65 | [65-spatial-breathing-proximity-and-whitespace-ux.md](./65-spatial-breathing-proximity-and-whitespace-ux.md) | Spatial UX | `30%–50%` negative space floor, Wertheimer `2×` proximity, `2×` focal room, Bringhurst `45–75ch` measure, subtract-before-squeezing, UX audit |
| 00b | [00-universal-ai-contract.md](./00-universal-ai-contract.md) | Tier-1 Contract | Single authoritative 16-token, 6-motion, Krug 7-rule, `z-index` ladder & Plan 572 quick-rules entry point |
| 72 | [72-contrast-color-spacing-and-border-laws.md](./72-contrast-color-spacing-and-border-laws.md) | Contrast & Layout | Robin Williams `1.5×`, `60/30/10` + Blur Test, `4/8/16/24/32/48` scale, Border Elimination + `3:1` input outline, Proximity Binding |
| 73 | [73-linear-density-iconography-and-ux-laws.md](./73-linear-density-iconography-and-ux-laws.md) | Density & UX Laws | Linear 5 Decisions, ReUI `0px` sidebar alignment, 1-icon-set (`Iconoir`), 6 UX laws, Airbnb 5 search-sheet rules, unified button contract |
| 74 | [74-skeletons-speed-and-motion-catalog.md](./74-skeletons-speed-and-motion-catalog.md) | Speed & Motion | 6 perceived-speed patterns (`CLS = 0` L->R skeletons, `1 KB` LQIP, `scaleX()`), reconciled ADOPTED vs BANNED micro-interactions |
| 75 | [75-css-units-typography-search-ux-and-f-pattern-layout.md](./75-css-units-typography-search-ux-and-f-pattern-layout.md) | Units, Fonts, Search & F-Pattern | CSS unit decision matrix (`rem`/`%`/`vw`/`em`/`px`), typeface pairing (`Inter`/`Geist`/`Instrument Serif`/`Space Grotesk`), 5-fix search bar (`⌘K`, `150–200ms` debounce, 2-stage `Esc`), and Nielsen F-pattern layout rules |
| 05c | [05-bright-gold-tech/readme.md](./05-bright-gold-tech/readme.md) | Theme | Bright gold tech deck and website bands |
| 98 | [98-confidence-report.md](./98-confidence-report.md) | Meta | What an agent can build, and what it must refuse |
| 02b | [02-ai-system-design/readme.md](./02-ai-system-design/readme.md) | Sub-System | AI-adaptable modern SaaS theme swapping and section blueprints |
| 03b | [03-sweet-digs-design-system/readme.md](./03-sweet-digs-design-system/readme.md) | Sub-System | Sweet Digs HSL multi-theme architecture and zoom-free interaction suite |
| 04b | [04-white-blue-theme/readme.md](./04-white-blue-theme/readme.md) | Sub-System | White Blue Theme 3-format color architecture (`HEX`, `RGB`/`RGBA`, `HSL` + `OKLCH`), 3D flip Mega-Menu, `WhiteBlueButton`, and enterprise section library |
| 97 | [97-acceptance-criteria.md](./97-acceptance-criteria.md) | Testing | Testable criteria for design system compliance |
| 99 | [99-consistency-report.md](./99-consistency-report.md) | Meta | Consistency validation report |

---

## Darkroom Slide & Step-Slide System Reference (`60`–`63`)

Specifications `60` through `63` codify the reverse-engineered `darkroom-slidecraft` runtime additively beside [`24-slide-presentation-system.md`](./24-slide-presentation-system.md)–[`44-slide-presenter-inspector-and-handouts.md`](./44-slide-presenter-inspector-and-handouts.md) while keeping `02`–`59` intact. Any AI agent building or extending regular slides or step slides MUST execute this 4-step sequence:

1. **Stage, Contracts & Sync ([`60-darkroom-slide-system-architecture.md`](./60-darkroom-slide-system-architecture.md)):** Wrap every deck inside `FitStage` (`1920x1080`, `--stage-scale`, `1.18x` typography compensation on `[data-fit-stage="true"]`) and `SlideStage` (6-layer z-stack, 9 `content.gridPreset` wrappers, `resolveBrandStrip() === null`), validate against the 22-type Zod v5 `SLIDE_CONTENT_CONTRACTS` + `densityCheck`, and sync `/present` via `BroadcastChannel('riseup-deck-sync')`.
2. **Tokens, Themes & Capsules ([`62-darkroom-slide-tokens-surfaces-and-capsules.md`](./62-darkroom-slide-tokens-surfaces-and-capsules.md)):** Use `:root` HSL triplets across all 10 `ThemeId` presets, keep light themes (`github-light`, `paper-ink`) non-white with radial washes and `text-shadow: none` opt-outs, isolate presenter chrome via `--chrome-*`, paint pills exclusively with the 9 `.capsule-*` variants, and scope `.lift-hover`/`.shimmer-sweep` strictly to slide opt-ins so general UI obeys [`59-strictly-avoid.md`](./59-strictly-avoid.md).
3. **Four Step-Slide Engines ([`61-darkroom-step-slides-and-3d-chain.md`](./61-darkroom-step-slides-and-3d-chain.md)):** Implement `FocusTimelineHandle` (`tryAdvance`) so deck navigation short-circuits through step boundaries across `StepTimelineSlide` (dot lattice, 3 stacked rails, `active`/`adjacent`/`far` depth, `lift`/`slide`/`parallax` + `timelineLand`, `STEP_TIMING_PRESETS`), `StepsChain3DSlide` (WAAPI `14/180/1` spring, `STEPS_CHAIN_3D_DEPTH`, `+80ms` marker overshoot, traveling rail light pulse, `bullets[]`, and **click-only zero-hover**), `FocusTimelineSlide` (3/5-step window), and `AdvanceStepSlide` (vertical reel dolly).
4. **Motion, Sound, Modes & Examples ([`63-darkroom-slide-animations-preview-and-examples.md`](./63-darkroom-slide-animations-preview-and-examples.md)):** Resolve transitions through 5-layer `resolveSlideTransitionConfig` + 13 `NAMED_EASINGS` + `TitleSlide` `DELAY` cascade, trigger `SlideSoundManager` cues cleanly, flatten variants on `data-reduce-motion="true"` / `data-export-mode="true"`, wire `TransitionInspector` + `AnimationScrubber`, and copy the curated JSON/TSX/CSS templates.

---

## Variable Dependency Architecture

```
┌─────────────────────────────────────────┐
│         CSS Custom Properties           │
│  (index.css :root / .dark)              │
│  --primary, --accent, --background...   │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│       Tailwind Config Mapping           │
│  (tailwind.config.ts)                   │
│  primary: "hsl(var(--primary))"         │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│       Component Token Layer             │
│  Semantic classes: .prose-spec,         │
│  .code-block-wrapper, .checklist-block  │
│  All use hsl(var(--token)) only         │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│       Component States                  │
│  :hover, :focus, :active, .dark         │
│  Transform, opacity, box-shadow shifts  │
│  All driven by tokens + CSS3 transitions│
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│       Page-Level Composition            │
│  Pages assemble components              │
│  No page-specific colors or overrides   │
│  Consistent spacing rhythm              │
└─────────────────────────────────────────┘
```

---

## How to Re-Theme

1. Open `index.css`
2. Change HSL values in `:root { }` and `.dark { }` blocks
3. Every component, page, and interaction automatically updates
4. No component files need editing

**Example — Switch from purple/pink to teal/amber:**

```css
:root {
  --primary: 175 85% 40%;        /* was: 252 85% 60% */
  --accent: 38 92% 50%;          /* was: 330 85% 60% */
  --heading-gradient-from: 175 85% 45%;
  --heading-gradient-to: 38 92% 55%;
}
```

Every heading gradient, link color, button, code block glow, and hover effect updates instantly.

---

## Cross-References

| Reference | Location |
|-----------|----------|
| CSS Variables Source | `src/index.css` |
| Tailwind Config | `tailwind.config.ts` |
| Spec Authoring Guide | `../01-spec-authoring-guide/readme.md` |
| Docs Viewer UI Spec | `../08-docs-viewer-ui/readme.md` |
| Visual Rendering Guide | `../08-docs-viewer-ui/02-features/07-visual-rendering-guide.md` |

---

## Verification

Full compliance criteria and automated verification suites are defined in [`97-acceptance-criteria.md`](./97-acceptance-criteria.md) and tracked in [`99-consistency-report.md`](./99-consistency-report.md).
