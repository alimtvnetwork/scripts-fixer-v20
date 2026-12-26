# Notification Color Tokens, Severities & Contrast Specification

**Version:** 4.0.0
**Updated:** 2026-11-29
**Status:** Active
**Confidence:** Production-Ready
**Scope:** Dark-glass `--ui-*` color architecture, 5 semantic severities, 8 category badge palettes, WCAG AA/AAA contrast guarantees, light/dark theme parity, and pill-in-pill elimination.

---

## 1. Dark-Glass Surface & `--ui-*` Token Architecture

Notifications render across two complementary dark-glass elevation layers:
1. **Floating Toast Deck & Segmented Capsule:** High-opacity dark charcoal glass (`#121214/[0.98]` resting, `#19191d` active hover) that preserves WCAG contrast regardless of whether the host application viewport is in light or dark theme.
2. **Notifications Center & Detail Modals (`NotificationsModal`, `NotificationDetailModal`):** Crisp ultra-dark slate canvas (`#0c0d12` well, `#101218` header/rows/toolbar, `#1e2430` hairline borders).

### 1.1 Core CSS Custom Properties (`src/styles/ui-tokens.css` / `src/index.css`)

```css
:root {
  /* Core modal & notification surface tokens */
  --ui-canvas: #0c0d12;
  --ui-surface-1: #121214;
  --ui-surface-1-hover: #19191d;
  --ui-surface-2: #101218;
  --ui-surface-hover: #19191d;
  --ui-border-subtle: #1e2430;
  --ui-border-glass: rgba(255, 255, 255, 0.09);
  --ui-border-hover: rgba(255, 255, 255, 0.25);

  /* Typography contrast tokens */
  --ui-text-primary: #f4f4f5;
  --ui-text-secondary: #d4d4d8;
  --ui-text-muted: #a1a1aa;

  /* Segmented capsule & elevation tokens */
  --ui-pill-bg: rgba(18, 18, 20, 0.96);
  --ui-pill-divider: rgba(255, 255, 255, 0.08);
  --ui-shadow-deck: inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 20px 48px -12px rgba(0, 0, 0, 0.65);
}

/* Light-mode host still preserves dark-glass toast deck parity */
[data-theme="light"] {
  --ui-toast-surface: rgba(18, 18, 20, 0.98);
  --ui-toast-surface-hover: #19191d;
  --ui-toast-text-primary: #fafafa;
  --ui-toast-text-secondary: #e4e4e7;
}
```

### 1.2 Surface Token Reference Table

| Surface / Element | Hex / Alpha Token | Border / Divider | Purpose |
| :--- | :--- | :--- | :--- |
| **Modal Shell & Input Well** | `#0c0d12` | `border-[#1e2430]` | `NotificationsModal` canvas, search boxes, inline segmented button bars, `NotificationDetailModal` shell |
| **Modal Chrome, Toolbar & Rows** | `#101218` | `border-[#1e2430]` / `divide-[#1e2430]` | Modal header, category chip bar, `NotificationFeedRow`, `NotificationRuleRow`, native `<option>` popups |
| **Toast Card (Resting)** | `#121214/[0.98]` | `border-white/[0.09]` | Floating toast deck card (`bg-[#121214]/[0.98]`) |
| **Toast Top Capsule** | `#121214/[0.96]` | `border-white/[0.09]` / `divide-white/[0.08]` | Floating `All Notifications \| +N more \| Clear` control capsule |
| **Toast Card (Hover / Active)** | `#19191d` | `border-white/25 ring-1 ring-white/25` | Highlighted toast card when `isHoveredCard` is active |
| **Raw JSON Payload Well** | `#08090d` | `border-[#1e2430]` | Monospace payload block in `NotificationDetailModal` |
| **Navbar Diagnostics Capsule** | `#171025/90` (`var(--ui-pill-bg)`) | `border-[#40285e]` / `divide-[#40285e]/80` | `[Debug] \| [NotificationCenterBadge] \| [ErrorQueueBadge]` |

