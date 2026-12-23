# 50 — Blind-AI Gate Checklist & Human Reviewer Design Rubric

> **/goal** Provide one deterministic, executable pre-commit verification checklist for Blind-AI agents and one fast visual review summary for human maintainers covering every specification in `46-` through `49-`.
> **/learn** Never ship UI changes until every contrast, `0.3s` motion, zero-icon-shift, water-drop, glow-cap, anti-purple, compact-radius, tight-grouping, DRY-token, and DOM/CSS regression check passes at exit code `0`.
>
> **Keep this checklist.** Also read [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) and run section 4 below it. Do not delete gates 1.1 through 1.5.

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. Blind-AI Executable Pre-Completion Gate Checklist

An AI agent implementing or refactoring any desktop/web application UI surface MUST pass **every** gate below before reporting completion:

### 1.1 Contrast Play & Dark-Glass Tokens (`46-`)

- [ ] **Dark-Glass Surface Hierarchy:** Notification Bar, Toast Deck, and Instance/Tree bars use stepped neutral surfaces (`#0c0d12`, `#101218`, `#121214/[0.98]`, `#0e1017`, `#12151f`) with `1px` hairlines (`#1e2430`, `#1e2432`, `rgba(255,255,255,0.09)`), never pure `#000000` or washed flat planes.
- [ ] **WCAG AA Text & Metadata Floor (`>= 4.5:1`):** All visible text, timestamps, `db:` tags, and badge labels reach `>= 4.5:1` (`zinc-400` `#a1a1aa` minimum on `#101218`; NEVER `zinc-500` `#71717a` for dark-mode metadata).
- [ ] **Yellow / Amber Dark Ink:** Any button or hover fill using bright yellow/amber (`#fde047`, `#facc15`) enforces `#090611` dark foreground ink.
- [ ] **No `richColors` Toast Override:** Toast stacks keep dark-glass surfaces with tinted severity icon boxes across all 5 severities (`Success`, `Info`, `Warning`, `Error`, `Critical`) and 8 category pills (`Switch`, `Credit`, `Prompts`, `Idle`, `Update`, `Email`, `Errors`, `General`).

### 1.2 CSS3 `0.3s` Motion, Zero Icon Shift & Water-Drop (`47-`)

- [ ] **Uniform `0.3s` Transition:** Every card, list row, button, dropdown, tree node, and tab transitions over `300ms cubic-bezier(0.4, 0, 0.2, 1)` on color/background/border/opacity/box-shadow.
- [ ] **Zero Icon Position Shift:** ZERO `hover:translate-x-*`, `group-hover:translate-x-*`, `hover:pl-*`, `hover:border-2`, or `hover:scale-110` shifts on icons or interactive rows.
- [ ] **Contained Water-Drop / Fade / Surface Shift:** Primary interactive controls use fade-in reveal (`.ds-reveal-actions`), surface/border tint (`.ds-btn-surface-shift`), or contained internal radial water-drop (`.ds-btn-waterdrop` with `overflow: hidden`).
- [ ] **Reduced-Motion Guard:** `@media (prefers-reduced-motion: reduce)` sets `0.01ms` / `transition: none` on all animations and pseudo-elements.

### 1.3 Glow Cap, Pinch-of-Salt `text-shadow` & Anti-Purple Discipline (`47-`)

- [ ] **Strict Glow Cap:** Outer wide/neon box-shadows (`blur > 12px` or purple blooms) are absent from buttons and cards; subtle hover glow (`<= 8px` e.g. `0 0 8px rgba(56, 189, 248, 0.12)` or `rgba(148, 163, 184, 0.16)`) is allowed ONLY on Tree View / Instance row hover items (`.ds-tree-item`, `.dark .agm-card-left-stripe.agm-hover-shade`).
- [ ] **Pinch-of-Salt `text-shadow`:** Compact badges/chips use `--ds-text-shadow-salt` (`0 1px 1px rgba(0, 0, 0, 0.35)` in dark mode), never blurry text halos; slide quiz decks keep `42-` tokens intact.
- [ ] **Purple / Pink / Gradient Ban:** ZERO `#40285e`, `#171025`, `#120a1f`, `#1f1530`, `bg-purple-*`, `border-purple-*`, `text-pink-*`, or multi-stop rainbow gradients on generic buttons (`Send`, `List`, `Deploy All`, `Calendar`, `Rerun`), navbar utility capsules, toolbars, or project cards. Purple is restricted strictly to `SubagentInstruction` semantic origin or explicit `royal-violet` theme root tokens.

