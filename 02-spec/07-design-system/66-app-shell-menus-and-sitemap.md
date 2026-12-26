# Card 66: App Shell, Mega Menu, Breadcrumbs & Sitemap

- **Tier:** Tier-2 Component Card (read [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) first)
- **Grounded In:** `cat-my` desktop shell & `antigravity-manager` navigation chrome

## 1. Shell Anatomy

| Region | Spec | Key Guard |
| :--- | :--- | :--- |
| **Titlebar (`36px`)** | Frameless desktop header (`bg-[var(--ds-surface)] border-b border-[var(--ds-border)]`) | Auto-hide option in immersive mode; drag region excludes controls |
| **Display Zoom** | Step presets `90% / 100% / 110% / 125%` persisted per user | Compensate floating HUD width so badges never clip |
| **Breadcrumbs** | Single-line `flex items-center gap-1.5 min-w-0` | `truncate` intermediate crumbs; `shrink-0` chevrons |
| **Sitemap Drawer (`420px`)** | Hierarchical route tree with instant keyboard filter | Esc closes; focus returns to trigger button |
| **Mega Menu (`900px`)** | 4-column grouped panel + `Ctrl+K` quick jump | Hover opens without jumping layout; zero scrollbars |
| **Bottom Status Bar (`32px`)** | Live connection dot, active profile, background queue count | `tabular-nums`, `shrink-0`, fixed slot width |

## 2. DO / DO NOT Contract

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Keep top-level nav to `5–7` items; group overflow into `More` / Mega Menu | Cram 12+ wrapped links into the header |
| Use `still-shade` (`300ms` bg/border/color, `transform: none`) on menu items | Add `hover:scale-*`, `hover:-translate-y-*`, or `.shine-sweep` |
| Pair every icon-only chrome button with `aria-label` + portal `<Tooltip>` | Rely on bare `title=` or mystery icons |
| Keep active-route state unmistakable via border + surface tint + dot | Signal active route via color alone |
| Anchor popovers at `z-[10000]` and portal tooltips at `z-[90000]` | Let dropdowns clip inside `overflow-hidden` shells |
