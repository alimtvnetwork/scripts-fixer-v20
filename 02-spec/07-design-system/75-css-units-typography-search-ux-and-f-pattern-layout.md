# 75 — CSS Units, Typeface Pairing, Search Bar UX & F-Pattern Layout

> **Additive Tier-2 Card (`<= 180` lines):** Companion to [`00-universal-ai-contract.md`](00-universal-ai-contract.md) and [`04-typography.md`](04-typography.md). Keep design-system audits separate from code-quality audits; code audits should only spot-check unit/font misuse and link here for full UX rules.

**Version:** 1.0.0
**Updated:** 2026-12-23
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. CSS Units Decision Matrix (`rem`, `%`, `vw`, `em`, `px`)

Hardcoding `px` everywhere breaks responsive layouts and ignores user browser font-size settings. Choose each CSS unit strictly by what it measures:

| Unit | Scales Relative To | Use For | Avoid For |
| :--- | :--- | :--- | :--- |
| **`rem`** | Root `<html>` font size (does **not** compound when nested) | **Typography/text**, spacing, control heights, padding | Borders / `1px` hairlines |
| **`%`** | Parent container size | **Fluid layouts**, column widths, grids, responsive boxes | Typography |
| **`vw`** | Viewport width | **Full-screen / full-bleed sections** (pair with `clamp()` / `max-width` to prevent scrollbar overflow) | Body text or nested boxes |
| **`px`** | Fixed physical/CSS pixel (ignores zoom font prefs) | **Borders**, hairlines (`1px`), dividers, subtle shadow offsets (`<= 2px`), tiny stroke widths | Font sizes, fluid containers, multi-line spacing |
| **`em`** | Parent element font size (**compounds** when nested) | Inline icons/badges intentionally scaling with adjacent text | Nested containers, general layout, recursive lists |

### Why Nested `em` Breaks (Reference Math)
- Nest `1.5em` three levels deep from a `16px` root: `16 -> 24 -> 36 -> 54px` (unintended blow-up).
- Nest `1.5rem` three levels deep from a `16px` root: `24 -> 24 -> 24px` (always predictable).
- When a user increases their browser font size, `rem` grows linearly with accessibility preferences while `px` ignores the user.

> **One-Line Rule:** **`rem` for text & scaling spacing · `%` for layouts · `vw` for full-screen sections · `px` for borders.**

---

## 2. Typeface Pairing Matrix (House Default + Optional Alternatives)

Cheap-looking interfaces usually suffer from weak typeface choice, not colors.

### House Default Stack (Preferred Across Our Projects)

| Role | Default Font | Fallbacks | Usage |
| :--- | :--- | :--- | :--- |
| **Headers / Headings** | **`Ubuntu`** | `sans-serif` | H1–H6, page titles, section headers, navigation titles |
| **Body (Default)** | **`Poppins`** | `sans-serif` | Paragraphs, UI copy, tables, labels, forms, buttons |
| **Coding / Monospace** | **`Ubuntu Mono`** | `JetBrains Mono, ui-monospace, monospace` | Inline code, code blocks, CLI output, paths, logs, IDs |

### Optional Alternative Pairings (Only When a Specific Product Requests a Different Style)

| Typeface | Visual Character | Best For | Decision Guidance |
| :--- | :--- | :--- | :--- |
| **`Inter`** | Neutral, crisp, high-legibility UI grotesque | Generic SaaS, dense dashboards | Use only if opting out of `Poppins` |
| **`Geist`** *(often dictated as "Gist")* | Clean, technical, geometric precision | Dev-focused external products | Use only if opting out of `Ubuntu`/`Poppins` |
| **`Instrument Serif`** | Elegant, editorial serif contrast | Editorial headlines, hero display titles, essays | Pair strictly for headings/display with neutral body |
| **`Space Grotesk`** | Modern, distinctive character | Brand-forward marketing headers | Use when brand differentiation matters; keep body neutral |

- Always define a fallback stack and set `font-display: swap`.
- Never mix 3+ display/body families in one product view (`Ubuntu` + `Poppins` + `Ubuntu Mono` counts as our single canonical system).
- Canonical size hierarchy remains in [`04-typography.md`](04-typography.md).

---

## 3. Search Bar UX — 5-Fix Canonical Pattern

