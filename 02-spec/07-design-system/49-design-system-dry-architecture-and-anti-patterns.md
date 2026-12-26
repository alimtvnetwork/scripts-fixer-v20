# 49 — Design System DRY Architecture & Component Anti-Patterns

> **/goal** Eliminate duplicated segmented-capsule primitives, fragmented inline Tailwind color strings, asymmetric path rows, and brittle CSS `!important` theme override blocks by unifying on parameterized primitives and semantic `--ui-*` / `--ds-*` tokens.
> **/learn** Consolidate 5 redundant `SegmentedPill*` implementations into one `SegmentedCapsule` + `CapsuleSelect`, enforce symmetric `PathActionRow` composition, and replace hardcoded purple overrides with token-driven CSS / LESS mixins.
>
> **Keep this file.** Also read [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md). Do not delete these primitives because a highlight headline was added.

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. The DRY Problem Found Across Application UI

Audit of `src/components/common/` and `src/pages/` exposed five recurring duplication defects:

1. **Five Competing Segmented Primitives:** `SegmentedCapsuleRadio.tsx`, `SegmentedTabGroup.tsx`, `SegmentedPillGroup.tsx`, `SegmentedPillSwitch.tsx`, and `src/utils/capsuleStyles.ts` all reimplement the same container, active tab styling, and `ArrowLeft`/`ArrowRight` keyboard loop — each with diverging radii (`rounded-full`), inconsistent durations (`100ms`, `150ms`, `200ms`), and conflicting hardcoded colors (`bg-purple-600` vs `bg-sky-600` vs `bg-slate-700`).
2. **Inline Duplicated Capsules:** `AccountsToolbar`, `ViewModeCapsule`, `InstanceCardHeader`, `InstanceCardActions`, `TreePanel`, `ProjectNode`, `FleetMachinesTable`, and `Navbar` hand-roll long `rounded-full` + `p-0.5` + `divide-[#40285e]` class lists instead of importing one shared primitive.
3. **Asymmetric Sibling Rows (`InstancePathRows`):** `DataDirRow` and `ExePathRow` duplicate the container surface, tooltip, path truncation, and clipboard handler independently, drifting into 1 vs 2 right-edge action icons.
4. **Naked `.agm-hover-shade` Overuse:** `InstanceCardProjects` uses `.agm-hover-shade` without `.agm-card-left-stripe`, inheriting legacy purple glow washes (`#7c3aed` / `#a855f7`) that `InstanceCard` had to neutralize separately.
5. **100+ Lines of `!important` Theme Hacks (`App.css`):** Because components hardcoded `.dark:bg-[#171025]`, `.dark:border-[#40285e]`, and `.dark:hover:bg-purple-950/40`, every additional theme (`One Dark Pro`, `VS Code Dark`, `palette-*`) had to write mass `!important` overrides in `App.css` to undo purple classes.

---

## 2. Canonical DRY Component & CSS Architecture

### 2.1 One Parameterized `SegmentedCapsule` + `CapsuleSelect`

Replace all 5 legacy segmented wrappers with one parameterized component supporting `role="tablist" | "radiogroup" | "group"`, `size="xs" | "compact" | "toolbar"`, `radius="3px" | "4px"`, `300ms` transitions, zero `p-0.5`, and `rounded-none` inner items:

