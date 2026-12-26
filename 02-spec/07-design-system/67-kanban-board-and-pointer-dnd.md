# Card 67: Kanban Board & Pointer Drag-and-Drop

- **Tier:** Tier-2 Component Card (read [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) first)
- **Layout Opt-Out Note:** `5`-column Kanban lanes require `/* ds-allow-5col: table-or-kanban */`

## 1. Board Geometry & Visual Language

| Element | Contract |
| :--- | :--- |
| **Lane Grid** | `3`, `4`, or `5` equal lanes (`grid gap-3 min-w-0`), scrollable horizontally below breakpoint |
| **Lane Header** | `1px` top semantic hairline, lane title, `tabular-nums` count pill, `+` quick-add icon button |
| **Card Surface** | `bg-[var(--ds-surface)] border border-[var(--ds-border)] rounded-[12px] p-3.5` |
| **Action Capsules** | Grouped compact `h-7` icon capsules (`shrink-0`) with portal `<Tooltip>` |
| **Drag Support** | Dual HTML5 + Pointer DnD for touch, mouse, and webview reliability |
| **Drop Affordance** | Dashed-gold ghost placeholder (`--ds-warn`) + `3px` insertion beam between cards |
| **Delete Drop Zone** | Bottom-docked destructive drop target visible only while dragging (`--ds-danger`) |
| **Keyboard Reorder** | `Space` / `Enter` grabs card; arrow keys move lane/slot; `Esc` cancels with announcement |

## 2. DO / DO NOT Contract

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Use `transform: scale(1.05)` strictly during **active drag** only | Scale cards on routine mouse hover |
| Reserve fixed heights for lane counts & badges so columns never jump | Let empty lanes collapse to `0px` (kills drop target) |
| Confirm delete drop or offer immediate Undo toast (`8s`) | Permanently destroy cards silently on accidental drop |
| Announce drag/drop state via `aria-live="polite"` | Build mouse-only DnD with no keyboard alternative |
