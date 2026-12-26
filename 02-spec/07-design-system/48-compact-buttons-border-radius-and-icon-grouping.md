# 48 — Compact Buttons, Reduced Border Radius (`2px`–`4px`) & Tight Icon Grouping

> **/goal** Standardize compact desktop/app button heights (`24px`–`32px`), promote icon-led horizontal compression with accessible tooltips, replace oversized `rounded-full` toolbars with crisp `2px`–`4px` corners, eliminate pill-in-pill nested `<select>` chrome, align sibling row icon edges, and honor tight `280px` sidebar budgets.
> **/learn** Keep compact interactive controls crisp, aligned, and readable without wasting horizontal pixels on bloated pills or redundant text labels.
>
> **Keep this file.** Also read [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md). The headline chip radius `0.15em` does not replace the `2px`–`4px` toolbar radius in this file.

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. Compact Button Density Scale (`24px` / `28px` / `32px`)

While marketing hero CTAs in [11-button-system.md](./11-button-system.md) use spacious `sm` (`36px`), `md` (`44px`), and `lg` (`52px`) heights, dense desktop workspaces, card headers, modal toolbars, and `280px` tree sidebars MUST use the **Compact Application Scale**:

| Scale ID | Height | Horizontal Padding | Icon Size | Label Typography | Typical Placement |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`xs` (Micro Row)** | `24px` (`h-6`) | `6px` (`px-1.5`) or `4px` icon-only | `12px` (`w-3 h-3`) | `10px`–`10.5px` (`font-semibold`) | `DataDirRow`, `ExePathRow`, `InstanceCardHeader`, `InstanceCardActions`, `TreePanel` rows, `FleetMachineRow` `Send` |
| **`compact` (Toolbar)** | `28px` (`h-7`) | `8px` (`px-2`) or `10px` (`px-2.5`) | `14px` (`w-3.5 h-3.5`) | `11px` (`font-semibold`) | `DetailHeader` action bar, `DetailHeaderTargetBar`, `Navbar` utility capsule, `ViewModeCapsule`, `NotificationsModalHeader` |
| **`toolbar` (Page Header)** | `32px` (`h-8`) | `10px` (`px-2.5`) | `14px` (`w-3.5 h-3.5`) | `12px` (`font-medium`) | `AccountsToolbar` controls, search inputs, top-level `<select>` filters |

---

## 2. Icon-Led Reduction & Accessible Tooltip Standard

Bloated pill+text segments (`[ List | Cards | Compact ]` in `AccountsToolbar` or verbose multi-word labels in `TreePanel`) push sibling controls off narrow viewports and introduce visual clutter. Compact toolbars MUST prefer **icon-led segments** where each icon button carries:
1. A mandatory `aria-label` describing the exact action for screen readers and automated E2E selectors.
2. A dark-glass / light-surface `<Tooltip>` (`delayMs = 150`, `rounded-[4px]`, `z-[90000]`) explaining state and keyboard shortcuts on hover or `:focus-visible`.
3. Optional ultra-short text (`All`, `User`, `Sub`, `Sys`, `N` badge, or `10px` count) ONLY where icon alone cannot disambiguate.

### BAD vs GOOD: Header View Switcher (`AccountsToolbar` & `ViewModeCapsule`)

**BAD — Bloated Text+Icon Pill Clashing With Neighboring Controls:**

```tsx
// ❌ BAD: Wide labels + rounded-full pill ends sitting beside rounded-lg All (57) select
<div className="h-8 inline-flex items-center rounded-full border border-[#40285e] bg-[#090611] p-0.5 divide-x divide-[#40285e]">
  <button className="h-7 px-2.5 rounded-l-full flex items-center gap-1.5">
    <List className="w-3.5 h-3.5" /><span>List</span>
  </button>
  <button className="h-7 px-2.5 flex items-center gap-1.5">
    <LayoutGrid className="w-3.5 h-3.5" /><span>Cards</span>
  </button>
  <button className="h-7 px-2.5 rounded-r-full flex items-center gap-1.5">
    <Rows3 className="w-3.5 h-3.5" /><span>Compact</span>
  </button>
</div>
```

**GOOD — Tight Icon-Led `28px`/`32px` Rectangular Capsule Matching Sibling `rounded-[4px]` Select:**

