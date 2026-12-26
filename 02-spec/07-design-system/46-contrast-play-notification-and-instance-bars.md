# 46 — Contrast Play: Notification Bars & Instance / Prompt Tree Bars

> **/goal** Define copyable, WCAG AA/AAA verified dark-glass and light-mode contrast play contracts for Notification Bars, Stacked Toast Decks, Instance Card Bars, Path Action Rows, and Prompt Tree Toolbars.
> **/learn** Anchor surfaces in stepped neutral luminance layers (`#0c0d12`, `#101218`, `#121214`, `#0e1017`), separate planes with crisp `1px` hairlines, keep all readable text and metadata at `>= 4.5:1`, and replace purple chrome washes with restrained neutral contrast.
>
> **Keep this file.** Also read [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md). Do not delete a rule here because file 51 exists. File 51 adds highlight yellow `#ffda46` and mind-map borders. Compact app chrome in this file still applies.

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. Contrast Play Principles for Dense App Surfaces

Dense developer interfaces fail visually in two opposite ways: either everything flattens into a monochrome slab with low-contrast `4.0:1` gray labels, or every badge and border shouts in saturated neon purple/rainbow tones (`richColors` toasts, `#40285e` capsule borders, `#171025` boxes). **Contrast play** solves both by pairing deep, calm neutral planes with crisp `1px` structural hairlines, high-luminance foreground ink, and disciplined semantic accents.

| Invariant | Target Threshold | Dark Surface Rule | Light Surface Rule |
| :--- | :--- | :--- | :--- |
| **Primary Headings & Titles** | `>= 7.0:1` (AAA) | `#f4f4f5` (`zinc-100`) on `#0c0d12` / `#101218` (`16.9:1`–`17.9:1`) | `#0f172a` (`slate-900`) on `#ffffff` (`17.8:1`) |
| **Body & Supporting Copy** | `>= 4.5:1` (AA) | `#d4d4d8` (`zinc-300`) or `#a1a1aa` (`zinc-400`) (`7.1:1`–`12.6:1`) | `#334155` (`slate-700`) or `#475569` (`slate-600`) (`7.6:1`–`10.3:1`) |
| **Timestamps & Telemetry Metadata** | `>= 4.5:1` (AA) | Elevate `#71717a` (`zinc-500`, `~4.0:1` FAIL) to `#a1a1aa` (`zinc-400`, `7.1:1` PASS) or `#67e8f9` (`cyan-300`, `12.6:1` PASS) | `#475569` (`slate-600`, `7.6:1`) on `#f8fafc` |
| **1px Structural Hairlines** | `>= 1.25:1` boundary step | `#1e2430`, `#1e2432`, or `rgba(255, 255, 255, 0.09)` | `#e2e8f0` (`slate-200`) / `rgba(15, 23, 42, 0.10)` |
| **Amber / Yellow Ink Inversion** | `>= 7.0:1` (AAA) | When fill is bright yellow/amber (`#fde047` / `#facc15`), force near-black ink `#090611` (`14.8:1`), never white | Same: `#090611` on `#fde047`, or `#92400e` (`amber-800`) on `amber-500/15` |
| **Focus & Pick Rings** | `>= 3.0:1` Graphic | `rgba(255, 255, 255, 0.25)` or `#38bdf8` (`sky-400`) `2px` ring | `#0284c7` (`sky-600`) `2px` ring |

---

## 2. Copyable Contrast Play CSS Variables

All notification bars, stacked toast cards, instance headers, path rows, and tree sidebars MUST consume these semantic contrast tokens rather than duplicating inline hex literals or purple theme overrides:

