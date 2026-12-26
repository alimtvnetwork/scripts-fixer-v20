---
name: follow-ui-ux-design-system
description: "Autonomously construct production-grade marketing websites, blogs, dashboards, navigation systems, avant-garde mega menus, buttons, and responsive sections by strictly following grounded design system specifications without inventing values or hallucinating aesthetics."
---

# Follow UI/UX Design System Specification & Component Assembly

> **Invocation:** `@[follow-ui-ux-design-system](directory;.agents/skills/follow-ui-ux-design-system)`

> **[/goal](slashCommand;goal)** Autonomously construct production-grade marketing websites, blogs, dashboards, navigation systems, avant-garde mega menus, buttons, and responsive sections by strictly following grounded design specifications without inventing values or hallucinating aesthetics.
> **[/learn](slashCommand;learn)** Ingest the sequentially numbered design system specifications under `02-spec/07-design-system/` in exact order before authoring HTML, JSX, CSS, LESS, or Tailwind code.

**Version:** 2.1.0
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. When to Use

Activate this skill when:
- Building marketing pages, SaaS dashboards, blogs, or documentation layouts.
- Implementing navigation headers, sticky glass surfaces, or avant-garde mega panels.
- Constructing button component variants (`primary`, `solid`, `outline`, `glass`, `ghost`, `link`). Hover does not move the control.
- Designing responsive layouts, pricing tables, hero sections, and feature grids.
- Operating within website content builder modes (`?builder=1`).

---

## 2. Mandatory Reading Sequence (Strict Relative Paths — Tier-1 First)

AI agents (especially Gemini Hydrogen Low/Medium) MUST read the **authoritative Tier-1/Tier-2 cards FIRST**:

1. `02-spec/07-design-system/00-universal-ai-contract.md` — **READ FIRST.** Master Precedence Rule, `16` tokens, `300ms` motion contract (`transform: none`), `#15803D` light brand green, `4/8/12px` radius + concentric math, Krug `7` rules, `z-index` ladder.
2. `02-spec/07-design-system/76-notifications-visibility-toast-timer-and-inline-alerts.md` — **Notifications V2.** 5-tier matrix (blocking errors inline), Light+Dark WCAG AA tokens, always-visible `×`, `4s + 1s/10w` timer, hover/focus/tab-hidden pause, `role="status"`/`role="alert"`, 30s dedup, modal recession, `300ms` fade + `scaleX()`.
3. `02-spec/07-design-system/77-v2-ui-patterns-concentric-radius-badges-table-actions-and-clarity-test.md` — **V2 Patterns & Clarity Test.** 3-icons-1-menu tables, concentric radii, 4-color badges, success-is-a-system, `>= 3:1` input border, one-sun shadows, HTML 2026 primitives, `./assets/v2-examples/`, and `CL-01`–`CL-08` Clarity Test.
4. `02-spec/07-design-system/72-contrast-color-spacing-and-border-laws.md` — Robin Williams `1.5×`, `60/30/10` + Blur Test, `4/8/16/24/32/48` scale, Border Elimination + `3:1` input outline exception, Proximity Binding.
5. `02-spec/07-design-system/73-linear-density-iconography-and-ux-laws.md` — Linear 5 Decisions, ReUI `0px` sidebar title-to-icon alignment, 1-icon-set law (`Iconoir`, `Phosphor`, `Heroicons`, `Tabler`), 6 UX laws, Airbnb 5 search-sheet rules, unified button contract (`>= 44px`, locked loading, focus ring, disabled reason).
6. `02-spec/07-design-system/74-skeletons-speed-and-motion-catalog.md` — 6 perceived-speed patterns (`CLS = 0` L->R skeletons, `1 KB` LQIP, `scaleX()`, optimistic rollback), reconciled ADOPTED vs BANNED micro-interactions (`300ms` accordion per `00-`).
7. `02-spec/07-design-system/75-css-units-typography-search-ux-and-f-pattern-layout.md` — CSS unit matrix (`rem`/`%`/`vw`/`em`/`px`), house font stack (`Ubuntu`/`Poppins`/`JetBrains Mono`), 5-fix search bar (`⌘K`, `180ms` debounce, 2-stage `Esc`), F-pattern scanning.
8. **Load ONLY the matching Tier-2 component card when relevant:**
   - `02-spec/07-design-system/66-app-shell-menus-and-sitemap.md` (shell/menus)
   - `02-spec/07-design-system/67-kanban-board-and-pointer-dnd.md` (kanban)
   - `02-spec/07-design-system/68-notifications-toasts-and-banners.md` (tier taxonomy companion to `76-`)
   - `02-spec/07-design-system/69-glossy-buttons-tables-modals-and-states.md` (buttons/tables/modals/states)
   - `02-spec/07-design-system/70-slide-presentation-craft-contrast-and-glow-restraint.md` (slides)
   - `02-spec/07-design-system/71-bug-recorder-media-truth-gate.md` (bug recorder)

### Reference Archive (Read ONLY when explicitly tasked — `00-`, `76-`, `77-` override any conflict)
- Legacy layout/component references: `02-design-principles.md`, `04-typography.md`, `05-spacing-layout.md`, `10-header-navigation.md`, `11-button-system.md`, `16-theme-catalogue-and-palettes.md`, `21-css3-animations-and-interactions.md`, `25-page-assembly.md`, `33-mega-menu-components.md`, `36-website-content-builder-mode.md`, `37-image-specifications.md`, `38-card-and-pricing-components.md`, `41-homepage-and-blog-sections.md`, `46-contrast-play-notification-and-instance-bars.md`, `47-css3-03s-motion-waterdrop-and-glow-restraint.md`, `48-compact-buttons-border-radius-and-icon-grouping.md`, `49-design-system-dry-architecture-and-anti-patterns.md`, `50-ai-and-reviewer-design-checklist.md`, `51-neuromarketing-highlight-and-mind-map.md`, `54-weak-ai-build-checklist.md`, `55-small-card-groups.md`, `56-input-hover-and-strict-avoid.md`, `57-builder-record.md`, `58-fact-panel-call-pair-and-slider.md`, `59-strictly-avoid.md`, `65-spatial-breathing-proximity-and-whitespace-ux.md`.

## 3. Core Architectural Rules

1. **Total Ban on Invented Values:** Every hex, pixel, millisecond, and cubic-bezier easing MUST originate from `02-spec/07-design-system/`.
2. **Pure DOM Text Rendering Mandate:** Never flatten text into raster images. All copy must be live selectable HTML elements (`<h1>`, `<h2>`, `<p>`, `<span>`).
3. **Strict Relative Git Paths:** No absolute paths or `file:///` URIs.
4. **Strict Lowercase File Naming:** All generated files must be lowercase kebab-case.
5. **Strict Boolean Standards:** Positive booleans evaluated implicitly (`if isReady`). Zero explicit `== true`.
6. **Step-3 Clarity & Headless Browser Pixel QA:** Validate modified pages with `npm run test:clarity` (`e2e/clarity-and-notifications.spec.ts`) at `1440x900` & `390x844` (`CL-01`–`CL-08`: `0` horizontal overflow, `0` overlapping clickable rects, `>= 4.5:1` text contrast, `>= 3:1` input outline, `300ms` transitions, toast lifecycle, `0` console/CSRF errors). Run `python linter-scripts/check-design-system.py --files <changed>`.