---

## 2. Five Semantic Severities (`NotificationSeverityType`)

The subsystem standardizes **5 active semantic severities** (`Success`, `Info`, `Warning`, `Error`, `Critical`) plus `None` fallback mapped visually to `Info`.

| Severity | Toast Icon Box | Icon Stroke | Countdown Bar | Feed / Modal Badge (`light` + `dark:`) |
| :--- | :--- | :--- | :--- | :--- |
| **`Success`** | `bg-emerald-500/[0.12] border-emerald-500/25` | `text-emerald-400` (`CheckCircle2`) | `bg-emerald-400/85` | `bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-500/35` |
| **`Info`** | `bg-sky-500/[0.12] border-sky-500/25` | `text-sky-400` (`Info`) | `bg-sky-400/85` | `bg-sky-500/15 text-sky-700 dark:text-sky-300 border-sky-500/35` |
| **`Warning`** | `bg-amber-500/[0.12] border-amber-500/25` | `text-amber-400` (`AlertTriangle`) | `bg-amber-400/85` | `bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/35` |
| **`Error`** | `bg-rose-500/[0.12] border-rose-500/25` | `text-rose-400` (`XOctagon`) | `bg-rose-400/85` | `bg-rose-500/15 text-rose-700 dark:text-rose-300 border-rose-500/35` |
| **`Critical`** | `bg-red-500/[0.15] border-red-500/35 ring-1 ring-red-500/30` | `text-red-400` (`XOctagon`) | `bg-red-500` | `bg-red-600/20 text-red-700 dark:text-red-300 border-red-500/45` |

> **Toast Severity Mapping Rule:** Toast cards map `Critical` to the `'error'` toast channel with escalated `6500ms`–`15000ms` duration and red ring emphasis while preserving `severityType = NotificationSeverityType.Critical` in Split-DB storage and `NotificationDetailModal`.

---

## 3. Eight Category Pill Color Tokens (`NotificationCategoryType`)

Each of the 8 Split-DB categories carries an invariant pill palette across `NotificationsModal` rows, chips, `NotificationRuleRow`, and `NotificationDetailModal`:

| Category Enum | Short Label | Split-DB Filename | Badge Classes (`light` + `dark:`) | Accent Hue |
| :--- | :--- | :--- | :--- | :--- |
| `AccountSwitch` | `Switch` | `category-account-switch.db` | `bg-sky-500/15 text-sky-700 dark:text-sky-300 border-sky-500/35` | Sky (`#38bdf8`) |
| `LowCredit` | `Credit` | `category-low-credit.db` | `bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/35` | Amber (`#f59e0b`) |
| `PromptQueue` | `Prompts` | `category-prompt-queue.db` | `bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-500/35` | Emerald (`#10b981`) |
| `IdleAlert` | `Idle` | `category-idle-alert.db` | `bg-orange-500/15 text-orange-700 dark:text-orange-300 border-orange-500/35` | Orange (`#f97316`) |
| `SystemUpdate` | `Update` | `category-system-update.db` | `bg-indigo-500/15 text-indigo-700 dark:text-indigo-300 border-indigo-500/35` | Indigo (`#6366f1`) |
| `EmailConfig` | `Email` | `category-email-config.db` | `bg-cyan-500/15 text-cyan-700 dark:text-cyan-300 border-cyan-500/35` | Cyan (`#06b6d4`) |
| `ErrorAlert` | `Errors` | `category-error-alert.db` | `bg-rose-500/15 text-rose-700 dark:text-rose-300 border-rose-500/35` | Rose (`#f43f5e`) |
| `General` | `General` | `category-general.db` | `bg-zinc-500/15 text-zinc-700 dark:text-zinc-300 border-zinc-500/35` | Zinc (`#71717a`) |

---

## 4. WCAG AA/AAA Contrast Rules & Light/Dark Parity