```tsx
import type { ReactNode } from 'react';
import { ChevronDown } from 'lucide-react';
import { cn } from '../../utils/cn';
import { Tooltip } from './Tooltip';

export type CapsuleSize = 'xs' | 'compact' | 'toolbar';
export type CapsuleRadius = '3px' | '4px';

export interface CapsuleOption<T extends string | number> {
  value: T;
  label?: ReactNode;
  icon?: ReactNode;
  tooltip: string;
  ariaLabel: string;
  badge?: string | number;
  disabled?: boolean;
  tone?: 'neutral' | 'sky' | 'amber' | 'emerald' | 'rose';
}

const CAPSULE_WRAPPER_RADIUS: Record<CapsuleRadius, string> = {
  '3px': 'rounded-[3px]',
  '4px': 'rounded-[4px]',
};

const CAPSULE_ITEM_SIZE: Record<CapsuleSize, string> = {
  xs: 'h-6 px-1.5 text-[10px] gap-1',
  compact: 'h-7 px-2 text-[11px] gap-1.5',
  toolbar: 'h-8 px-2.5 text-xs gap-1.5',
};

const ACTIVE_TONE_CLASS: Record<NonNullable<CapsuleOption<string>['tone']>, string> = {
  neutral: 'bg-white dark:bg-zinc-800 text-slate-900 dark:text-zinc-100 font-semibold',
  sky: 'bg-sky-600 dark:bg-sky-500/25 text-white dark:text-sky-200 font-semibold',
  amber: 'bg-amber-500/20 text-amber-800 dark:text-amber-200 font-semibold',
  emerald: 'bg-emerald-500/20 text-emerald-800 dark:text-emerald-200 font-semibold',
  rose: 'bg-rose-500/20 text-rose-800 dark:text-rose-200 font-semibold',
};

export interface SegmentedCapsuleProps<T extends string | number> {
  options: CapsuleOption<T>[];
  value: T;
  onChange: (value: T) => void;
  mode?: 'tablist' | 'radiogroup' | 'group';
  size?: CapsuleSize;
  radius?: CapsuleRadius;
  ariaLabel: string;
  className?: string;
}

export function SegmentedCapsule<T extends string | number>({
  options,
  value,
  onChange,
  mode = 'radiogroup',
  size = 'compact',
  radius = '4px',
  ariaLabel,
  className,
}: SegmentedCapsuleProps<T>) {
  const itemRole = mode === 'tablist' ? 'tab' : mode === 'radiogroup' ? 'radio' : undefined;

  const handleKeyDown = (e: React.KeyboardEvent, idx: number) => {
    const enabled = options.filter((o) => !o.disabled);
    if (enabled.length === 0) return;
    const current = options[idx];
    const pos = enabled.findIndex((o) => o.value === current?.value);
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown') {
      e.preventDefault();
      onChange(enabled[(pos + 1) % enabled.length].value);
    } else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {
      e.preventDefault();
      onChange(enabled[(pos - 1 + enabled.length) % enabled.length].value);
    } else if (e.key === 'Home') {
      e.preventDefault();
      onChange(enabled[0].value);
    } else if (e.key === 'End') {
      e.preventDefault();
      onChange(enabled[enabled.length - 1].value);
    }
  };

  return (
    <div
      role={mode}
      aria-label={ariaLabel}
      className={cn(
        'inline-flex items-center overflow-hidden border divide-x shrink-0 shadow-2xs',
        'bg-slate-100/90 dark:bg-[#101218] border-slate-200/80 dark:border-[#1e2430] divide-slate-200/70 dark:divide-[#1e2430]',
        CAPSULE_WRAPPER_RADIUS[radius],
        className,
      )}
    >
      {options.map((opt, idx) => {
        const isSelected = opt.value === value;
        const tone = opt.tone ?? 'neutral';
        return (
          <Tooltip key={String(opt.value)} content={opt.tooltip} position="bottom">
            <button
              type="button"
              role={itemRole}
              aria-label={opt.ariaLabel}
              aria-selected={mode === 'tablist' ? isSelected : undefined}
              aria-checked={mode === 'radiogroup' ? isSelected : undefined}
              aria-pressed={mode === 'group' ? isSelected : undefined}
              disabled={opt.disabled}
              tabIndex={isSelected || mode === 'group' ? 0 : -1}
              onClick={() => !opt.disabled && onChange(opt.value)}
              onKeyDown={(e) => handleKeyDown(e, idx)}
              className={cn(
                'inline-flex items-center justify-center rounded-none border-0 select-none cursor-pointer',
                'transition-[background-color,color,border-color,opacity] duration-300 ease-[cubic-bezier(0.4,0,0.2,1)]',
                'focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-sky-400',
                'disabled:opacity-45 disabled:cursor-not-allowed',
                CAPSULE_ITEM_SIZE[size],
                isSelected
                  ? ACTIVE_TONE_CLASS[tone]
                  : 'text-slate-600 dark:text-zinc-400 hover:text-slate-900 dark:hover:text-zinc-100 hover:bg-slate-200/60 dark:hover:bg-white/[0.06]',
              )}
            >
              {opt.icon && <span className="shrink-0 flex items-center" aria-hidden="true">{opt.icon}</span>}
              {opt.label !== undefined && <span>{opt.label}</span>}
              {opt.badge !== undefined && (
                <span className="ds-badge-crisp px-1 py-0.5 rounded-[2px] bg-white/[0.12] text-[9.5px] font-mono font-bold tabular-nums">
                  {opt.badge}
                </span>
              )}
            </button>
          </Tooltip>
        );
      })}
    </div>
  );
}

export function CapsuleSelect({
  ariaLabel,
  value,
  onChange,
  options,
  size = 'compact',
}: {
  ariaLabel: string;
  value: string;
  onChange: (value: string) => void;
  options: ReadonlyArray<{ value: string; label: string }>;
  size?: CapsuleSize;
}) {
  const heightClass = size === 'xs' ? 'h-6 text-[10px]' : size === 'toolbar' ? 'h-8 text-xs' : 'h-7 text-[11px]';
  return (
    <div className="relative inline-flex items-center h-full">
      <select
        aria-label={ariaLabel}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className={cn(
          heightClass,
          'pl-2 pr-6 bg-transparent border-0 rounded-none font-semibold appearance-none cursor-pointer',
          'text-slate-900 dark:text-zinc-100 focus:ring-0 focus:outline-none',
          'transition-colors duration-300 ease-[cubic-bezier(0.4,0,0.2,1)]',
        )}
      >
        {options.map((opt) => (
          <option key={opt.value} value={opt.value} className="bg-white dark:bg-[#101218] text-slate-900 dark:text-zinc-100">
            {opt.label}
          </option>
        ))}
      </select>
      <ChevronDown className="w-3 h-3 text-slate-400 absolute right-1.5 pointer-events-none" aria-hidden="true" />
    </div>
  );
}
```