```tsx
// ✅ GOOD: Compact icon-only segments, rounded-[4px] outer wrapper, rounded-none interior buttons, Tooltip + aria-label
<div
  role="group"
  aria-label="View mode and density"
  className="h-7 inline-flex items-center overflow-hidden rounded-[4px] border border-slate-200/80 dark:border-[#1e2430] bg-slate-100/90 dark:bg-[#101218] divide-x divide-slate-200/70 dark:divide-[#1e2430] shadow-2xs shrink-0"
>
  <Tooltip content="List View" position="bottom">
    <button
      type="button"
      aria-label="List View"
      aria-pressed={viewMode === 'list'}
      onClick={() => setViewMode('list')}
      className={cn(
        'h-full w-7 inline-flex items-center justify-center rounded-none border-0 transition-colors duration-300 cursor-pointer',
        viewMode === 'list'
          ? 'bg-white dark:bg-zinc-800 text-sky-600 dark:text-cyan-300 font-semibold'
          : 'text-slate-600 dark:text-zinc-400 hover:text-slate-900 dark:hover:text-zinc-100 hover:bg-slate-200/60 dark:hover:bg-white/[0.06]',
      )}
    >
      <List className="w-3.5 h-3.5" aria-hidden="true" />
    </button>
  </Tooltip>
  <Tooltip content="Cards View" position="bottom">
    <button
      type="button"
      aria-label="Cards View"
      aria-pressed={viewMode === 'grid'}
      onClick={() => setViewMode('grid')}
      className={cn(
        'h-full w-7 inline-flex items-center justify-center rounded-none border-0 transition-colors duration-300 cursor-pointer',
        viewMode === 'grid'
          ? 'bg-white dark:bg-zinc-800 text-sky-600 dark:text-cyan-300 font-semibold'
          : 'text-slate-600 dark:text-zinc-400 hover:text-slate-900 dark:hover:text-zinc-100 hover:bg-slate-200/60 dark:hover:bg-white/[0.06]',
      )}
    >
      <LayoutGrid className="w-3.5 h-3.5" aria-hidden="true" />
    </button>
  </Tooltip>
  <Tooltip content={isCompactView ? 'Compact View (Enabled)' : 'Enable Compact View'} position="bottom">
    <button
      type="button"
      aria-label="Compact View"
      aria-pressed={isCompactView}
      onClick={toggleCompactView}
      className={cn(
        'h-full w-7 inline-flex items-center justify-center rounded-none border-0 transition-colors duration-300 cursor-pointer',
        isCompactView
          ? 'bg-amber-500/20 text-amber-700 dark:text-amber-300 font-semibold'
          : 'text-slate-600 dark:text-zinc-400 hover:text-slate-900 dark:hover:text-zinc-100 hover:bg-slate-200/60 dark:hover:bg-white/[0.06]',
      )}
    >
      <Rows3 className="w-3.5 h-3.5" aria-hidden="true" />
    </button>
  </Tooltip>
</div>
```

---

## 3. Reduced Corner Radius Discipline (`2px`–`4px`)

Using `rounded-full` (`9999px`) on compact rectangular toolbars (`List | Cards | Compact`, `DetailHeader` action capsules, `InstanceCardActions`, `TreePanel` filters, `FleetMachinesTable` toolbar) causes three concrete UI defects:
1. **Wasted Horizontal End-Caps:** A `14px` pill arc eats `6px`–`10px` of extra horizontal padding on each end so icon buttons look pinched.
2. **Mismatched Neighbor Radii:** Placing a `rounded-full` capsule next to a `rounded-lg` (`8px`) or `rounded-[4px]` `<select>` dropdown (`All (57)`) creates ragged visual stepping.
3. **Inner Hover Clipping & Corner Leakage:** Wrapping children in `p-0.5` with `rounded-l-full` / `rounded-r-full` leaves curved dark gaps inside the outer ring.

### Canonical Compact Radius Scale

| Radius Token / Class | Pixel Value | Mandatory Usage | Strictly Forbidden Usage |
| :--- | :--- | :--- | :--- |
| **`rounded-[2px]`** | `2px` | Inline `<kbd>` shortcuts, tiny count/status tags (`T3`, `R`, `Q`), square stop indicator | Outer modals or multi-button toolbars |
| **`rounded-[3px]`** | `3px` | Micro row action bars (`NotificationFeedRow`), category chips, `NotificationsToolbar`, inline `TreePanel` conversation rows, `DetailHeaderTargetBar` sub-toggles | Mixing `rounded-full` beside `rounded-[3px]` |
| **`rounded-[4px]`** | `4px` | Standard compact toolbar capsules (`DetailHeader`, `AccountsToolbar`, `ViewModeCapsule`, `Navbar` capsule, `FleetMachinesTable` toolbar), `DataDirRow` / `ExePathRow`, `InstanceCard`, `Tooltip`, modal shells (`NotificationsModal`) | Oversized `rounded-xl` (`12px`) / `rounded-full` (`9999px`) on compact toolbars |
| **`rounded-none`** | `0px` | **ALL interior segments** inside an `overflow-hidden` `divide-x` capsule (`h-full border-0 rounded-none`) | Applying `rounded-l-full` / `rounded-r-full` or `rounded-md` inside a segmented group |
| **`rounded-full`** | `9999px` | **ONLY** true `1:1` status dots (`w-2 h-2`), avatar circles, or large standalone floating pills (`ToastContainer` floating deck shell / `Toast` `rounded-2xl`) | Rectangular action bars, path rows, multi-button capsules, `<select>` boxes |