| Text / Component Pair | Foreground | Background | Ratio | Standard |
| :--- | :--- | :--- | :--- | :--- |
| **Toast Title (`text-zinc-50`)** | `#fafafa` | `#121214` | `17.9 : 1` | WCAG AAA (`>= 7.0:1`) |
| **Toast Body (`text-zinc-200`)** | `#e4e4e7` | `#121214` | `14.8 : 1` | WCAG AAA (`>= 7.0:1`) |
| **Toast Timestamp (`text-zinc-300`)** | `#d4d4d8` | `#121214` | `12.6 : 1` | WCAG AAA (`>= 7.0:1`) |
| **Modal Title & Primary Text** | `#f4f4f5` | `#0c0d12` | `17.6 : 1` | WCAG AAA (`>= 7.0:1`) |
| **Modal Secondary Text (`text-zinc-300`)** | `#d4d4d8` | `#101218` | `12.8 : 1` | WCAG AAA (`>= 7.0:1`) |
| **Details CTA (`text-cyan-200` on `cyan-500/15`)** | `#a5f3fc` | `#102a36` | `10.1 : 1` | WCAG AAA (`>= 7.0:1`) |
| **Toast Hover Border (`border-white/25`)** | `rgba(255,255,255,0.25)` | `#19191d` | `3.2 : 1` | WCAG AA UI (`>= 3.0:1`) |

### Light/Dark Parity Rules

1. **Isolated Dark-Glass Toast Surface:** Floating toast cards (`Toast.tsx`) and the top deck capsule (`ToastContainer.tsx`) MUST always bind explicit dark-glass backgrounds (`bg-[#121214]/[0.98]`, hover `bg-[#19191d]`) and light foreground text (`text-zinc-50`, `text-zinc-200`) rather than theme-relative `bg-background` / `text-foreground`. This guarantees zero white-on-light or dark-on-dark contrast failures when toggling host light/dark mode.
2. **Paired Light/Dark Badges:** Category pills and severity badges inside dual-theme components MUST pair explicit light ink (`text-*-700`) with dark ink (`dark:text-*-300`) over translucent `15%` tinted surfaces.
3. **Banned `richColors`:** Never set `richColors={true}` on third-party toast libraries (`sonner`, `react-hot-toast`); custom dark-glass tokens are mandatory.

---

## 5. Pill-in-Pill Defect Elimination

Nested rounded white boxes inside dark segmented capsules create visual noise and break dark-glass continuity. Enforce these three rules on every segmented bar:

1. **Contiguous Bordered Capsule:** Wrap adjacent toolbar controls in a single container with `inline-flex items-center rounded-[3px] border border-[#1e2430] bg-[#0c0d12] divide-x divide-[#1e2430] overflow-hidden` (or `rounded-full` in the top navbar / floating deck capsule).
2. **Borderless Transparent Inline `<select>`:** Any `<select>` mounted inside a segmented capsule (`NotificationsToolbar`, `NotificationDetailModal`, `NotificationErrorsToolbar`) MUST use:
   ```tsx
   className="px-1.5 py-1 text-[11px] font-medium bg-transparent text-zinc-200 border-0 focus:ring-0 focus:outline-none cursor-pointer"
   ```
   And every `<option>` child MUST declare `className="bg-[#101218] text-zinc-100"` so Windows/Chromium native popups do not flash a bright white rectangle.
3. **Flat Inner Segments:** Direct child buttons inside a segmented capsule MUST NOT use independent outer `rounded-full` borders; only outer-edge buttons in circular header pills apply `rounded-l-full` / `rounded-r-full`.

---

## 6. TypeScript Color & Style Token Reference

