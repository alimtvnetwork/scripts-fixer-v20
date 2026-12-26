# Card 69: Glossy Buttons, Account Dropdowns, Tables, Modals & States

- **Tier:** Tier-2 Component Card (read [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) first)
- **Color Rule:** Neutral hover `dark:hover:bg-white/[0.08]` — **NO `#40285e` quota purple outside the quota bar**

## 1. Compact Account Dropdown & Instance Hover

| Component | Contract |
| :--- | :--- |
| **Account Dropdown Capsule** | Compact icon-compacted row with neutral hover (`dark:hover:bg-white/[0.08]`), max `6` vertical text rows |
| **Action Cluster** | 4-column icon grid + 2-column primary pair (`gap-1.5`, `rounded-[4px]`) |
| **Portal `<Tooltip>`** | 2-line portal tooltip (`z-[90000]`) for every icon-only action |
| **Instance Hover** | 3-layer zero-transform hover (border highlight + neutral surface tint + `3px` `--ds-stripe` left bar) |
| **Quota Bar (Scoped Exception)** | Track `#171025`, border `#40285E`, 5-quintile `clipPath` gradient (`#EF4444 -> #F97316 -> #EAB308 -> #10B981 -> #1AF18D`) |
| **Card Footer** | 2-tier `grid-cols-6` compact footer keeping sibling controls aligned |

## 2. Buttons, Tables, Drawers, Modals & Feedback States

- **`.ds-btn-glossy`:** Flat rest -> `300ms cubic-bezier(0.22,1,0.36,1)` `135deg` overlay `opacity: 0 -> 1` (`transform: none`). Max `1` solid `--ds-brand` CTA per panel.
- **Tables:** Sticky header, `tabular-nums` numeric columns, `px-3 py-2` compact rows, `6%–8%` inset row dividers, horizontal scroll wrapper with `min-w-0`.
- **Drawers & Modals:** `z-[50000]`, `p-6`, `rounded-[12px]`, backdrop dims background (`17.4:1 -> 2.5:1`), `Esc` closes, Cancel left / Primary right / Destructive separated in `--ds-danger`.
- **Empty / Loading / Error / Forms:**
  - Empty: concise 1-sentence reason + 1 verb+object CTA.
  - Loading: L->R `CLS = 0` skeleton or width-locked button spinner (`aria-busy="true"`).
  - Error: plain message + correlation ID + `Retry` / `Copy details`.
  - Forms: visible label above field, **`>= 3:1` input outline exception**, `focus-visible:ring` required on every interactive control.

## 3. DO / DO NOT Contract

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Use neutral `dark:hover:bg-white/[0.08]` on menus/capsules | Leak `#40285E` / `#171025` / `#1AF18D` outside the quota bar |
| Keep `.ds-btn-glossy` at `transform: none` | Use `hover:scale-*`, `active:scale-*`, or `.shine-sweep` |
| Explain why a button is disabled (tooltip/helper text) | Render silent unlabelled disabled controls |