```css
/* ==========================================================================
   Compact App Surface & Contrast Play Tokens (Light + Dark Parity)
   Source alignment: ui-tokens.css (.palette-antigravity-studio) & Toast/Modal
   ========================================================================== */

:root {
  --ds-surface-canvas: #f8fafc;
  --ds-surface-panel: #ffffff;
  --ds-surface-row: #f8fafc;
  --ds-surface-row-hover: #f1f5f9;
  --ds-surface-well: #f1f5f9;
  --ds-surface-tooltip: rgba(255, 255, 255, 0.97);

  --ds-border-hairline: #e2e8f0;
  --ds-border-hover: #cbd5e1;
  --ds-border-divider: rgba(148, 163, 184, 0.35);

  --ds-ink-primary: #0f172a;
  --ds-ink-secondary: #334155;
  --ds-ink-muted: #475569;       /* >= 7.0:1 on #ffffff / #f8fafc */
  --ds-ink-on-amber: #090611;    /* Mandatory dark ink on yellow/amber fills */

  --ds-accent-info: #0284c7;
  --ds-accent-success: #059669;
  --ds-accent-warning: #b45309;
  --ds-accent-danger: #e11d48;
  --ds-accent-critical: #dc2626;
}

.dark {
  --ds-surface-canvas: #0c0d12;                 /* NotificationsModal & root bar */
  --ds-surface-panel: #101218;                  /* Feed rows, headers, footers */
  --ds-surface-card: #0e1017;                   /* InstanceCard & project rows */
  --ds-surface-well: #12151f;                   /* DataDirRow & ExePathRow */
  --ds-surface-toast: rgba(18, 18, 20, 0.98);   /* Resting stacked toast card */
  --ds-surface-toast-bar: rgba(18, 18, 20, 0.96);
  --ds-surface-toast-pick: #19191d;             /* Hovered / picked toast card */
  --ds-surface-tooltip: rgba(22, 25, 34, 0.97); /* Dark-glass Tooltip & badges */
  --ds-surface-code: #08090d;                   /* Notification payload <pre> */

  --ds-border-hairline: #1e2430;
  --ds-border-well: #1e2432;
  --ds-border-hover: #2e374d;
  --ds-border-toast: rgba(255, 255, 255, 0.09);
  --ds-border-toast-pick: rgba(255, 255, 255, 0.25);

  --ds-ink-primary: #f4f4f5;     /* 17.9:1 on #0c0d12 */
  --ds-ink-secondary: #d4d4d8;   /* 12.6:1 on #101218 */
  --ds-ink-muted: #a1a1aa;       /* 7.1:1 on #101218 — NEVER drop to #71717a */
  --ds-ink-cyan: #67e8f9;        /* 12.6:1 on #101218 */
  --ds-ink-on-amber: #090611;

  --ds-accent-info: #38bdf8;
  --ds-accent-success: #1af18d;
  --ds-accent-warning: #fbbf24;
  --ds-accent-danger: #fb7185;
  --ds-accent-critical: #f87171;
}
```

---

## 3. Notification Bar & Stacked Toast Deck

### 3.1 Dark-Glass Surface Stack & Floating Control Bar

Anchored notifications (`ToastContainer`, `NotificationsModal`, `NotificationFeedRow`, `NotificationDetailModal`, and the navbar `NotificationCenterBadge` + `ErrorQueueBadge` capsule) form one cohesive dark-glass visual family:

| Surface Layer | Hex / RGBA Token | Border Token | Role | Contrast Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Toast Control Bar** | `#121214` @ `96%` | `rgba(255, 255, 255, 0.09)` + `divide-white/[0.08]` | `All Notifications [N]`, `+{N} more`, `Clear` above deck | `#e4e4e7` text on `#121214` (`15.2:1`) |
| **Resting Toast Card** | `#121214` @ `98%` | `rgba(255, 255, 255, 0.09)` + top `inset 0 1px 0 rgba(255,255,255,0.06)` | `380px` max-width, `rounded-2xl`, `p-3.5`, `3px` `.agm-toast-progress` footer | Title `#fafafa` (`18.1:1`), body `#e4e4e7` (`15.2:1`), age `#d4d4d8` (`12.6:1`) |
| **Picked Toast Card** | `#19191d` | `rgba(255, 255, 255, 0.25)` + `ring-1 ring-white/25` | Active hovered/focused card in expanded deck (`scale-[1.01]`, `z-40`) | Non-picked siblings dim to `opacity-85` while staying legible |