---

## 4. Tight Button Grouping, Borderless `<select>` & Alignment Invariants

### 4.1 Zero `p-0.5` Gap Inside `overflow-hidden` Capsules

Every contiguous segmented toolbar MUST follow the pattern verified in `detailHeaderCapsuleContrast.test.ts`:
- **Outer wrapper:** `inline-flex items-center overflow-hidden rounded-[4px] border divide-x` (NO `p-0.5`, NO `gap-*`, NO `backdrop-blur-md`).
- **Child buttons / segments:** `h-full rounded-none border-0` so hover tint fills edge-to-edge against the `1px` divider hairline cleanly without pill-in-pill gaps.

### 4.2 Borderless Inner `<select>` (Zero Pill-in-Pill Defect)

When a `<select>` sits inside a segmented capsule (`DetailHeaderTargetBar`, `NotificationsToolbar`, `NotificationDetailModal`, `TreePanel`), it MUST NOT render its own border, radius, or white focus halo:

```tsx
// ✅ GOOD: Borderless <select> inside a rounded-[4px] segmented capsule
<div className="h-7 inline-flex items-center overflow-hidden rounded-[4px] border border-slate-200/80 dark:border-[#1e2430] bg-slate-100/90 dark:bg-[#101218] divide-x divide-slate-200/70 dark:divide-[#1e2430]">
  <div className="relative inline-flex items-center h-full">
    <select
      aria-label="Filter account tier"
      value={filter}
      onChange={(e) => setFilter(e.target.value)}
      className="h-full pl-2 pr-6 bg-transparent border-0 rounded-none text-[11px] font-semibold text-slate-900 dark:text-zinc-100 focus:ring-0 focus:outline-none appearance-none cursor-pointer"
    >
      <option value="all" className="bg-white dark:bg-[#101218]">All ({total})</option>
      <option value="pro" className="bg-white dark:bg-[#101218]">Pro ({proCount})</option>
    </select>
    <ChevronDown className="w-3 h-3 text-slate-400 absolute right-1.5 pointer-events-none" aria-hidden="true" />
  </div>
  <button
    type="button"
    onClick={onReset}
    aria-label="Reset filter"
    className="h-full px-2 rounded-none border-0 text-[11px] font-medium text-slate-600 dark:text-zinc-300 hover:bg-slate-200/60 dark:hover:bg-white/[0.06] transition-colors duration-300 cursor-pointer"
  >
    Reset
  </button>
</div>
```

### 4.3 `PromptTreeView` `280px` Sidebar Width Budget

Inside `TreePanel` (`280px` split pane width with `px-1.5` = `12px` total horizontal padding -> **`268px` usable row width**), controls MUST fit cleanly on single horizontal rows without wrapping or clipping text:

| TreePanel Row | Budget (`268px`) | Slot Breakdown | Radius & Height |
| :--- | :--- | :--- | :--- |
| **Header Scope Bar** | `268px` | `[Folder 14px] + [Project Select flex-1 min-w-0] + [Pin? 22px] + [Expand 22px] + [Date 22px] + [Collapse 22px]` | `h-7` (`28px`), `rounded-[4px]` |
| **Search Input** | `268px` | `[Search 14px left] + [Input 100% pl-7 pr-2]` | `h-7` (`28px`), `rounded-[4px]` |
| **Row 1: 4-Tier Origin Bar** | `268px` | 4 equal `flex-1` segments (`~66px` each): `[All] \| [User] \| [Sub] \| [Sys]` | `h-6` (`24px`), `rounded-[3px]` outer, `rounded-none` inner |
| **Row 2: Status & Scope Row** | `268px` | Left `~164px` (`[All] \| [Status ▾]`) + Right `~98px` (`[Pin] \| [Img] \| [Arch]`) using icon-led compact slots | `h-6` (`24px`), `rounded-[3px]` outer, `rounded-none` inner |

### 4.4 `DataDirRow` + `ExePathRow` Vertical Edge Alignment

Both path rows inside `InstanceCardStatusSection` MUST reserve an identical right-hand action slot (`w-[44px] inline-flex items-center justify-end gap-1`) so the right-most `Copy` icon and left-side path truncation boundary match pixel-for-pixel across stacked rows (see [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md)).

---

## 5. Cross-References

| Reference | Location |
| :--- | :--- |
| Contrast Play & Path Row Symmetry | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) |
| CSS3 `0.3s` Motion & Glow Restraint | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| DRY UI Architecture (`SegmentedCapsule`) | [49-design-system-dry-architecture-and-anti-patterns.md](./49-design-system-dry-architecture-and-anti-patterns.md) |
| Marketing Button Scale (`36px`–`52px`) | [11-button-system.md](./11-button-system.md) |
| Core Border Radius Reference | [06-borders-shapes.md](./06-borders-shapes.md) |