Companion to focused search sheets in [`73-linear-density-iconography-and-ux-laws.md`](73-linear-density-iconography-and-ux-laws.md) and form hover rules in [`56-input-hover-and-strict-avoid.md`](56-input-hover-and-strict-avoid.md) (`transform: none`, shadow blur `<= 2px`).

| # | Fix | Concrete Implementation Rule | Anti-Pattern (Reject) |
| :-: | :--- | :--- | :--- |
| **1** | **Left-Inside Magnifier** | Place the search/magnifier icon **inside the field on the left** (users recognize shape before reading words). | Missing icon, icon on the far right, or floating outside the input |
| **2** | **Entity-Specific Placeholder** | List **what can be searched** (e.g., `Search invoices, people, files`). | Bare `Search` or `Type here...` |
| **3** | **Global Shortcut Badge** | Render shortcut hint on the **right inside the field** (`⌘K` / `Ctrl+K` or `/`). Must focus search from anywhere on the page (ignoring when already typing in an editable input/textarea/contentEditable). | Unlabeled shortcut or shortcut that only works inside one section |
| **4** | **Debounced Live Results + Highlight** | Show results **as you type** after a **`150–200ms` debounce** (default **`180ms`**). Highlight the exact matched characters inside each result row. | Searching on Enter-only, un-debounced per-keystroke API storms, or unhighlighted matches |
| **5** | **Contextual Clear + 2-Stage `Esc`** | Show a **clear (`×`) button** only when the query is non-empty. **`Esc` #1** clears the query; **`Esc` #2** closes the results panel (or blurs if empty). | Always-visible disabled clear icon, or single `Esc` discarding panel while user wanted to edit query |

```text
[ Q  Search invoices, people, files         [×] [⌘K] ]
  └─ left, inside     └─ entity examples    │    └─ right, global key
                                            └─ shown only when text exists
```

---

## 4. F-Pattern Scanning & Layout Hierarchy (Nielsen 2006 / 2010)

Users do not read screens word-by-word — Jakob Nielsen's eye-tracking studies show:
- **2006 (232 users):** Users scan in an **F-pattern** — 2 horizontal sweeps across the top (the second sweep is already shorter than the first), then 1 vertical sweep down the left edge.
- **2010:** Users spent **~69% of viewing time on the left half** of the page.

### Layout & Copywriting Rules
1. **Key message in the first 2 lines:** Place the primary value proposition, summary, or decision outcome inside the first two visible lines at the top.
2. **Front-load the first 2 words:** Start every heading, section label, and result/list item title with its **2 most informative action/noun words** (lower down, only the left edge is scanned):
   - `Reset password` in Settings
   - `Export data` as a CSV file
   - `Invite teammates` by email
   - `Change plan` any time
   - `Delete a project` for good
3. **Left = Primary, Right = Secondary:** Place core actions, headings, and critical data along the left axis; keep secondary metadata, hints, or supplementary panels on the right.
4. **Break the F every 3–4 paragraphs:** Insert a clear subheading, compact visual, callout, or structured table every **3–4 paragraphs** to restart a horizontal sweep.

---

## 5. Binary AI Pre-Completion Gate Checklist

- [ ] Text, spacing, and controls use **`rem`** (not hardcoded `px`).
- [ ] Fluid layouts and containers use **`%`**; full-screen sections use **`vw`** safely (no horizontal overflow).
- [ ] **`px`** is restricted to borders, hairlines, dividers, and subtle `<= 2px` shadow offsets.
- [ ] No unintended nested **`em`** compounding (`1.5em` nested 3×).
- [ ] Typeface follows our house default (**`Ubuntu`** headers · **`Poppins`** body · **`Ubuntu Mono`** code/monospace) with fallback stack, or explicitly approved product alternative (`Inter` / `Geist` / `Instrument Serif` / `Space Grotesk`).
- [ ] Search bar includes: (1) left-inside magnifier, (2) entity-specific placeholder, (3) right-side global `⌘K`/`/` shortcut badge, (4) `150–200ms` debounced live results with matched-character highlight, (5) conditional clear button + 2-stage `Esc` (clear first, close second).
- [ ] Primary key message sits inside the **first 2 lines**.
- [ ] Headings and list titles front-load their **2 most informative words**.
- [ ] Primary content lives on the **left** (`~69%` zone); secondary content sits on the **right**.
- [ ] Long prose breaks every **3–4 paragraphs** with a heading or visual.
- [ ] Existing design rules in `02-` through `74-` remain untouched (additive card only).
