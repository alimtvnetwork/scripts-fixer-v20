# App UI — Compact Tokens, Motion Restraint & DRY Component Rules (AI Execution Prompt)

> **/goal** Enforce token-driven dark-glass contrast, uniform `0.3s` non-shifting CSS3 motion, strict glow/purple restraint, `2px`–`4px` compact capsule geometry, and DRY shared UI primitives across all application components.
> **/learn** Consume `--ds-*` / `--ui-*` CSS variables instead of hardcoded purple/pink literals or `!important` overrides, reuse `SegmentedCapsule` + `PathActionRow`, and verify compliance against `02-spec/07-design-system/46`–`50`.

## 🎯 Actionable CI/CD & Agent Checklist

- [ ] `/goal` Replace all hardcoded purple/pink chrome (`#40285e`, `#171025`, `#120a1f`, `bg-purple-*`, `border-purple-*`) on generic buttons, capsules, and rows with semantic `--ds-*` / `--ui-*` tokens.
- [ ] `/learn` Enforce `300ms cubic-bezier(0.4, 0, 0.2, 1)` transitions with ZERO hover icon position shift (`translate-x`, `hover:pl-*`, `hover:border-2`).
- [ ] `/goal` Restrict box-shadow hover glow solely to Tree View / Instance row hover items (`<= 8px`), and use `0 1px 1px rgba(0, 0, 0, 0.35)` pinch-of-salt `text-shadow` on dark badges.
- [ ] `/learn` Standardize compact rectangular toolbars on `h-6` / `h-7` / `h-8`, `rounded-[3px]` / `rounded-[4px]` outer wrappers (`rounded-none` interior segments, zero `p-0.5` gaps), borderless `CapsuleSelect`, and symmetric `PathActionRow` trailing icon slots.

. **CRITICAL AI INSTRUCTION:** This specification is an active AI execution directive. All UI code generated or refactored MUST comply strictly with the rules below and the canonical design-system specs in `02-spec/07-design-system/`.

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. Mandatory Compact Token & Contrast Rules

1. **Stepped Dark-Glass Surfaces & Hairlines:** Use `#0c0d12` (canvas), `#101218` (panels/rows), `#121214/[0.98]` (toast cards), `#0e1017` (cards), `#12151f` (path wells) paired with `1px` hairlines (`#1e2430`, `#1e2432`, `rgba(255, 255, 255, 0.09)`). See [46-contrast-play-notification-and-instance-bars.md](../../07-design-system/46-contrast-play-notification-and-instance-bars.md).
2. **`>= 4.5:1` Metadata Contrast:** Never use sub-`4.5:1` muted inks (such as `#71717a` `zinc-500` on `#101218`); elevate dark-mode secondary metadata to `zinc-400` (`#a1a1aa`, `7.1:1`) or `cyan-300` (`12.6:1`).
3. **Yellow/Amber Dark Foreground:** Any bright yellow/amber fill or hover (`#fde047`, `#facc15`) MUST enforce `#090611` dark foreground text.
4. **No Toast `richColors`:** Never set `richColors={true}` on notification toasts; keep dark-glass chrome with tinted icon wells across all 5 severities and 8 categories.

---

## 2. Motion, Glow, Purple & Compact Geometry Enforcement

| Rule Domain | Mandatory Implementation | Forbidden Anti-Pattern | Canonical Reference |
| :--- | :--- | :--- | :--- |
| **Transition Timing** | `300ms cubic-bezier(0.4, 0, 0.2, 1)` + `prefers-reduced-motion: reduce` | Ad-hoc `duration-100/150/200` mixing | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| **Hover Icon Stability** | Color, opacity, border-color, or `.ds-btn-waterdrop` (`overflow: hidden`) | `hover:translate-x-*`, `hover:pl-*`, `border hover:border-2`, `hover:scale-110` | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| **Glow & `text-shadow`** | Soft `<= 8px` rim ONLY on Tree View / Instance row hover + `0 1px 1px rgba(0, 0, 0, 0.35)` badge salt | Wide neon shadows (`blur > 12px`) or naked `.agm-hover-shade` purple wash | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| **Anti-Purple / Gradient** | Neutral dark-glass + semantic cyan/sky/emerald/amber/rose (purple only for `SubagentInstruction` or explicit `royal-violet` theme root) | `#40285e` / `#171025` / `bg-purple-*` / pink / rainbow gradients on `Send`, `List`, `Deploy All`, `Calendar`, `Navbar` | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| **Radii & Compact Scale** | `h-6` / `h-7` / `h-8`, `rounded-[3px]` / `rounded-[4px]`, `rounded-none` inside `overflow-hidden divide-x`, borderless `CapsuleSelect` | `rounded-full` rectangular toolbars, `p-0.5` pill gaps, white inner `<select>` borders | [48-compact-buttons-border-radius-and-icon-grouping.md](../../07-design-system/48-compact-buttons-border-radius-and-icon-grouping.md) |
| **DRY Components & CSS** | Single `SegmentedCapsule`, `CapsuleSelect`, `PathActionRow`, and CSS/LESS token mixins | 5 separate `SegmentedPill*` clones, asymmetric `DataDirRow`/`ExePathRow`, `!important` purple theme overrides | [49-design-system-dry-architecture-and-anti-patterns.md](../../07-design-system/49-design-system-dry-architecture-and-anti-patterns.md) |

