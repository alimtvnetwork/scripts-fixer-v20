# Spatial Breathing, Proximity & Typography Measure UX

> **/goal** Enforce mathematical negative space, Gestalt proximity, focal isolation, readable text measure, and zero-compression subtraction across every UI screen.
> **/learn** Additive contract beside `02`–`64`, complementing `45-ai-visual-whitespace-discipline.md` (AI images) for live DOM/CSS screens. Never delete earlier design rules, and never install external skill packs — use the native UX Breathing Audit in Section 5.

Rule companion: `../../.agents/rules/ui-ux-spatial-breathing-and-whitespace.md`.

---

## 1. The 5 Spatial Breathing & Readability Laws

| # | Law | Mathematical Invariant | Rationale & Anchor |
|---|---|---|---|
| `L1` | **30%–50% Breathing Space** | `0.30 <= EmptyArea / ViewportArea <= 0.50` | Empty space is where the eye starts; filling every pixel destroys scanability |
| `L2` | **Gestalt Proximity** | `gap_outer >= 2 * gap_inner` | Max Wertheimer (1923): items near each other read as one unit only when surrounding space is >= 2× internal space |
| `L3` | **Focal Dominance Room** | `gap_focal >= 2 * gap_standard` | The primary headline, hero, CTA, KPI, or active canvas commands attention via isolation |
| `L4` | **Optimal Reading Measure** | `45ch <= line_width <= 75ch` (ideal `65ch`) | Robert Bringhurst: narrow the prose column rather than stretching lines full-width |
| `L5` | **Subtract Before Squeezing** | `Remove/Demote(1) > Shrink(gap)` | Fewer items with generous room look richer and scan faster than everything crammed in |

---

## 2. CSS Custom Properties & Tailwind Ratio Ladder

```css
:root {
  --space-inner: 0.5rem;          /* 8px: intra-group element spacing */
  --space-outer: 1rem;            /* 16px: >= 2x --space-inner */
  --space-section: 2rem;          /* 32px: >= 2x --space-outer */
  --space-focal: 4rem;            /* 64px: >= 2x standard section gap */
  --measure-min: 45ch;            /* Bringhurst lower bound */
  --measure-ideal: 65ch;          /* Default prose column cap */
  --measure-max: 75ch;            /* Bringhurst hard ceiling */
}
```

| Intra-Group Gap (`gap_inner`) | Inter-Group Gap (`gap_outer >= 2×`) | Focal Element Gap (`gap_focal >= 2× standard`) | Typical Application |
|---|---|---|---|
| `4px` (`gap-1`) | `>= 8px` (`gap-2` / `mt-2`) | `>= 16px` (`my-4` / `p-4`) | Icon + label pairs, compact badge strips |
| `8px` (`gap-2`) | `>= 16px` (`gap-4` / `mt-4`) | `>= 32px` (`my-8` / `p-8`) | Form label-to-input (`4–6px`) vs field-to-field (`>= 16px`) |
| `12px` (`gap-3`) | `>= 24px` (`gap-6` / `mt-6`) | `>= 48px` (`my-12` / `p-12`) | Card internal rows vs adjacent cards |
| `16px` (`gap-4`) | `>= 32px` (`gap-8` / `mt-8`) | `>= 64px` (`my-16`) | Feature groups vs page sections |
| `24px` (`gap-6`) | `>= 48px` (`gap-12` / `mt-12`) | `>= 96px` (`my-24`) | Editorial sections vs hero / primary CTA |

Narrow Typography Rule (`L4`):
- Apply `max-w-[65ch]` (or `max-w-prose`) to descriptions, helper copy, empty-state explanations, modal body prose, and settings hints.
- Single-line monospace paths/CLI commands and tabular numeric table cells are exempt from the `45ch` minimum, while multi-line prose MUST never cross `75ch`.

---

## 3. Surface Breathing Budgets (Dense Desktop vs Editorial)

| Surface Category | Empty Space Target | Mandatory Enforcements |
|---|---|---|
| **Marketing / Landing / Onboarding / Empty States** | `40%–50%` | Narrow `65ch` intro column; focal hero/CTA `>= 2×` standard gap; max `1`/`2`/`4` peer cards |
| **Modals / Dialogs / Inspectors** | `35%–45%` | Generous modal padding (`p-6`), body prose `<= 65ch`, header/footer separation `>= 2×` field spacing |
| **Dense Tool Screens (Tables, Tree View, Composer)** | `30%–40%` | Preserved row breathing gutters, primary icon row + `More` overflow menu, uncrowded header/action rails |

---

## 4. Subtract-Before-Squeezing Decision Protocol (`L5`)

When a container overflows or feels visually crowded, execute this exact priority order instead of shrinking `gap` or `padding`:

1. **Demote Secondary Actions:** Keep high-frequency actions visible as compact icon buttons and move secondary actions into one `More` menu.
2. **Cut Redundant Copy:** Remove duplicate helper sentences, stacked subtitles, and repeated unit suffixes; cap any remaining prose at `max-w-[65ch]`.
3. **Cap Peer Card Counts:** Enforce `1`, `2`, or `4` peer cards (`3` only with `data-card-reason="decision-trio"`); replace fifth+ cards with a single remainder count or pagination.
4. **Collapse or Paginate:** Route overflow logs, tags, or secondary metrics behind an accordion, tab, or expandable drawer rather than crushing spacing tokens.

---

## 5. Pass / Fail Matrix & Built-In UX Breathing Audit

| Checkpoint | Pass | Fail |
|---|---|---|
| **Viewport Whitespace** | `30%–50%` open space (`>= 30%` dense UI, `40%–50%` landing/modals) | Zero open canvas; edge-to-edge card grids |
| **Proximity Ratio** | Clear `gap_outer >= 2 * gap_inner` visual grouping | Uniform `8px` spacing making unrelated blocks merge |
| **Focal Dominance** | Primary headline/CTA/hero isolated by `>= 2×` standard gap | Focal element visually equal to or tighter than neighbors |
| **Reading Measure** | Multi-line text inside `45ch–75ch` (`max-w-[65ch]`) | Full-width lines stretching past `75ch` |
| **Overflow Strategy** | Element removed or demoted to `More` before gap compression | Gutters reduced from `16px` to `4px` to squeeze extra controls |

### Pre-Delivery Native UX Breathing Audit (`/ux-audit` Replacement Checklist)

Never install external audit packs or plugins. Run these 6 deterministic checks directly on every new or edited screen:

- [ ] **Check 1 (Whitespace Floor):** Screen maintains `30%–50%` open breathing space without visual clutter.
- [ ] **Check 2 (Wertheimer `2×`):** Every group's outer spacing is at least double its inner element gap.
- [ ] **Check 3 (Focal `2×`):** Primary element (hero, headline, CTA, active stage) has at least double the standard screen gap.
- [ ] **Check 4 (Bringhurst `45–75ch`):** All multi-line prose stays inside `45ch–75ch` (`max-w-[65ch]`).
- [ ] **Check 5 (Zero-Compression):** Any tight layout subtracted/demoted an element instead of shrinking gaps.
- [ ] **Check 6 (Token Parity):** Colors, contrast (`>= 4.5:1`), `300ms` zero-transform hover, and `1`/`2`/`4` card counts comply with `02-spec/07-design-system/` (`46`–`59`).