```ts
// src/components/notifications/notificationTokens.ts
import { AlertTriangle, CheckCircle2, Info, XOctagon } from 'lucide-react';
import type { ComponentType } from 'react';
import { NotificationCategoryType, NotificationSeverityType } from '../../types/notifications';

export type ToastType = 'success' | 'info' | 'warning' | 'error';

export const NOTIFICATION_SURFACE_TOKENS = {
  modalCanvas: 'bg-[#0c0d12] border-[#1e2430] text-zinc-100',
  modalPanel: 'bg-[#101218] border-[#1e2430]',
  modalDivider: 'divide-[#1e2430]',
  toastResting: 'bg-[#121214]/[0.98] border-white/[0.09]',
  toastHover: 'bg-[#19191d] border-white/25 ring-1 ring-white/25',
  toastCapsule: 'bg-[#121214]/[0.96] border border-white/[0.09] divide-x divide-white/[0.08]',
  segmentedCapsule: 'inline-flex items-center rounded-[3px] border border-[#1e2430] bg-[#0c0d12] divide-x divide-[#1e2430] overflow-hidden',
  inlineSelect: 'px-1.5 py-1 text-[11px] font-medium bg-transparent text-zinc-200 border-0 focus:ring-0 focus:outline-none cursor-pointer',
  inlineOption: 'bg-[#101218] text-zinc-100',
} as const;

export interface NotificationSeverityVisual {
  readonly label: string;
  readonly badgeClass: string;
  readonly iconBoxClass: string;
  readonly barClass: string;
  readonly toastType: ToastType;
  readonly icon: ComponentType<{ className?: string; strokeWidth?: number; 'aria-hidden'?: boolean | 'true' | 'false' }>;
}

export const NOTIFICATION_SEVERITY_STYLES: Readonly<Record<NotificationSeverityType, NotificationSeverityVisual>> = {
  [NotificationSeverityType.Success]: {
    label: 'Success',
    badgeClass: 'bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-500/35',
    iconBoxClass: 'bg-emerald-500/[0.12] border-emerald-500/25 text-emerald-400',
    barClass: 'bg-emerald-400/85',
    toastType: 'success',
    icon: CheckCircle2,
  },
  [NotificationSeverityType.Info]: {
    label: 'Info',
    badgeClass: 'bg-sky-500/15 text-sky-700 dark:text-sky-300 border-sky-500/35',
    iconBoxClass: 'bg-sky-500/[0.12] border-sky-500/25 text-sky-400',
    barClass: 'bg-sky-400/85',
    toastType: 'info',
    icon: Info,
  },
  [NotificationSeverityType.Warning]: {
    label: 'Warning',
    badgeClass: 'bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/35',
    iconBoxClass: 'bg-amber-500/[0.12] border-amber-500/25 text-amber-400',
    barClass: 'bg-amber-400/85',
    toastType: 'warning',
    icon: AlertTriangle,
  },
  [NotificationSeverityType.Error]: {
    label: 'Error',
    badgeClass: 'bg-rose-500/15 text-rose-700 dark:text-rose-300 border-rose-500/35',
    iconBoxClass: 'bg-rose-500/[0.12] border-rose-500/25 text-rose-400',
    barClass: 'bg-rose-400/85',
    toastType: 'error',
    icon: XOctagon,
  },
  [NotificationSeverityType.Critical]: {
    label: 'Critical',
    badgeClass: 'bg-red-600/20 text-red-700 dark:text-red-300 border-red-500/45',
    iconBoxClass: 'bg-red-500/[0.15] border-red-500/35 ring-1 ring-red-500/30 text-red-400',
    barClass: 'bg-red-500',
    toastType: 'error',
    icon: XOctagon,
  },
  [NotificationSeverityType.None]: {
    label: 'Info',
    badgeClass: 'bg-zinc-500/15 text-zinc-700 dark:text-zinc-300 border-zinc-500/35',
    iconBoxClass: 'bg-white/[0.06] border-white/[0.10] text-zinc-300',
    barClass: 'bg-sky-400/85',
    toastType: 'info',
    icon: Info,
  },
};

export const NOTIFICATION_CATEGORY_META: Readonly<
  Record<NotificationCategoryType, { label: string; shortLabel: string; dbFile: string; badgeClass: string }>
> = {
  [NotificationCategoryType.AccountSwitch]: {
    label: 'Account Switch',
    shortLabel: 'Switch',
    dbFile: 'category-account-switch.db',
    badgeClass: 'bg-sky-500/15 text-sky-700 dark:text-sky-300 border-sky-500/35',
  },
  [NotificationCategoryType.LowCredit]: {
    label: 'Low Credit',
    shortLabel: 'Credit',
    dbFile: 'category-low-credit.db',
    badgeClass: 'bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/35',
  },
  [NotificationCategoryType.PromptQueue]: {
    label: 'Prompt Queue',
    shortLabel: 'Prompts',
    dbFile: 'category-prompt-queue.db',
    badgeClass: 'bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-500/35',
  },
  [NotificationCategoryType.IdleAlert]: {
    label: 'Idle Alert',
    shortLabel: 'Idle',
    dbFile: 'category-idle-alert.db',
    badgeClass: 'bg-orange-500/15 text-orange-700 dark:text-orange-300 border-orange-500/35',
  },
  [NotificationCategoryType.SystemUpdate]: {
    label: 'System Update',
    shortLabel: 'Update',
    dbFile: 'category-system-update.db',
    badgeClass: 'bg-indigo-500/15 text-indigo-700 dark:text-indigo-300 border-indigo-500/35',
  },
  [NotificationCategoryType.EmailConfig]: {
    label: 'Email Config',
    shortLabel: 'Email',
    dbFile: 'category-email-config.db',
    badgeClass: 'bg-cyan-500/15 text-cyan-700 dark:text-cyan-300 border-cyan-500/35',
  },
  [NotificationCategoryType.ErrorAlert]: {
    label: 'Error Alert',
    shortLabel: 'Errors',
    dbFile: 'category-error-alert.db',
    badgeClass: 'bg-rose-500/15 text-rose-700 dark:text-rose-300 border-rose-500/35',
  },
  [NotificationCategoryType.General]: {
    label: 'General',
    shortLabel: 'General',
    dbFile: 'category-general.db',
    badgeClass: 'bg-zinc-500/15 text-zinc-700 dark:text-zinc-300 border-zinc-500/35',
  },
};
```

