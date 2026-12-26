# Input Hover and the Strict Avoid List

> **/goal** Keep the apply-form field, the small label, and the solid green button. Stop the hover from moving anything or glowing light-on-light.
> **/learn** File `47` already bans an icon shift. This file names the button, the input, and the option card, and it names the classes that still move them.

Leave files `02` through `55` in place. Compact toolbars stay at `2px`–`4px` in file `48`. The numbers below are for a form field, a form button, and a choice card.

---

## 1. What the screen does well

Taken from the green-choice apply form. Copy the structure. Do not copy a company name, a phone number, or a job title.

| Piece | Value |
| :--- | :--- |
| Page | `#F4F8F5` |
| Card | `#FFFFFF`, side border `#E1EAE5` |
| One-sided accent | `border-top: 3px solid #16A34A` on the card (canonical per owner decision; screenshot takes precedence over WP exam source class). The other three sides stay `#E1EAE5`. |
| Question | One large line. One quiet support line under it. |
| Field label | `14px`, weight medium, ink `#13201B`. The optional note is `#6A7F75` in the same line. |
| Stage chip | `12px`. The current chip is fill `#16A34A`, ink `#FFFFFF`. The other chips are border `#E1EAE5`, ink `#6A7F75`. |
| Input radius | `16px` is the ceiling (`rounded-2xl` on the current fields). `12px` is the theme radius. An input never uses `20px`, `24px`, `28px`, or `9999px`. |
| Form button radius | `12px` ceiling. This matches Awansoft `--radius-button`. |
| Solid button | Fill `#16A34A`, ink `#FFFFFF`. |

> **Light-Contrast Update (Plan 580 — Master Precedence):** Solid **`#16A34A`** paired with `#FFFFFF` ink measures **`3.30:1`** (WCAG AA FAIL). Per [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), light-mode primary solid buttons MUST use **`#15803D`** (`5.02:1` PASS) with `#FFFFFF` ink (hover `#166534`). Dark-mode primary fill uses `#22C55E` with `#052E16` ink (`6.5:1`).
| Choice pair | Two cards. Selected border `#16A34A`, fill `#F0FDF4`, title ink `#13201B`. |
| Pale fills | `#F0FDF4` and `#DCFCE7` are light fields. Their ink is `#13201B`. |

A stage chip may be a pill. An input and a form button may not.

---

## 2. What hover may do

Duration `300ms`. Properties: `background-color`, `border-color`, `color`, `opacity`. `transform` stays `none` on hover and on active.

| Control | Hover |
| :--- | :--- |
| Input | Border `#16A34A`. One side gains `3px solid #166534` (top or right). Shadow is `0 1px 2px rgba(19, 32, 27, 0.08)`. Ink stays `#13201B`. |
| Inactive label or chip | Ink moves from `#6A7F75` to `#13201B`. The chip does not move. |
| Solid button | Fill darkens from `#16A34A` to `#166534`. Ink stays `#FFFFFF`. |
| Choice card | Border `#16A34A`. Fill stays `#F0FDF4` or goes one step to `#DCFCE7`. Title stays `#13201B`. |
| Right-edge alternative | A `3px` right bar in `#166534`, opacity `0` to `1`. No halo. Not inside the field. |

Pick one hover for each control. The right-edge bar and the darker `1px` shadow are the two allowed accents. A light green halo is not a third option.

---

## 3. Strictly avoid — fail any of these

| Checkpoint | Pass | Fail, measured in the current code |
| :--- | :--- | :--- |
| Button position | `transform: none` | `.apply-lift:hover` uses `translate3d(0, -2px, 0)` |
| Job card position | `transform: none` | `.apply-job-card:hover` uses `translate3d(0, -4px, 0)` |
| Option card position | `transform: none` | `.presentation-option-card:hover` uses `translate3d(6px, 0, 0)` |
| Badge size | no `scale` | `.option-badge` uses `scale(1.05)` on card hover |
| Outer glow on a light surface | blur `2px` at most, color `rgba(19, 32, 27, 0.12)` | `0 10px 24px -12px`, `0 10px 30px -4px`, `0 18px 36px -20px` |
| Light on light | pale fill `#F0FDF4` or `#DCFCE7` uses ink `#13201B` | white or pale text on those fills |
| Glow inside a field | no inset colored glow | an inset green or white glow under the typed text |
| Awansoft lift | do not copy | `--shadow-lift: 0 24px 60px -24px`, `--shadow-glow: 0 0 60px`, `active:translate-y-[1px]`, magnetic `strength: 0.22` |

A one-time entrance of a whole step is outside this table. Hover and active of a button, an input, a label, or a choice card do not translate, scale, or change `top`, `left`, or `margin`.

---

## 4. Copyable hover

```css
.ds-form-button {
  background: #16A34A;
  color: #FFFFFF;
  border-radius: 12px;
  transform: none;
  transition: background-color 300ms cubic-bezier(0.4, 0, 0.2, 1), color 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.ds-form-button:hover {
  background: #166534;
  color: #FFFFFF;
  transform: none;
}

.ds-form-input {
  border: 1px solid #E1EAE5;
  border-radius: 12px;
  color: #13201B;
  transform: none;
}

.ds-form-input:hover,
.ds-form-input:focus-visible {
  border-color: #16A34A;
  border-right-width: 3px;
  border-right-color: #166534;
  box-shadow: 0 1px 2px rgba(19, 32, 27, 0.08);
  transform: none;
}
```

---

## 5. Cross-References

| Reference | Location |
| :--- | :--- |
| Motion ban this file extends | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Compact radius, still in force on toolbars | [48-compact-buttons-border-radius-and-icon-grouping.md](./48-compact-buttons-border-radius-and-icon-grouping.md) |
| Strictly avoid index | [../../.ai-memory/strictly-avoid.md](../../.ai-memory/strictly-avoid.md) |
| Checklist Part D | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
| Instruction | [../../01-prompts/10-ui-and-design/14-input-hover-strict-avoid.md](../../01-prompts/10-ui-and-design/14-input-hover-strict-avoid.md) |