> **Superseded Note (Plan 580 — Master Precedence):** For **toast cards**, [`76-notifications-visibility-toast-timer-and-inline-alerts.md`](./76-notifications-visibility-toast-timer-and-inline-alerts.md) and [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) supersede `rounded-2xl`, `scale-[1.01]` hover zoom, and dark-only toast chrome above: use **`rounded-[4px]`**, **`transform: none`** on hover/active, and **Light + Dark WCAG AA (`>= 4.5:1`)** severity tokens with an always-visible `×` close button.
| **Notification Modal Shell** | `#0c0d12` | `1px solid #1e2430`, `rounded-[4px]` | Dialog backdrop `bg-black/75`, content scroll frame | Zero heavy purple tint or `backdrop-blur-md` stack |
| **Notification Feed Row & Header** | `#101218` | `1px solid #1e2430` (`divide-[#1e2430]`) | Unread dot `bg-cyan-400` + unread tint `bg-cyan-500/[0.04]` | Hover shifts cleanly to `rgba(255, 255, 255, 0.03)` |
| **Navbar Utility Capsule** | `var(--ds-surface-panel)` (`#101218`) | `1px solid var(--ds-border-hairline)` (`#1e2430`) | Contiguous `[ Debug | Notifications | Errors ]` navbar group | Replaces legacy `#171025` / `#40285e` purple box |

### 3.2 Five Notification Severities (WCAG AA Verified)

Every severity level uses a tinted icon well (`w-5 h-5` in rows, `w-8 h-8` in toasts), a crisp `1px` border, a distinct Lucide icon, and a `>= 4.5:1` foreground token across both themes:

| Severity | Light Badge Classes | Dark Badge & Icon Box Classes | Progress Bar Token | Dark Contrast Ratio |
| :--- | :--- | :--- | :--- | :--- |
| **`Success`** | `bg-emerald-500/15 text-emerald-700 border-emerald-500/35` | `dark:text-emerald-300` / box `bg-emerald-500/[0.12] border-emerald-500/25 text-emerald-400` | `bg-emerald-400/85` | `#6ee7b7` on `#121e1a` (`~10.9:1`) |
| **`Info`** | `bg-sky-500/15 text-sky-700 border-sky-500/35` | `dark:text-sky-300` / box `bg-sky-500/[0.12] border-sky-500/25 text-sky-400` | `bg-sky-400/85` | `#7dd3fc` on `#101a24` (`~10.5:1`) |
| **`Warning`** | `bg-amber-500/15 text-amber-700 border-amber-500/35` | `dark:text-amber-300` / box `bg-amber-500/[0.12] border-amber-500/25 text-amber-400` | `bg-amber-400/85` | `#fcd34d` on `#1f190f` (`~11.8:1`) |
| **`Error`** | `bg-rose-500/15 text-rose-700 border-rose-500/35` | `dark:text-rose-300` / box `bg-rose-500/[0.12] border-rose-500/25 text-rose-400` | `bg-rose-400/85` | `#fda4af` on `#201218` (`~9.1:1`) |
| **`Critical`** | `bg-red-600/20 text-red-700 border-red-500/45` | `dark:text-red-300` / box `bg-red-500/[0.15] border-red-500/35 text-red-400` | `bg-rose-400/85` | `#fca5a5` on `#261115` (`~8.7:1`) |

### 3.3 Eight Category Pills (Split-DB Mapped)

Each notification category maps 1:1 to its isolated Split-DB file and compact `rounded-[3px]` pill styling (`px-1.5 py-0.5 text-[10px] font-semibold border`):

| Category Enum | Short Pill | SQLite File | Light + Dark Pill Classes |
| :--- | :--- | :--- | :--- |
| `AccountSwitch` | `Switch` | `category-account-switch.db` | `bg-sky-500/15 text-sky-700 dark:text-sky-300 border-sky-500/35` |
| `LowCredit` | `Credit` | `category-low-credit.db` | `bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/35` |
| `PromptQueue` | `Prompts` | `category-prompt-queue.db` | `bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-500/35` |
| `IdleAlert` | `Idle` | `category-idle-alert.db` | `bg-orange-500/15 text-orange-700 dark:text-orange-300 border-orange-500/35` |
| `SystemUpdate` | `Update` | `category-system-update.db` | `bg-indigo-500/15 text-indigo-700 dark:text-indigo-300 border-indigo-500/35` |
| `EmailConfig` | `Email` | `category-email-config.db` | `bg-cyan-500/15 text-cyan-700 dark:text-cyan-300 border-cyan-500/35` |
| `ErrorAlert` | `Errors` | `category-error-alert.db` | `bg-rose-500/15 text-rose-700 dark:text-rose-300 border-rose-500/35` |
| `General` | `General` | `category-general.db` | `bg-zinc-500/15 text-zinc-700 dark:text-zinc-300 border-zinc-500/35` |