### 1.4 Compact Buttons, Reduced Radii & Tight Grouping (`48-`)

- [ ] **Compact Height Scale:** Micro rows use `h-6` (`24px`), dense toolbar capsules use `h-7` (`28px`), and page toolbars use `h-8` (`32px`).
- [ ] **Icon-Led + Tooltip:** Dense view switchers (`List | Cards | Compact`) and sidebar icon buttons use compact icon segments with explicit `aria-label` and dark-glass `<Tooltip>` rather than wide multi-word pill text.
- [ ] **Reduced Radii (`2px`–`4px`):** Compact toolbars and path rows use `rounded-[3px]` or `rounded-[4px]`, and interior capsule segments use `rounded-none border-0 h-full` inside `overflow-hidden divide-x` wrappers (zero `p-0.5` gaps, zero `rounded-full` on rectangular toolbars).
- [ ] **Borderless `CapsuleSelect` & Symmetric Path Rows:** `<select>` inside capsules uses `bg-transparent border-0 focus:ring-0 appearance-none`; `DataDirRow` and `ExePathRow` align right-edge action icons via symmetric `w-[44px]` containers; `TreePanel` fits within `268px` usable width on single horizontal rows.

### 1.5 DRY Architecture & DOM/CSS Regression Tests (`49-`)

- [ ] **Single `SegmentedCapsule` & `PathActionRow`:** New or refactored capsules reuse `SegmentedCapsule` + `CapsuleSelect`, and path rows reuse `PathActionRow` rather than copy-pasting 5 `SegmentedPill*` variants.
- [ ] **Zero New `!important` Theme Overrides:** Theme switching updates `--ui-*` / `--ds-*` tokens without adding `.dark\:bg-\[\#...\] !important` selectors.
- [ ] **Automated Contract Tests:** Every touched UI module includes assertions modeled on `detailHeaderCapsuleContrast.test.ts` and `InstanceCard.test.ts` verifying:
  - Absence of `#40285e`, `#171025`, `purple-500`, `rounded-full` on rectangular toolbars, `p-0.5` pill gaps, and `hover:translate-x` icon shifts.
  - Presence of `rounded-[4px]` / `rounded-[3px]`, `rounded-none`, `duration-300`, `aria-label`, and `prefers-reduced-motion`.

```ts
// Copyable Node/Vitest DOM & CSS Contract Regression Snippet
import fs from 'node:fs';
import path from 'node:path';

export function assertCompactDesignCompliance(relFile: string): void {
  const src = fs.readFileSync(path.resolve(relFile), 'utf8');
  const forbiddenTokens = [
    '#40285e',
    '#171025',
    '#120a1f',
    'bg-purple-',
    'border-purple-',
    'hover:translate-x-',
    'group-hover:translate-x-',
    'hover:pl-',
    'richColors',
  ];
  for (const token of forbiddenTokens) {
    if (src.includes(token)) {
      throw new Error(`${relFile} contains forbidden design-system token: ${token}`);
    }
  }
  if (src.includes('divide-x') && src.includes('rounded-full') && src.includes('button')) {
    throw new Error(`${relFile} must use rounded-[4px]/[3px] instead of rounded-full on button capsules`);
  }
}
```

---

## 2. Human Reviewer Quick Summary Checklist (60-Second Visual Pass)

Use this 10-point scorecard when inspecting rendered screenshots or live PR builds:

