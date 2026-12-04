# App UI — Design System (AI Execution Prompt)

> **/goal** Standardize application UI design system architecture, component hierarchies, responsive styling, and design token hierarchies.
> **/learn** Master 10-step color ramp scales, token-driven typography, headless component primitives, and strict component size bounds (<= 300 lines).

## 🎯 Actionable CI/CD & Agent Checklist

- [ ] `/goal` Define design system tokens using CSS variables or Tailwind tokens without hardcoded hex literals in components.
- [ ] `/learn` Enforce component decomposition so that every UI component remains under the 300-line canonical size limit.
- [ ] `/goal` Implement responsive, accessible layouts following ARIA standards and keyboard navigation contracts.
- [ ] `/learn` Validate that all design specifications use relative paths and align with the master design system token catalog.

. **CRITICAL AI INSTRUCTION:** This specification is an active AI execution directive. All code generated or modified must strictly follow the rules below. This `readme.md` file is the primary entry point for this directory. AI agents MUST read this file first before exploring other files in this folder.

**Version:** 3.2.0
**Updated:** 2026-04-16
**AI Confidence:** Draft
**Ambiguity:** None

---

## Purpose

App-specific UI and design-system specifications, theming rules, component patterns, and layout conventions. This folder captures UI decisions that are specific to the application (web app, Chrome extension, plugin, CLI, etc.) rather than cross-language or cross-project.

---

## Contents

| # | Document | Focus |
|---|----------|-------|
| 02 | [02-compact-tokens-and-dry-rules.md](./02-compact-tokens-and-dry-rules.md) | Token-only dark-glass contrast, `0.3s` non-shifting motion, glow/purple bans, `2px`–`4px` compact capsules, and DRY primitives (`SegmentedCapsule`, `PathActionRow`) |

---

## Cross-References

| Reference | Location |
|-----------|----------|
| Coding Guidelines Overview | [../readme.md](../readme.md) |
| Consolidated Summary | [../../17-consolidated-guidelines/19-app-design-system-and-ui.md](../../17-consolidated-guidelines/19-app-design-system-and-ui.md) |
| Design System: Contrast Play | [../../07-design-system/46-contrast-play-notification-and-instance-bars.md](../../07-design-system/46-contrast-play-notification-and-instance-bars.md) |
| Design System: `0.3s` Motion & Anti-Purple | [../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md](../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Design System: Compact Buttons & Radii | [../../07-design-system/48-compact-buttons-border-radius-and-icon-grouping.md](../../07-design-system/48-compact-buttons-border-radius-and-icon-grouping.md) |
| Design System: DRY UI Architecture | [../../07-design-system/49-design-system-dry-architecture-and-anti-patterns.md](../../07-design-system/49-design-system-dry-architecture-and-anti-patterns.md) |
| Design System: Blind-AI & Reviewer Checklists | [../../07-design-system/50-ai-and-reviewer-design-checklist.md](../../07-design-system/50-ai-and-reviewer-design-checklist.md) |
| Design System: Highlight, mind map, approved yellow | [../../07-design-system/51-neuromarketing-highlight-and-mind-map.md](../../07-design-system/51-neuromarketing-highlight-and-mind-map.md) |
| Design System: Anti-slop floor | [../../07-design-system/52-anti-slop-floor.md](../../07-design-system/52-anti-slop-floor.md) |
| Design System: Hover, quota bar, design logger | [../../07-design-system/53-hover-progress-and-design-logger.md](../../07-design-system/53-hover-progress-and-design-logger.md) |
| Design System: Weak-AI checklist | [../../07-design-system/54-weak-ai-build-checklist.md](../../07-design-system/54-weak-ai-build-checklist.md) |
| Design System: Small card groups | [../../07-design-system/55-small-card-groups.md](../../07-design-system/55-small-card-groups.md) |
| Design System: Form hover strict avoid | [../../07-design-system/56-input-hover-and-strict-avoid.md](../../07-design-system/56-input-hover-and-strict-avoid.md) |
| Design System: Builder record | [../../07-design-system/57-builder-record.md](../../07-design-system/57-builder-record.md) |
| Design System: Fact panel, call pair, slider | [../../07-design-system/58-fact-panel-call-pair-and-slider.md](../../07-design-system/58-fact-panel-call-pair-and-slider.md) |
| Design System: Strictly avoid index | [../../07-design-system/59-strictly-avoid.md](../../07-design-system/59-strictly-avoid.md) |
| Darkroom Slide System (60-63) | [60-darkroom-slide-system-architecture.md](../../07-design-system/60-darkroom-slide-system-architecture.md), [61-darkroom-step-slides-and-3d-chain.md](../../07-design-system/61-darkroom-step-slides-and-3d-chain.md), [62-darkroom-slide-tokens-surfaces-and-capsules.md](../../07-design-system/62-darkroom-slide-tokens-surfaces-and-capsules.md), [63-darkroom-slide-animations-preview-and-examples.md](../../07-design-system/63-darkroom-slide-animations-preview-and-examples.md) |
| Smallest complete change | [../06-ai-optimization/13-smallest-complete-change.md](../06-ai-optimization/13-smallest-complete-change.md) |

> Note: The consolidated guideline filename retains the historic `app-design-system-and-ui` name for backward compatibility; the source folder uses the canonical slug `24-app-ui-design-system`.

---

## Verification & Acceptance Criteria

_Auto-generated section — see `02-spec/02-coding-guidelines/97-acceptance-criteria.md` for the full criteria index._

### AC-CG-APP-004: Application UI/UX Design System Specifications

**Given** Application UI components, design tokens, color scales, and layout patterns in `02-spec/02-coding-guidelines/24-app-ui-design-system/`.
**When** Audited against this reference specification and coding guidelines.
**Then** All UI components adhere to token hierarchies, 300-line limits, and accessible design system contracts with zero violations and exit code is 0.

**Verification command:**
```bash
python 03-ai-scripts/05-guideline-autofixer.py 02-spec/02-coding-guidelines/24-app-ui-design-system --check-only
```
**Expected:** exit 0. Zero violations.