### 2.2 Symmetric `PathActionRow` Component

Unify `DataDirRow` and `ExePathRow` (`InstancePathRows.tsx`) into one DRY component with aligned `w-[44px]` trailing slots:

```tsx
export interface PathRowAction {
  icon: ReactNode;
  ariaLabel: string;
  tooltip: string;
  onClick: () => void;
}

export function PathActionRow({
  leadingIcon,
  path,
  displayPath,
  actions,
}: {
  leadingIcon: ReactNode;
  path: string;
  displayPath: string;
  actions: ReadonlyArray<PathRowAction>;
}) {
  return (
    <div className="group flex items-center justify-between gap-1.5 px-2 py-1 rounded-[4px] bg-slate-50/90 dark:bg-[#12151f] border border-slate-200/80 dark:border-[#1e2432] hover:border-slate-300 dark:hover:border-[#2e374d] text-[10px] transition-colors duration-300 ease-[cubic-bezier(0.4,0,0.2,1)]">
      <Tooltip content={path} position="top">
        <div aria-label={path} data-full-path={path} className="flex items-center gap-1.5 min-w-0 flex-1 text-slate-600 dark:text-slate-300">
          <span className="shrink-0" aria-hidden="true">{leadingIcon}</span>
          <span className="truncate font-mono">{displayPath}</span>
        </div>
      </Tooltip>
      <div className="ds-reveal-actions inline-flex items-center justify-end gap-1 w-[44px] shrink-0">
        {actions.map((act) => (
          <Tooltip key={act.ariaLabel} content={act.tooltip} position="top">
            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                act.onClick();
              }}
              aria-label={act.ariaLabel}
              className="p-0.5 rounded-[3px] text-slate-500 dark:text-slate-300 hover:text-sky-600 dark:hover:text-cyan-400 hover:bg-slate-200/80 dark:hover:bg-[#1e2432] transition-colors duration-300 cursor-pointer"
            >
              {act.icon}
            </button>
          </Tooltip>
        ))}
      </div>
    </div>
  );
}
```

### 2.3 Tokenized Hover Mixins Instead of `!important` Override Blocks

Never write hardcoded purple utility overrides (`html.palette-one-dark .dark\:bg-\[\#171025\] { background-color: #282c34 !important; }`). Define semantic `--ui-*` / `--ds-*` custom properties once per `[data-theme="..."]` selector and reference them in one reusable LESS mixin or CSS class:

```less
// Parametric LESS mixin — zero !important theme hacks, automatic 0.3s transition & subtle tree glow
.ds-surface-interactive(@bg, @border, @hover-bg, @hover-border, @glow: none) {
  background-color: @bg;
  border: 1px solid @border;
  box-shadow: none;
  transition:
    background-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    border-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    box-shadow 300ms cubic-bezier(0.4, 0, 0.2, 1);

  &:hover:not(:disabled) {
    background-color: @hover-bg;
    border-color: @hover-border;
    box-shadow: @glow;
  }
}

.ds-card-item {
  .ds-surface-interactive(
    var(--ds-surface-card),
    var(--ds-border-well),
    var(--ds-surface-row-hover),
    var(--ds-border-hover),
    none
  );
}

.ds-tree-item {
  .ds-surface-interactive(
    transparent,
    transparent,
    rgba(255, 255, 255, 0.04),
    rgba(148, 163, 184, 0.22),
    ~'inset 0 1px 0 rgba(255, 255, 255, 0.04), 0 0 8px rgba(56, 189, 248, 0.12)'
  );
}
```

---

## 3. Side-by-Side BAD vs GOOD Architectural Pairs

| Area | ❌ BAD Architecture (Observed Defects) | ✅ GOOD Architecture (DRY + Tokenized) |
| :--- | :--- | :--- |
| **Header Capsules (`Navbar`, `AccountsToolbar`, `ViewModeCapsule`, `FleetMachinesTable`)** | 5 separate `SegmentedPill*` components + inline `rounded-full p-0.5 dark:border-[#40285e] dark:bg-[#171025]` wrappers with `duration-100/150/200` | Single `SegmentedCapsule` (`radius="4px"`, `overflow-hidden divide-x`, `rounded-none` items, `duration-300`, semantic `--ds-*` borders) + `CapsuleSelect` |
| **Fleet Rows (`FleetMachineRow`)** | Purple `Send` button (`bg-purple-500/15 text-purple-300 border-purple-500/30`), mixed `rounded`, `rounded-md`, `rounded-full` chips, `duration-150` | Neutral/sky `Send` button (`rounded-[4px]`, `.ds-btn-waterdrop`, `duration-300`), uniform `rounded-[3px]` status chips (`Lead`, `Local`, `ONLINE`, `Mesh`, `insts`) |
| **Instance Path Rows (`InstancePathRows`)** | Duplicated `DataDirRow` (1 icon) + `ExePathRow` (2 icons) JSX with jagged right edge and mismatched hover classes | Single `PathActionRow` enforcing symmetric `w-[44px]` `[Reveal \| Copy]` slot and identical `300ms` transitions |
| **Prompt Tree & Cards (`InstanceCardProjects`, `ProjectNode`, `DetailHeader`)** | Naked `.agm-hover-shade` purple wash on project rows; `#0c0817` / `#120a1f` / `#40285e` / `purple-950` in `TreePanel` & `ProjectNode`; `p-0.5` pill gaps | Neutral `.agm-card-left-stripe.agm-hover-shade` + `.ds-tree-item` (`0 0 8px` soft hover cap), `DetailHeader` `overflow-hidden rounded-[4px] h-7` |
| **Theme Switching (`App.css` vs `ui-tokens.css`)** | 120+ lines of `.theme-onedarkpro .dark\:bg-\[\#171025\] !important` overriding baked purple classes | Set `--ds-surface-*` / `--ui-*` once per theme root; components never emit hardcoded `#171025` / `#40285e` |

---

## 4. Cross-References

| Reference | Location |
| :--- | :--- |
| Contrast Play & Path Row Symmetry | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) |
| CSS3 `0.3s` Motion, Water-Drop & Glow Rules | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Compact Buttons, Radii & Grouping | [48-compact-buttons-border-radius-and-icon-grouping.md](./48-compact-buttons-border-radius-and-icon-grouping.md) |
| Blind-AI & Human Reviewer Checklist | [50-ai-and-reviewer-design-checklist.md](./50-ai-and-reviewer-design-checklist.md) |
| Compact App UI DRY Rules | [../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md](../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md) |