| # | Visual Question to Check | Pass Signal | Immediate Reject Signal |
| :--- | :--- | :--- | :--- |
| **1** | **Do Notification Bars & Toasts read effortlessly?** | Deep dark-glass `#0c0d12` / `#101218` / `#121214` with `1px` hairlines and bright `zinc-100`/`zinc-300` text | Neon `richColors`, muddy `zinc-500` timestamps, or purple navbar capsule |
| **2** | **Do `DataDir` and `ExePath` icons line up on the right edge?** | Trailing icons align vertically on identical right margin | One row has 1 icon while sibling row has 2 leaving a gap |
| **3** | **Do buttons shift icons or jump when hovered?** | Icons remain 100% stationary; smooth `0.3s` tint / water-drop | Arrows/folders nudge sideways or `border-2` causes layout hop |
| **4** | **Is glow kept subtle and restrained?** | Subtle soft rim only inside Tree View / Instance row hover | Wide glowing halos or `.agm-hover-shade` purple wash over cards |
| **5** | **Are badge labels sharp without halo blur?** | Crisp `0 1px 1px rgba(0, 0, 0, 0.35)` pinch-of-salt legibility | Blurry multi-pixel colored `text-shadow` |
| **6** | **Are generic buttons free of cheap purple/pink/gradients?** | Neutral dark-glass + semantic cyan/sky/emerald/amber/rose | Purple `Send`, purple `Deploy All`, pink hover fills, rainbow gradients |
| **7** | **Are toolbars compact and icon-led?** | Tight `24px`–`28px` icon capsules (`List\|Cards\|Compact`) with tooltips | Bloated pill+text buttons overflowing narrow sidebars |
| **8** | **Are rectangular toolbars crisp `2px`–`4px` corners?** | Consistent `rounded-[3px]` / `rounded-[4px]` matching sibling inputs | Pill-shaped `rounded-full` boxes sitting next to square selects |
| **9** | **Are grouped buttons & selects seamless?** | `divide-x` flush segments (`rounded-none`), borderless `<select>` | White inner border or curved `p-0.5` gap inside capsule |
| **10** | **Is the styling DRY & theme-safe?** | Uses `SegmentedCapsule`, `PathActionRow`, and `--ds-*` tokens | Copy-pasted 100-char Tailwind strings or `!important` purple hacks |

---

## 3. Cross-References

| Reference | Location |
| :--- | :--- |
| Contrast Play & Palette Tokens | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) |
| CSS3 `0.3s` Motion, Water-Drop & Glow Rules | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Compact Buttons, Radii & Grouping | [48-compact-buttons-border-radius-and-icon-grouping.md](./48-compact-buttons-border-radius-and-icon-grouping.md) |
| DRY UI Architecture & Anti-Patterns | [49-design-system-dry-architecture-and-anti-patterns.md](./49-design-system-dry-architecture-and-anti-patterns.md) |
| Design System Acceptance Criteria | [97-acceptance-criteria.md](./97-acceptance-criteria.md) |
| Design System Consistency Report | [99-consistency-report.md](./99-consistency-report.md) |
| Highlight, mind map, approved yellow | [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) |
| Anti-slop floor | [52-anti-slop-floor.md](./52-anti-slop-floor.md) |
| Hover, quota bar, design logger | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) |
| Weak-AI build checklist | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
| Small card groups | [55-small-card-groups.md](./55-small-card-groups.md) |
| Form hover strict avoid | [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md) |
| Builder record | [57-builder-record.md](./57-builder-record.md) |
| Fact panel, call pair, slider | [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md) |
| Strictly avoid index | [59-strictly-avoid.md](./59-strictly-avoid.md) |

---

## 4. Additive Highlight and Mind-Map Gate

Run this after section 1. Do not skip section 1.

- [ ] Chip fill is flat `#ffda46`. Chip ink is `#181208`. Tension word is `#FF0000`.
- [ ] Headline is three live-DOM lines. Chip radius `0.15em` is not used on a toolbar.
- [ ] Mind-map node border is `1px solid #e2e8f0`. Connector is `2px` in the branch color. No saturated `2px` frame on every node.
- [ ] Files `46` through `49` still contain their previous bans.

---

## 5. Additive Hover, Quota, and Logger Gate