---

## 3. DRY Enforcement Example (`SegmentedCapsule` vs Inline Duplication)

```tsx
// ❌ BAD: Inline rounded-full p-0.5 purple wrapper duplicated across multiple toolbars
<div className="h-8 inline-flex items-center rounded-full border dark:border-[#40285e] dark:bg-[#090611] p-0.5 divide-x dark:divide-[#40285e]">
  <button className="h-7 px-2.5 rounded-l-full dark:bg-[#1f1530]"><List /><span>List</span></button>
  <button className="h-7 px-2.5"><LayoutGrid /><span>Cards</span></button>
</div>

// ✅ GOOD: Single DRY SegmentedCapsule with 0.3s transitions, rounded-[4px], and icon-led tooltips
<SegmentedCapsule
  mode="radiogroup"
  size="compact"
  radius="4px"
  ariaLabel="View mode"
  value={viewMode}
  onChange={setViewMode}
  options={[
    { value: 'list', icon: <List className="w-3.5 h-3.5" />, ariaLabel: 'List View', tooltip: 'List View', tone: 'sky' },
    { value: 'grid', icon: <LayoutGrid className="w-3.5 h-3.5" />, ariaLabel: 'Cards View', tooltip: 'Cards View', tone: 'sky' },
  ]}
/>
```

---

## 4. Cross-References

| Reference | Location |
| :--- | :--- |
| Guideline Directory Index | [readme.md](./readme.md) |
| Contrast Play Spec | [../../07-design-system/46-contrast-play-notification-and-instance-bars.md](../../07-design-system/46-contrast-play-notification-and-instance-bars.md) |
| Motion, Water-Drop & Restraint Spec | [../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md](../../07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Compact Buttons & Radii Spec | [../../07-design-system/48-compact-buttons-border-radius-and-icon-grouping.md](../../07-design-system/48-compact-buttons-border-radius-and-icon-grouping.md) |
| DRY Architecture & Anti-Patterns Spec | [../../07-design-system/49-design-system-dry-architecture-and-anti-patterns.md](../../07-design-system/49-design-system-dry-architecture-and-anti-patterns.md) |
| Blind-AI & Reviewer Checklists | [../../07-design-system/50-ai-and-reviewer-design-checklist.md](../../07-design-system/50-ai-and-reviewer-design-checklist.md) |
| Highlight, mind map, approved yellow (additive) | [../../07-design-system/51-neuromarketing-highlight-and-mind-map.md](../../07-design-system/51-neuromarketing-highlight-and-mind-map.md) |

---

## 5. Verification & Acceptance Criteria

### `AC-CG-APP-005`: Compact Design System Token & DRY Component Compliance

**Given** Application UI stylesheets (`ui-tokens.css`, `App.css`) and React TSX components under `src/`.
**When** Audited against this guideline and `02-spec/07-design-system/50-ai-and-reviewer-design-checklist.md`.
**Then** Zero hardcoded purple/pink generic controls, zero hover icon coordinate shifts, uniform `300ms` transitions, symmetric path rows, `rounded-[3px]`/`rounded-[4px]` compact capsules, and zero `!important` purple theme overrides are detected.

**Verification command:**

```bash
python linter-scripts/check-markdown-headings.py --root 02-spec/02-coding-guidelines/24-app-ui-design-system
```

**Expected:** exit `0`. Zero violations.
