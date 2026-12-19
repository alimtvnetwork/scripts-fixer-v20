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

## 2. Mandatory Reading Sequence (Strict Relative Paths)

AI agents MUST sequentially ingest these specification files:

1. `02-spec/07-design-system/02-design-principles.md` — 60/30/10 visual balance, 4-plane depth hierarchy, single-accent Von Restorff rule.
2. `02-spec/07-design-system/04-typography.md` — Fluid type scale (`clamp()`), Ubuntu headings, Poppins body, JetBrains Mono eyebrows.
3. `02-spec/07-design-system/05-spacing-layout.md` — Content max width (`1280px`), responsive gutters, vertical section rhythms.
4. `02-spec/07-design-system/10-header-navigation.md` — 72px sticky glass header, 12px scroll threshold, safe-region pointer physics (`pad = 14px`, 220ms debounce), `SlideSwapLabel` nav links, sticky-safe mobile drawer.
5. `02-spec/07-design-system/11-button-system.md` — 6 Button variants, 4 sizes (`sm: 36px`, `md: 44px`, `lg: 52px`, `icon: 44px`). Hover is color, border, opacity, or shadow only, for 300ms. No shine sweep, no lift, no scale.
6. `02-spec/07-design-system/16-theme-catalogue-and-palettes.md` — Multi-theme catalog, semantic color token mappings, contrast verification.
7. `02-spec/07-design-system/21-css3-animations-and-interactions.md` — Hardware-accelerated CSS3 keyframes, marquees, accordions, neon borders.
8. `02-spec/07-design-system/25-page-assembly.md` — Site and blog shells, copy length constraints.
9. `02-spec/07-design-system/33-mega-menu-components.md` — Avant-garde mega panel dropdown: 260ms entrance, multi-column grid, growing left hairline, 3D flip card.
10. `02-spec/07-design-system/36-website-content-builder-mode.md` — Website visual builder overlay, in-place text editor, diff tracking, and zip export.
11. `02-spec/07-design-system/37-image-specifications.md` — Infographics, social banners, thumbnails, safe zones, aspect ratios.
12. `02-spec/07-design-system/38-card-and-pricing-components.md` — 3-tier pricing table matrix, featured badges, floating editorial sections.
13. `02-spec/07-design-system/41-homepage-and-blog-sections.md` — 15 Flagship homepage sections and complete blog editorial templates.
14. `02-spec/07-design-system/51-neuromarketing-highlight-and-mind-map.md` — Additive. Chip `#ffda46` with ink `#181208`, three-line headline, thin-border mind map. Do not skip files 1–13 because this file exists.
15. `02-spec/07-design-system/54-weak-ai-build-checklist.md` — Additive. One hover kind, quota bar, development-only design logger. Do not skip files 1–14 because this file exists.
16. `02-spec/07-design-system/55-small-card-groups.md` — Additive. Peer cards are `1`, `2`, or `4`. `3` is a decision trio only. Return the completion report.
17. `02-spec/07-design-system/56-input-hover-and-strict-avoid.md` — Additive. Form hover does not move the control. Pale green keeps dark ink.
18. `02-spec/07-design-system/57-builder-record.md` — Additive. Content click record. File `36` stays.
19. `02-spec/07-design-system/58-fact-panel-call-pair-and-slider.md` — Additive. Four facts in two rows of two, one phrase, joined call pair, Awansoft slider.
20. `02-spec/07-design-system/59-strictly-avoid.md` — Additive ban list. Files `46` through `58` stay the contracts.
21. `02-spec/07-design-system/00-universal-ai-contract.md` — Tier-1 contract (`16` tokens, `6` motion primitives, Krug `7` rules, `z-index` ladder, Plan `572` quick rules).
22. `02-spec/07-design-system/72-contrast-color-spacing-and-border-laws.md` — Robin Williams `1.5×`, `60/30/10` + Blur Test, `4/8/16/24/32/48` scale, Border Elimination + `3:1` input outline exception, Proximity Binding.
23. `02-spec/07-design-system/73-linear-density-iconography-and-ux-laws.md` — Linear 5 Decisions, ReUI `0px` sidebar title-to-icon alignment, 1-icon-set law (`Iconoir`, `Phosphor`, `Heroicons`, `Tabler`), 6 UX laws, Airbnb 5 search-sheet rules, unified button contract (`>= 44px`, locked loading, focus ring, disabled reason).
24. `02-spec/07-design-system/74-skeletons-speed-and-motion-catalog.md` — 6 perceived-speed patterns (`CLS = 0` L->R skeletons, `1 KB` LQIP, `scaleX()`, optimistic rollback), reconciled ADOPTED vs BANNED micro-interactions.

## 3. Core Architectural Rules

1. **Total Ban on Invented Values:** Every hex, pixel, millisecond, and cubic-bezier easing MUST originate from `02-spec/07-design-system/`.
2. **Pure DOM Text Rendering Mandate:** Never flatten text into raster images. All copy must be live selectable HTML elements (`<h1>`, `<h2>`, `<p>`, `<span>`).
3. **Strict Relative Git Paths:** No absolute paths or `file:///` URIs.
4. **Strict Lowercase File Naming:** All generated files must be lowercase kebab-case.
5. **Strict Boolean Standards:** Positive booleans evaluated implicitly (`if isReady`). Zero explicit `== true`.
6. **Step-3 Headless Browser Pixel QA:** Validate modified pages with `gitmap_browser_inspect` at `1440x900` & `390x844` (`0` horizontal overflow, `0` overlapping clickable rects, `>= 4.5:1` text contrast, `>= 3:1` input outline, live scroll check). Run `python linter-scripts/check-design-system.py`.
