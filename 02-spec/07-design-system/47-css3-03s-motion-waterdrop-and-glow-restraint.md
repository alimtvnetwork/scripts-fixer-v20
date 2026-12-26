# 47 — CSS3 `0.3s` Motion, Water-Drop Feedback, Glow Restraint & Anti-Purple Discipline

> **/goal** Standardize interactive CSS3 `0.3s` (`300ms cubic-bezier(0.4, 0, 0.2, 1)`) transitions, enforce a strict ban on hover icon coordinate shifts, provide copyable button feedback primitives (fade-in, surface/border shift, contained water-drop ripple), cap box-shadow glow to subtle Tree View / Instance row hovers, apply "pinch-of-salt" `text-shadow`, and ban purple/pink/gradient overuse on generic UI controls.
> **/learn** Animate color, opacity, border-color, and contained internal radial tints smoothly over `300ms` without moving icons; keep slide quiz shadow tokens isolated in `42-slide-quiz-preview-chrome-and-default-shadows.md`.
>
> **Keep this file.** Also read [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md). Do not delete a glow, motion, or purple ban because file 51 exists. The headline shadow in file 51 is only for that headline.

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. Mandatory `0.3s` (`300ms`) CSS3 Transition Contract Across All Sections

Every interactive component in desktop/web application surfaces MUST use a unified **`300ms cubic-bezier(0.4, 0, 0.2, 1)`** transition curve on `color`, `background-color`, `border-color`, `opacity`, and restrained `box-shadow`. Mixed `100ms` / `150ms` / `200ms` ad-hoc durations (`duration-100`, `duration-150`, `duration-200`) produce discordant visual snapping across adjacent panels.

| Interactive Surface | Required CSS Properties | Timing Function | Reduced-Motion Rule |
| :--- | :--- | :--- | :--- |
| **Cards (`InstanceCard`, `ErrorHistoryCard`)** | `background-color, border-color, box-shadow, color` | `300ms cubic-bezier(0.4, 0, 0.2, 1)` | Instant swap (`transition-duration: 0.01ms`) |
| **List Rows (`NotificationFeedRow`, `PathActionRow`, `FleetMachineRow`)** | `background-color, border-color, color` | `300ms cubic-bezier(0.4, 0, 0.2, 1)` | Instant swap |
| **Icon & Action Buttons (`.btn-tactile`, `.btn-waterdrop`)** | `background-color, border-color, color, opacity, box-shadow` | `300ms cubic-bezier(0.4, 0, 0.2, 1)` | No ripple/scale animation |
| **Dropdowns, Popovers & Tooltips** | `opacity, background-color, border-color` | `300ms cubic-bezier(0.4, 0, 0.2, 1)` | Instant opacity toggle |
| **Tree Nodes (`ProjectNode`, `ConversationNode`, `ConversationTurnRow`)** | `background-color, border-color, color, box-shadow` | `300ms cubic-bezier(0.4, 0, 0.2, 1)` | Static border/tint focus |
| **Tabs & Segmented Switchers** | `background-color, border-color, color` | `300ms cubic-bezier(0.4, 0, 0.2, 1)` | Instant active swap |

```css
/* Shared CSS3 0.3s transition utility + mandatory reduced-motion guard */
:root {
  --ds-dur-ui: 300ms;
  --ds-ease-ui: cubic-bezier(0.4, 0, 0.2, 1);
}

.ds-ui-transition {
  transition-property: color, background-color, border-color, opacity, box-shadow;
  transition-duration: var(--ds-dur-ui);
  transition-timing-function: var(--ds-ease-ui);
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

> **Note on Slide Deck Specs:** Presentation slide decks in [08-motion-transitions.md](./08-motion-transitions.md) and [42-slide-quiz-preview-chrome-and-default-shadows.md](./42-slide-quiz-preview-chrome-and-default-shadows.md) keep their closed-scope deck tokens (`--text-shadow-rest`, `--elevation-rest`) unchanged; this file governs interactive application UI chrome, toolbars, cards, notifications, and tree views.

---

## 2. Strict Ban on Hover Icon Position Shift

Icons inside buttons, segmented bars, list rows, and tree nodes **MUST NEVER move, slide, bounce, or change layout box geometry on hover**. Shifting an icon horizontally or vertically (`translate-x`, `translate-y`, `padding-left`, `border-2` replacing `border`) degrades pointer target precision and creates jitter across dense horizontal toolbars.

### Forbidden vs Allowed Hover Mechanics

| Pattern | Status | Reason |
| :--- | :--- | :--- |
| `hover:translate-x-1`, `group-hover:translate-x-0.5`, `hover:-translate-y-0.5` on icons | ❌ **FORBIDDEN** | Moves pointer glyph horizontally/vertically under cursor |
| `hover:pl-3` or `padding-left` change on list/tree row hover | ❌ **FORBIDDEN** | Shifts icon & text column raggedly across sibling rows |
| `border hover:border-2` or `hover:px-3` over `px-2` | ❌ **FORBIDDEN** | Mutates box model dimensions and reflows adjacent items |
| `hover:scale-110` on inline toolbar/path icons | ❌ **FORBIDDEN** | Causes visual crowding inside `24px`–`28px` capsules |
| `opacity`, `background-color`, `border-color`, `color`, contained `::before` tint | ✅ **ALLOWED** | Zero coordinate displacement; smooth `300ms` feedback |

### BAD vs GOOD Icon Stability Diff

```tsx
// ❌ BAD: Icon shifts horizontally, border thickness jumps 1px -> 2px, row indents on hover
<button className="group flex items-center gap-1.5 px-2 border hover:border-2 hover:pl-3 transition-all">
  <FolderOpen className="w-3.5 h-3.5 transition-transform group-hover:translate-x-1 group-hover:scale-110" />
  <span>Open</span>