### 3.4 BAD vs GOOD Notification Contrast Play

**BAD — `richColors`, Low-Contrast Metadata & Purple Navbar Chrome:**

```tsx
// ❌ BAD 1: Sonner richColors floods entire toast in neon fill and clashes with dark-glass deck
<Toaster richColors={true} />

// ❌ BAD 2: Hardcoded purple border on neutral navbar badge & sub-4.5:1 zinc-500 metadata on #101218
<div className="rounded-full bg-[#171025]/90 border border-[#40285e] p-0.5 divide-x divide-[#40285e]/80">
  <span className="bg-slate-800 text-slate-300 border border-[#40285e]">0</span>
</div>
<div className="bg-[#101218]">
  {/* #71717a (zinc-500) over #101218 yields ~4.0:1 — FAILS WCAG AA 4.5:1 */}
  <span className="text-[10px] font-mono text-zinc-500">db:category-prompt-queue.db</span>
  {/* Unjustified purple action icon */}
  <button className="text-purple-300 hover:bg-purple-500/15"><RotateCw /></button>
</div>
```

**GOOD — Calibrated Dark-Glass Surfaces, `1px` Hairlines & `>= 4.5:1` Contrast:**

```tsx
// ✅ GOOD 1: Dark-glass toast card + stack bar using neutral charcoal luminance steps
<div className="inline-flex items-center rounded-[4px] bg-[#121214]/[0.96] border border-white/[0.09] divide-x divide-white/[0.08] overflow-hidden shadow-lg">
  <button
    type="button"
    className="inline-flex items-center gap-1.5 px-2.5 h-7 text-[11px] font-medium text-zinc-200 hover:text-white hover:bg-white/[0.08] transition-colors duration-300 cursor-pointer"
  >
    <Bell className="w-3.5 h-3.5 text-cyan-400" aria-hidden="true" />
    <span>All Notifications</span>
    <span className="px-1.5 py-0.5 rounded-[3px] bg-white/[0.10] text-[10px] font-semibold text-zinc-100 tabular-nums">
      {badgeCount}
    </span>
  </button>
  <button
    type="button"
    className="inline-flex items-center gap-1 px-2.5 h-7 text-[11px] font-medium text-zinc-300 hover:text-rose-300 hover:bg-rose-500/10 transition-colors duration-300 cursor-pointer"
  >
    <Trash2 className="w-3.5 h-3.5" aria-hidden="true" />
    <span>Clear</span>
  </button>
</div>

// ✅ GOOD 2: Neutral navbar capsule & >= 4.5:1 metadata row (zinc-400 = 7.1:1 on #101218)
<div className="inline-flex items-center overflow-hidden rounded-[4px] bg-[var(--ds-surface-panel)] border border-[var(--ds-border-hairline)] divide-x divide-[var(--ds-border-hairline)] shadow-xs">
  <span className="bg-slate-100 dark:bg-zinc-800 text-slate-800 dark:text-zinc-200 border border-slate-300 dark:border-zinc-700 px-1 rounded-[2px] font-mono text-[10px] font-bold">
    {badgeValue}
  </span>
</div>
<div className="bg-[#101218] border-[#1e2430]">
  <span className="text-[10px] font-mono text-zinc-400">db:category-prompt-queue.db</span>
  <button className="text-sky-300 hover:bg-sky-500/15 transition-colors duration-300"><RotateCw /></button>
</div>
```

---

## 4. Instance Card Header, Path Rows & Prompt Tree Bar

### 4.1 Instance Card Shell, Active Stripes & Running Bars

Each Instance Card (`InstanceCard`) sits on dark `#0e1017` (`bg-white` in light mode) with `1px` `#1e2432` border (`border-slate-200` in light mode). Active / running emphasis uses **restrained edge and hairline cues** instead of neon purple washes:

```css
/* Instance card left accent stripe — fades in on hover/focus without purple bloom */
.agm-card-left-stripe {
  position: relative;
}

.agm-card-left-stripe::after {
  content: "";
  position: absolute;
  left: 1px;
  top: 4px;
  bottom: 4px;
  width: 3px;
  border-radius: 9999px;
  background: var(--ui-accent-fg, #facc15);
  opacity: 0;
  transition: opacity 300ms cubic-bezier(0.4, 0, 0.2, 1);
  pointer-events: none;
  z-index: 2;
}

.agm-card-left-stripe:hover::after,
.agm-card-left-stripe:focus-within::after {
  opacity: 1;
}

/* Neutralize legacy purple wash tokens when combined on dark cards */
.dark .agm-card-left-stripe.agm-hover-shade {
  --agm-wash-ring: rgba(148, 163, 184, 0.16);
  --agm-wash-glow: rgba(15, 23, 42, 0.32);
  --agm-wash-inset: rgba(255, 255, 255, 0.04);
  --agm-wash-veil: linear-gradient(
    128deg,
    rgba(255, 255, 255, 0.035) 0%,
    rgba(148, 163, 184, 0.02) 50%,
    rgba(56, 189, 248, 0.02) 100%
  );
}
```

For active running project rows inside `InstanceCardProjects`:
- **Active running border:** `border-emerald-500/60` with soft `2px` bottom progress bar (`h-[2px] bg-gradient-to-r from-emerald-500 via-teal-400 to-emerald-300`), never a saturated purple card wash.
- **Liveness dot (`6px`–`8px`):** `#1af18d` / `bg-emerald-500` with restrained `0 0 5px rgba(16, 185, 129, 0.5)` dot glow only.

### 4.2 Balanced `DataDir` + `ExePath` Action Containers

In `InstancePathRows`, sibling rows (`DataDirRow` and `ExePathRow`) share the exact same container surface (`bg-slate-50/90 dark:bg-[#12151f] border border-slate-200/80 dark:border-[#1e2432] hover:border-slate-300 dark:hover:border-[#2e374d] rounded-[4px] px-2 py-1`), and MUST expose **symmetric right-edge icon slots** so `Copy` buttons align vertically down the card edge:

**BAD — Asymmetric Right Action Count (Visual Jaggedness on Card Right Edge):**

```tsx
// ❌ BAD: DataDirRow has 1 icon while ExePathRow has 2 icons -> Copy button sits shifted vs sibling
<div className="data-dir-row flex items-center justify-between">
  <span className="truncate font-mono">{truncatePath(dataDir)}</span>
  <button aria-label="Copy directory path"><Copy className="w-3 h-3" /></button>
</div>
<div className="exe-path-row flex items-center justify-between">
  <span className="truncate font-mono">{truncatePath(exePath)}</span>
  <div className="flex items-center gap-1">
    <button aria-label="View executable"><FolderOpen className="w-3 h-3" /></button>
    <button aria-label="Copy executable path"><Copy className="w-3 h-3" /></button>
  </div>
</div>
```

**GOOD — Symmetric Paired Action Slot Across Both Path Rows:**

```tsx
// ✅ GOOD: Both DataDirRow and ExePathRow use identical 2-button trailing container (Reveal + Copy)
<div className="flex items-center justify-between gap-1.5 px-2 py-1 rounded-[4px] bg-slate-50/90 dark:bg-[#12151f] border border-slate-200/80 dark:border-[#1e2432] hover:border-slate-300 dark:hover:border-[#2e374d] text-[10px] transition-colors duration-300">
  <div className="flex items-center gap-1.5 min-w-0 flex-1 text-slate-600 dark:text-slate-300">
    <Folder className="w-3 h-3 shrink-0 text-sky-600 dark:text-sky-400" />
    <span className="truncate font-mono">{truncatePath(pathValue)}</span>
  </div>
  <div className="inline-flex items-center justify-end gap-1 w-[44px] shrink-0">
    <button
      type="button"
      onClick={onRevealInExplorer}
      className="p-0.5 rounded-[3px] text-slate-500 dark:text-slate-300 hover:text-sky-600 dark:hover:text-cyan-400 hover:bg-slate-200/80 dark:hover:bg-[#1e2432] transition-colors duration-300 cursor-pointer"
      aria-label="Reveal location in File Explorer"
    >
      <FolderOpen className="w-3 h-3" />
    </button>
    <button
      type="button"
      onClick={onCopyPath}
      className="p-0.5 rounded-[3px] text-slate-500 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-200/80 dark:hover:bg-[#1e2432] transition-colors duration-300 cursor-pointer"
      aria-label="Copy path"
    >
      <Copy className="w-3 h-3" />
    </button>
  </div>
</div>
```

