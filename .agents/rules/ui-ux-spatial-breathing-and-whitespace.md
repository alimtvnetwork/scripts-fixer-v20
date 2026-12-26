# Rule: UI/UX Spatial Breathing, Proximity & Typography Measure

Add these rules on top of existing design contracts in `02-spec/07-design-system/` (`02`–`64`). Never delete or weaken earlier design rules, and never install external skill packs — run the built-in UX Breathing Audit below directly before finishing any screen.

Full specification: `02-spec/07-design-system/65-spatial-breathing-proximity-and-whitespace-ux.md`.

## 1. The 5 Spatial Breathing & Readability Laws

1. **30%–50% Breathing Space Floor (Negative Space):** Leave `30%` to `50%` of every screen empty (`40%–50%` for landing pages, modals, onboarding, and empty states; `>= 30%` for dense desktop tool views such as tables, tree panels, toolbars, and orchestration chat). Empty space is where the eye starts; never fill every pixel.
2. **Gestalt Law of Proximity (`Outer >= 2 × Inner`):** Max Wertheimer (1923): things close together read as one group. Space **around** a group (`gap_outer`) MUST be at least **2×** the space **inside** it (`gap_inner`).
   - Form cadence: label-to-input `4px`–`6px`, field-to-field `>= 16px`, section-to-section `>= 32px`.
3. **Focal Dominance Room (`Focal >= 2 × Standard`):** Give the single most important element (primary hero/headline, key KPI, primary CTA, or active canvas/composer) at least **2×** the standard sibling gap used anywhere else on that screen.
4. **Optimal Reading Measure (`45ch–75ch`, Bringhurst):** Keep multi-line prose, descriptions, helper copy, and modal body lines between `45ch` and `75ch` (`--measure-min: 45ch`, `--measure-ideal: 65ch`, `--measure-max: 75ch`; Tailwind `max-w-prose` / `max-w-[65ch]`). Narrow the text column instead of stretching lines full-width.
   - Narrow exemption: single-line monospace paths/CLI commands and tabular numeric cells are exempt from the `45ch` floor, while multi-line prose MUST never exceed `75ch`.
5. **Subtract Before Squeezing (Zero-Compression Law):** When running out of room, **remove or demote one element** (move secondary buttons to a `More` menu, trim redundant helper text/badges, paginate/collapse) before shrinking gaps or padding.

## 2. Spacing & Proximity Ratio Ladder

| Inside Group (`gap_inner`) | Minimum Outside Group (`gap_outer >= 2×`) | Minimum Focal Room (`gap_focal >= 2× standard`) |
|---|---|---|
| `4px` (`gap-1`) | `>= 8px` (`gap-2` / `mt-2`) | `>= 16px` (`my-4` / `p-4`) |
| `8px` (`gap-2`) | `>= 16px` (`gap-4` / `mt-4`) | `>= 32px` (`my-8` / `p-8`) |
| `12px` (`gap-3`) | `>= 24px` (`gap-6` / `mt-6`) | `>= 48px` (`my-12` / `p-12`) |
| `16px` (`gap-4`) | `>= 32px` (`gap-8` / `mt-8`) | `>= 64px` (`my-16`) |
| `24px` (`gap-6`) | `>= 48px` (`gap-12` / `mt-12`) | `>= 96px` (`my-24`) |

## 3. Pass / Fail Gate

| Checkpoint | Pass | Fail |
|---|---|---|
| Negative space | `30%–50%` open canvas (`40%–50%` modals/landing; `>= 30%` dense UI) | Every pixel filled; cramped edges or zero gutters |
| Proximity ratio | `gap_outer >= 2 × gap_inner` around every group | Uniform `8px` gaps or outer spacing smaller than inner |
| Focal dominance | Hero/headline/CTA gap `>= 2 × standard` sibling gap | Primary element given equal or tighter room than siblings |
| Prose measure | Multi-line text constrained to `45ch–75ch` (`max-w-[65ch]`) | Full-width prose lines (`> 75ch`) or crushed narrow blurbs |
| Overflow handling | Remove or demote one element first | Shrinking `gap-4` to `gap-1` or `p-4` to `p-1` to cram items |

## 4. Built-In UX Breathing Audit (Pre-Delivery Checklist)

Run this 6-point self-audit natively before finishing any new or refactored UI screen:
- [ ] Does the screen leave `30%–50%` open breathing space?
- [ ] Does every visual group satisfy `gap_outer >= 2 × gap_inner`?
- [ ] Does the most important element have `>= 2×` the standard gap used elsewhere?
- [ ] Are all multi-line prose columns capped within `45ch–75ch`?
- [ ] Were overflowing secondary items removed/demoted instead of shrinking gutters?
- [ ] Do contrast, hover (`300ms`, zero `transform`), and card counts (`1`/`2`/`4`) pass `02-spec/07-design-system/59-strictly-avoid.md`?
