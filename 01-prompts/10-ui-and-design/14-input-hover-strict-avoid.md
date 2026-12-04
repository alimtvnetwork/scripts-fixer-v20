# Form Input, Label, and Button Hover — Strict Avoid

> **Prompt version:** 1.0.0
> **Updated:** 2026-11-30
> **Trigger keywords:** `strictly-avoid`, `input-hover`, `apply-lift`, `no-move`, `light-on-light`

**/goal** Teach a blind agent the form hover that is allowed, and the hover that fails, then make that agent return a completion report.

**/learn** The source is `02-spec/07-design-system/56-input-hover-and-strict-avoid.md`. If this prompt and that file disagree, the file wins.

---

## 0. Hard ban

1. Do not delete a sentence in design-system files `02` through `55`, or in `.ai-memory/strictly-avoid.md`.
2. Do not install a package. Awansoft is already at `src` inside its own repo. Read it. Do not clone it again.
3. In gitmap, edit the spec and the avoid list. Do not invent a form screen in gitmap.
4. In the WP exam repo, the classes to fix are `.apply-lift`, `.apply-job-card`, and `.presentation-option-card`. Remove the hover translate and the wide shadow. Keep the field, the label, and the solid green button.
5. Do not copy a person name, a phone number, or a company name from the form.

---

## 1. Read first

1. `02-spec/07-design-system/56-input-hover-and-strict-avoid.md`
2. `02-spec/07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md`
3. `02-spec/07-design-system/54-weak-ai-build-checklist.md` Part D
4. `.ai-memory/avoid/05-form-hover-avoid.md`

---

## 2. Pass and fail

Pass:

- Input radius is `12px` or `16px`. Button radius is `12px` or less. Neither is a pill.
- Hover changes color only, over `300ms`. `transform` is `none`.
- Solid button hover fill is `#166534` with ink `#FFFFFF`.
- Pale fill `#F0FDF4` or `#DCFCE7` uses ink `#13201B`.
- A label hover goes from `#6A7F75` to `#13201B` and stays in place.
- The card's green accent is a `3px` top border `#16A34A`, or the input's accent is a `3px` right border `#166534`.

Fail:

- `translate3d(0, -2px, 0)`, `translate3d(0, -4px, 0)`, or `translate3d(6px, 0, 0)` on hover.
- `scale(1.05)` on a badge.
- A shadow whose blur is larger than `2px` on a button or an input. The known failures are `0 10px 24px -12px`, `0 10px 30px -4px`, `0 18px 36px -20px`, and `0 24px 60px -24px`.
- A light halo, or a glow drawn inside the text field.
- White or pale text on `#F0FDF4` or `#DCFCE7`.
- Magnetic movement and `active:translate-y-[1px]`.

---

## 3. Tasks

| Id | Asked |
| :--- | :--- |
| `D1` | Leave files `02` through `55` and the existing strictly-avoid bullets in place. |
| `D2` | Apply file `56`. Quote one pass row and one fail row in the report. |
| `D3` | Set input radius at `12px` or `16px`, with hover border `#16A34A`, a `3px` side `#166534`, and no inset glow. |
| `D4` | Keep the field label at `14px` and the stage chip at `12px`. Hover ink becomes `#13201B`. The chip does not move. |
| `D5` | Solid button rest `#16A34A` / `#FFFFFF`. Hover fill `#166534`. `transform: none`. No shadow blur over `2px`. |
| `D6` | Choice card does not slide and does not scale. Selected ink stays `#13201B` on `#F0FDF4`. |
| `D7` | Do not copy Awansoft `--shadow-lift`, `--shadow-glow`, magnetic `0.22`, or `active:translate-y-[1px]`. |
| `D8` | Return section 4. Every task has `Asked`, `Completed`, `Evidence`, and `Left`. |

---

## 4. Completion report — return this

```text
Completion report
Repo:

TaskId: D1
Asked: Leave files 02 through 55 and the existing avoid bullets in place.
Completed:
Evidence:
Left:

TaskId: D2
Asked: Apply file 56 and quote one pass row and one fail row.
Completed:
Evidence:
Left:

TaskId: D3
Asked: Input radius 12px or 16px, hover border #16A34A, 3px side #166534, no inset glow.
Completed:
Evidence:
Left:

TaskId: D4
Asked: Field label 14px, stage chip 12px, hover ink #13201B, no movement.
Completed:
Evidence:
Left:

TaskId: D5
Asked: Button #16A34A to #166534, white ink, transform none, shadow blur at most 2px.
Completed:
Evidence:
Left:

TaskId: D6
Asked: Choice card does not slide or scale. Ink #13201B on #F0FDF4.
Completed:
Evidence:
Left:

TaskId: D7
Asked: Do not copy the Awansoft lift shadow, 60px glow, magnetic move, or active translate.
Completed:
Evidence:
Left:

TaskId: D8
Asked: Return this report.
Completed:
Evidence:
Left:

Not checked:
```

---

## 5. How a reviewer verifies

1. `Completed: yes` with empty `Evidence` fails that task.
2. A hover rule that still contains `translate3d` or `scale(1.05)` fails `D5` or `D6`.
3. Ink `#FFFFFF` on `#F0FDF4` or `#DCFCE7` fails `D6`.
4. A deleted sentence in file `47` fails `D1`.
5. The reviewer opens the evidence path and checks the value. The report alone is not proof.