---

## 7. Checklist

- [ ] Define CSS variables `--ui-canvas: #0c0d12`, `--ui-surface-1: #121214`, `--ui-surface-1-hover: #19191d`, `--ui-surface-2: #101218`, and `--ui-border-subtle: #1e2430`.
- [ ] Apply `bg-[#121214]/[0.98]` resting and `bg-[#19191d] border-white/25` hover surfaces to all floating toast cards.
- [ ] Implement all 5 severities (`Success`, `Info`, `Warning`, `Error`, `Critical`) plus `None` fallback without third-party `richColors`.
- [ ] Apply all 8 `NOTIFICATION_CATEGORY_META` badge classes across feed rows, filter chips, rule rows, and detail modals.
- [ ] Verify WCAG AA (`>= 4.5:1`) and AAA (`>= 7.0:1`) contrast in both dark and light host modes.
- [ ] Apply `bg-transparent border-0 focus:ring-0 focus:outline-none` on every `<select>` inside a segmented capsule.

---

## Acceptance Criteria

- **Given** a light-mode or dark-mode host application displaying a toast card, **When** rendered with `NOTIFICATION_SURFACE_TOKENS.toastResting` (`#121214/[0.98]`) and `text-zinc-50`/`text-zinc-200`, **Then** foreground-to-background contrast ratio exceeds `12:1` with zero white-on-light or dark-on-dark artifacts.
- **Given** an inline `<select>` inside `NotificationsToolbar` or `NotificationDetailModal`, **When** inspected via computed styles, **Then** background is `transparent`, border width is `0px`, and `<option>` items render on `#101218`.