</button>

// ✅ GOOD: Icon stays pixel-locked; only opacity, tint, border-color, and color shift over 0.3s
<button className="ds-ui-transition inline-flex items-center gap-1.5 px-2 h-7 border border-slate-200 dark:border-[#1e2432] text-slate-600 dark:text-slate-300 hover:text-sky-600 dark:hover:text-cyan-300 hover:bg-slate-200/70 dark:hover:bg-[#1e2432] hover:border-slate-300 dark:hover:border-[#2e374d] rounded-[4px] cursor-pointer">
  <FolderOpen className="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
  <span>Open</span>
</button>
```

---

## 3. Copyable Button Feedback Gallery (Pure CSS3, Zero Layout Shift)

Choose from these three copyable CSS3 micro-interaction patterns (all `300ms cubic-bezier(0.4, 0, 0.2, 1)`, zero icon translation):

### 3.1 Pattern A — Fade-In Secondary Action Reveal (`.ds-reveal-actions`)

Use for secondary icon clusters inside path rows (`DataDirRow`, `ExePathRow`) and tree rows (`ProjectNode`), keeping resting density calm while becoming 100% crisp on row hover or keyboard `:focus-within`:

```css
.ds-reveal-actions {
  opacity: 0.65;
  transition: opacity 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.group:hover .ds-reveal-actions,
.group:focus-within .ds-reveal-actions {
  opacity: 1;
}
```

### 3.2 Pattern B — Subtle Surface & Border Color Shift (`.ds-btn-surface-shift`)

Default pattern for compact segmented toolbar actions, copy buttons, and view switchers:

```css
.ds-btn-surface-shift {
  background-color: transparent;
  border: 1px solid var(--ds-border-hairline, #1e2430);
  color: var(--ds-ink-secondary, #d4d4d8);
  transition:
    background-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    border-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    color 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.ds-btn-surface-shift:hover:not(:disabled),
.ds-btn-surface-shift:focus-visible:not(:disabled) {
  background-color: rgba(255, 255, 255, 0.06);
  border-color: var(--ds-border-hover, #2e374d);
  color: var(--ds-ink-primary, #f4f4f5);
}
```

### 3.3 Pattern C — Contained Internal "Water-Drop" Light Ripple (`.ds-btn-waterdrop`)

For primary compact action buttons (`Send`, `Rerun`, `Deploy`, `Refresh`, `Focus IDE`), emit a subtle radial light bloom strictly **contained inside the button's `overflow: hidden` border** via `::before` — never overflowing outside the button frame:

```css
.ds-btn-waterdrop {
  position: relative;
  overflow: hidden;
  isolation: isolate;
  transition:
    background-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    border-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    color 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.ds-btn-waterdrop::before {
  content: "";
  position: absolute;
  inset: -25%;
  z-index: -1;
  border-radius: 9999px;
  pointer-events: none;
  background: radial-gradient(
    circle at center,
    var(--ds-waterdrop-core, rgba(56, 189, 248, 0.22)) 0%,
    var(--ds-waterdrop-mid, rgba(56, 189, 248, 0.08)) 48%,
    transparent 74%
  );
  transform: scale(0.25);
  opacity: 0;
  transition:
    transform 300ms cubic-bezier(0.4, 0, 0.2, 1),
    opacity 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.ds-btn-waterdrop:hover:not(:disabled)::before,
.ds-btn-waterdrop:focus-visible:not(:disabled)::before {
  transform: scale(1);
  opacity: 1;
}

.ds-btn-waterdrop:active:not(:disabled)::before {
  transform: scale(0.92);
  opacity: 0.85;
}
```

> **Pipeline / Transfer Progress Note:** Continuous directional flow animations (such as `.deploy-water-flow-track-active::after` using `@keyframes deployWaterFlow` over `1.05s linear`) are reserved solely for active data transfer / fleet deployment progress bars, never idle hover buttons.

---

## 4. Strict Glow Restraint & "Pinch-of-Salt" `text-shadow`

### 4.1 Glow Budget: Where Glow Is Banned vs Permitted

Heavy outer neon glows (`box-shadow` with blur `> 12px`, non-zero spread, or purple washes like `.agm-hover-shade`) create visual haze and reduce border legibility.

| UI Surface | Maximum Permitted `box-shadow` | Status |
| :--- | :--- | :--- |
| **Generic Buttons (`Send`, `Copy`, `List`, `Compact`, `Refresh`)** | `none` or `0 1px 2px rgba(0, 0, 0, 0.16)` subtle depth | ❌ **NO outer colored glow** |
| **Tree View & Instance Row Hover Items** | `inset 0 0 0 1px rgba(255, 255, 255, 0.04), 0 0 8px rgba(56, 189, 248, 0.12)` or `.dark .agm-card-left-stripe.agm-hover-shade` (`rgba(148, 163, 184, 0.16)`) | ✅ **ONLY allowed subtle hover glow zone** |
| **Liveness Indicator Dot (`6px`–`8px` status dot)** | `0 0 5px rgba(16, 185, 129, 0.50)` | ✅ **Restrained dot halo only** |
| **Floating Modals / Expanded Toast Pick** | `0 20px 48px -12px rgba(0, 0, 0, 0.65)` neutral dark occlusion + `1px` hairline | ✅ **Neutral shadow only (no purple aura)** |
| **`.agm-hover-shade` Standalone Purple Wash** | `--agm-wash-ring: rgb(124 58 237 / 0.22)` / `--agm-wash-bloom: rgb(168 85 247 / 0.12)` | ❌ **BANNED on project cards & list rows** |

```css
/* ✅ GOOD: Restrained subtle hover glow ONLY for Tree View / Instance row items */
.ds-tree-row-hover {
  border: 1px solid transparent;
  transition:
    background-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    border-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    box-shadow 300ms cubic-bezier(0.4, 0, 0.2, 1),
    color 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.dark .ds-tree-row-hover:hover {
  background-color: rgba(255, 255, 255, 0.04);
  border-color: rgba(148, 163, 184, 0.22);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.04),
    0 0 8px rgba(56, 189, 248, 0.12);
}
```

### 4.2 "Pinch-of-Salt" `text-shadow` for Micro-Labels & Badges

Apply a microscopic, razor-sharp `1px` text shadow ("pinch of salt") solely to give status badges, compact pills, and dark-glass labels optical edge crispness — **never** wide fuzzy text glow:

```css
/* Copyable "pinch of salt" text-shadow tokens for compact app labels & badges */
:root {
  --ds-text-shadow-salt: 0 1px 0 rgba(255, 255, 255, 0.45);
}

.dark {
  --ds-text-shadow-salt: 0 1px 1px rgba(0, 0, 0, 0.35);
}

.ds-badge-crisp {
  text-shadow: var(--ds-text-shadow-salt);
}
```

| Token Rule | Value | Rationale |
| :--- | :--- | :--- |
| **Dark Pinch-of-Salt** | `0 1px 1px rgba(0, 0, 0, 0.35)` | Tight `1px` drop sharpens `9px`–`11px` glyph edges on dark-glass chips without halo blur |
| **Light Pinch-of-Salt** | `0 1px 0 rgba(255, 255, 255, 0.45)` | Crisp letterpress separation on `slate-100` pills (`none` on plain body prose) |
| **Banned Text Glow** | `0 0 8px rgba(168, 85, 247, 0.7)` | Smears small `10px` font strokes and lowers contrast below `4.5:1` |
| **Slide Deck Compatibility** | See `42-slide-quiz-preview-chrome-and-default-shadows.md` §1 | Keep `--text-shadow-rest` / `--text-shadow-hover` intact inside quiz/slide decks |

---

## 5. Explicit Anti-Purple, Anti-Pink & Anti-Gradient Rule

### 5.1 Why Dumping Purple / Pink / Rainbow Gradients Looks Cheap

1. **Destroys Von Restorff Hierarchy:** Painting `Send`, `List | Cards | Compact`, `Calendar`, `Rerun`, `Deploy All`, `Navbar` borders, and project row hovers in `#40285e` / `#171025` / `#1f1530` / `bg-purple-500` / `#ec4899` forces unrelated controls to compete visually and signals generic "AI template slop".
2. **Breaks Multi-Theme Integrity:** Hardcoded Royal Violet classes (`#40285e`, `#171025`, `#120a1f`, `border-purple-900/30`) leak purple edges into Obsidian, VS Code Dark, One Dark Pro, and light modes, forcing brittle `!important` stylesheet overrides (`App.css:649-774`).
3. **Permitted Narrow Exceptions Only:** Purple/violet tokens are allowed ONLY for:
   - Semantic `PromptOriginTier.SubagentInstruction` (`Bot` icon, badge, and subagent connector glyph)
   - Explicit user-selected Royal Violet palette scope (`data-theme="royal-violet"` consuming `--ui-*` tokens).

### 5.2 Concrete BAD vs GOOD Replacements (Grounded in AGM Components)

| Component / Area | ❌ BAD (Hardcoded Purple / Pink / Rainbow Gradient) | ✅ GOOD (Neutral Dark-Glass + Semantic Accent) |
| :--- | :--- | :--- |
| **Fleet `Send` Button (`FleetMachineRow`)** | `bg-purple-500/15 hover:bg-purple-500/25 text-purple-300 border border-purple-500/30` | `bg-sky-500/15 hover:bg-sky-500/25 text-sky-700 dark:text-sky-300 border border-sky-500/30` (with `.ds-btn-waterdrop`) |
| **Fleet `Deploy All` Button (`FleetMachinesTable`)** | `text-purple-400 hover:bg-purple-600/30` | `text-cyan-700 dark:text-cyan-300 hover:bg-cyan-500/15` |
| **Navbar Utility Capsule (`Navbar` & `NotificationCenterBadge`)** | `bg-[#171025]/90 border-[#40285e] divide-[#40285e]/80` | `bg-slate-100/90 dark:bg-[#101218] border-slate-200 dark:border-[#1e2430] divide-slate-200 dark:divide-[#1e2430]` |
| **Accounts View Switcher (`AccountsToolbar`)** | `dark:border-[#40285e] dark:bg-[#090611]` + `dark:bg-[#1f1530]` active tab | `dark:border-[#1e2430] dark:bg-[#0c0d12]` + `bg-white dark:bg-zinc-800 text-sky-600 dark:text-cyan-300` |
| **Instance Projects Header (`InstanceCardProjects`)** | `Calendar` button in `text-purple-500 hover:bg-purple-500/15` + naked `.agm-hover-shade` purple wash on rows | `Calendar` in `text-slate-600 dark:text-slate-300 hover:bg-slate-500/10` + `.agm-card-left-stripe.agm-hover-shade` neutral tint |
| **Notification Rerun Action (`NotificationFeedRow`, `NotificationDetailModal`)** | `text-purple-300 hover:bg-purple-500/15` | `text-sky-300 hover:bg-sky-500/15` |
| **Prompt Tree Header & `ProjectNode`** | `dark:bg-[#0c0817] dark:border-[#40285e] dark:bg-[#120a1f]/30 dark:hover:bg-purple-950/40` | `dark:bg-[#0c0d12] dark:border-[#1e2430] dark:bg-[#101218]/70 dark:hover:bg-zinc-800/70 dark:hover:border-slate-600/50` |
| **Generic Buttons & Cards** | `bg-gradient-to-r from-purple-600 via-pink-500 to-cyan-500` | Flat neutral surface (`#ffffff` / `#101218`) + `1px` hairline + single semantic accent |

```tsx
// ❌ BAD: Fleet Send button + Accounts active tab + Project row drowning in purple
<button className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-purple-500/15 hover:bg-purple-500/25 text-purple-300 border border-purple-500/30">
  <Send className="w-3 h-3 text-purple-400" />
  <span>Send</span>
</button>

// ✅ GOOD: Neutral-dark + crisp semantic cyan/sky with 0.3s water-drop feedback
<button className="ds-btn-waterdrop inline-flex items-center gap-1 px-2 h-6 rounded-[4px] bg-sky-500/15 hover:bg-sky-500/25 text-sky-700 dark:text-sky-300 border border-sky-500/35 text-[11px] font-semibold cursor-pointer">
  <Send className="w-3 h-3 shrink-0" aria-hidden="true" />
  <span>Send</span>
</button>
```

---

## 6. Cross-References

| Reference | Location |
| :--- | :--- |
| Contrast Play & Palette Tokens | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) |
| Compact Buttons, Radii & Grouping | [48-compact-buttons-border-radius-and-icon-grouping.md](./48-compact-buttons-border-radius-and-icon-grouping.md) |
| Slide Quiz Shadow Tokens (Closed Scope) | [42-slide-quiz-preview-chrome-and-default-shadows.md](./42-slide-quiz-preview-chrome-and-default-shadows.md) |
| Legacy CSS3 Transitions Foundation | [08-motion-transitions.md](./08-motion-transitions.md) |
| DRY UI Architecture & Anti-Patterns | [49-design-system-dry-architecture-and-anti-patterns.md](./49-design-system-dry-architecture-and-anti-patterns.md) |