### 4.3 Prompt Tree Bar & 4-Tier Origin Contrast (Light + Dark Modes)

The Prompt Tree Sidebar (`TreePanel`, `ProjectNode`, `ConversationNode`, `ConversationTurnRow`) and `DetailHeader` bar MUST replace `#0c0817` / `#171025` / `#40285e` purple containers with neutral dark-glass planes, reserving purple strictly for the `SubagentInstruction` origin tier:

| Prompt Tree Element | Light Mode Contrast Pair | Dark Mode Contrast Pair | Contrast Ratio (Text / Ground) |
| :--- | :--- | :--- | :--- |
| **Tree Panel Filter Header** | `bg-slate-50/95 border-slate-200 text-slate-800` | `dark:bg-[#0c0d12]/95 dark:border-[#1e2430] dark:text-zinc-100` | `#f4f4f5` on `#0c0d12` (`17.9:1`) |
| **Project Scope & Search Input** | `bg-white border-slate-200 text-slate-900` | `dark:bg-[#101218] dark:border-[#1e2430] dark:text-zinc-100` | `#f4f4f5` on `#101218` (`16.9:1`) |
| **Selected Conversation / Turn Row** | `bg-sky-50 border-sky-500 text-sky-950` | `dark:bg-sky-500/20 dark:border-sky-400 dark:text-sky-100` | `#e0f2fe` on `#132638` (`~11.7:1`) |
| **Running Turn Row** | `bg-emerald-50 border-emerald-500 text-emerald-950` | `dark:bg-emerald-500/15 dark:border-emerald-400 dark:text-emerald-100` | `#d1fae5` on `#0f241d` (`~12.1:1`) |
| **Queued Turn Row** | `bg-amber-50 border-amber-500 text-amber-950` | `dark:bg-amber-500/15 dark:border-amber-500/40 dark:text-amber-200` | `#fde68a` on `#211b10` (`~11.6:1`) |
| **`USER_PROMPT` Badge** | `bg-sky-500/15 text-sky-800 border-sky-500/35` | `dark:text-sky-300` | `#7dd3fc` on `#101a24` (`~10.5:1`) |
| **`SUBAGENT_INSTRUCTION` Badge** | `bg-purple-500/15 text-purple-800 border-purple-500/35` | `dark:text-purple-300` (semantic origin ONLY) | `#d8b4fe` on `#1c1427` (`~8.6:1`) |
| **`SYSTEM_MESSAGE` Badge** | `bg-zinc-500/15 text-zinc-800 border-zinc-500/35` | `dark:text-zinc-300` | `#d4d4d8` on `#18191e` (`~10.9:1`) |
| **`TOOL_OUTPUT` Badge** | `bg-amber-500/15 text-amber-800 border-amber-500/35` | `dark:text-amber-300` | `#fcd34d` on `#1f190f` (`~11.8:1`) |
| **`DetailHeader` Outer Action Bar** | `bg-slate-100/95 border-slate-200/80 divide-slate-200/70` | `dark:bg-zinc-900/95 dark:border-zinc-700/80 dark:divide-zinc-800` | `#f4f4f5` on `#18181b` (`15.8:1`) |

---

## 5. Cross-References

| Reference | Location |
| :--- | :--- |
| Motion, Water-Drop & Glow Restraint | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Compact Buttons, Radii & Grouping | [48-compact-buttons-border-radius-and-icon-grouping.md](./48-compact-buttons-border-radius-and-icon-grouping.md) |
| DRY UI Architecture & Anti-Patterns | [49-design-system-dry-architecture-and-anti-patterns.md](./49-design-system-dry-architecture-and-anti-patterns.md) |
| Blind-AI & Human Reviewer Checklist | [50-ai-and-reviewer-design-checklist.md](./50-ai-and-reviewer-design-checklist.md) |
| Compact App UI Coding Guidelines | [../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md](../02-coding-guidelines/24-app-ui-design-system/02-compact-tokens-and-dry-rules.md) |