Run this after section 4. Do not skip section 1 or section 4.

- [ ] One control has one `data-hover-kind`: `none`, `shade`, `edge-stripe`, or `invert`.
- [ ] Dark instance hover uses a `3px` `#facc15` left stripe and does not scale.
- [ ] Quota fill ends at `#1af18d`. That hex is not the chip fill. The chip stays `#ffda46`.
- [ ] The design logger is absent from a production build.
- [ ] The step list in [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) was executed in order.

---

## 6. Additive Small Card Group Gate

Run this after section 5. Do not skip sections 1, 4, or 5.

- [ ] A peer group has `data-card-count` of `1`, `2`, `3`, or `4`.
- [ ] Count `3` also has `data-card-reason="decision-trio"`.
- [ ] A group of `5` or more peer cards fails.
- [ ] The completion report has `Asked` and `Completed` for tasks `C1` through `C8`.

---

## 7. Additive Form Hover Gate

Run this after section 6.

- [ ] Hover `transform` on a button, an input, a label, and a choice card is `none`.
- [ ] Solid button hover fill is `#166534` and its ink is `#FFFFFF`.
- [ ] `#F0FDF4` and `#DCFCE7` use ink `#13201B`.
- [ ] Input radius is `12px` or `16px`. A shadow blur above `2px` on that input fails.

---

## 8. Additive Fact Panel, Call Pair, and Slider Gate

Run this after section 7.

- [ ] Files `02` through `57` remain in place (`55` keeps the short row-of-four exception).
- [ ] A fact panel has `data-card-layout="2x2"` and `data-card-count="4"` on `#0d0e12` with `#ffffff` numbers, `12px` `#4ade80` kicker, `16px` radius, `1px` `#1e2432` dividers, and `transform: none`.
- [ ] A black headline does not use `#16A34A` or `#166534` for its accent phrase (pale `#13201B` uses `#166534`; black `#FFFFFF` uses `#FFFFFF` or `#4ade80`).
- [ ] The call pair (`40px` pill, white / OR `#0d0e12` / solid `#16A34A` -> `#166534`) does not translate, scale, or lift on hover.
- [ ] The slider advances every `7000ms`, pauses on hover, focus, and builder mode, uses counter `01 of NN` and `10px` frame radius without `--shadow-lift`, its arrows do not translate, and reduced motion is opacity only.
- [ ] The logo rail runs `38s` linear (`translate3d` `0` to `-50%`) across two rows (second reversed), pauses on hover, fades `8%` edges, uses `12px` tiles (not `20px`), and renders a horizontal scroller of real items under `prefers-reduced-motion: reduce`.

---

## 9. Additive Strictly Avoid Gate

Run this after section 8. Do not skip sections 1 through 8.

- [ ] [59-strictly-avoid.md](./59-strictly-avoid.md) was read. A fail row in that file is a fail.
- [ ] Files `02` through `58` are still present.

---

## 10. Additive Units, Typeface, Search Bar & F-Pattern Gate

Run this after section 9 for web/app UI work. Full spec: [75-css-units-typography-search-ux-and-f-pattern-layout.md](./75-css-units-typography-search-ux-and-f-pattern-layout.md).

- [ ] `rem` for text/spacing/controls, `%` for layouts, `vw` for full-screen sections, `px` for borders/hairlines only; no unintended nested `em` compounding.
- [ ] Typeface follows our house default (`Ubuntu` headers · `Poppins` body · `Ubuntu Mono` code/monospace) or an explicitly approved alternative (`Inter`, `Geist`, `Instrument Serif`, `Space Grotesk`).
- [ ] Search bars implement all 5 fixes (left-inside magnifier, entity-specific placeholder, right-side global `⌘K`/`/` badge, `150–200ms` debounced live results with highlighted matches, conditional clear button + 2-stage `Esc`).
- [ ] Layouts follow Nielsen F-pattern rules (key message in first 2 lines, headings/list titles front-load first 2 informative words, primary left / secondary right, visual/heading break every 3–4 paragraphs).
