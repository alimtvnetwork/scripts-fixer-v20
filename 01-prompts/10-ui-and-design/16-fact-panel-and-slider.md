# Fact Panel, Call Pair, and Awansoft Slider

> **Prompt version:** 1.0.0
> **Updated:** 2026-11-30
> **Trigger keywords:** `fact-panel`, `two-per-row`, `call-pair`, `awansoft-slider`, `headline-accent`

**/goal** Add the four-fact panel, the one-phrase highlight, the joined call pair, and the Awansoft slider to a page, then return a completion report.

**/learn** The name is Awansoft. Read `02-spec/07-design-system/58-fact-panel-call-pair-and-slider.md`. If this prompt and that file disagree, the file wins. Do not delete files `02` through `57`.

---

## 0. Hard ban

1. Do not copy a person name, a clinic name, a country claim, or a headline sentence from a reference screenshot.
2. Do not put `#16A34A` or `#166534` on a black field.
3. Do not translate a button, an arrow, or a fact cell on hover.
4. Do not copy Awansoft `--shadow-lift`, magnetic `0.22`, or `active:translate-y-[1px]`.
5. Do not make a fact panel a row of four, and do not add a fifth fact.
6. In the `gitmap` repo, write and fix specs and prompts only; do not invent a product screen inside `gitmap`, and do not edit external repositories unless explicitly instructed.

---

## 1. Tasks

| Id | Asked |
| :--- | :--- |
| `F1` | Leave files `02` through `57` in place. File `55` still allows one row of four for a short action row. |
| `F2` | Build the fact panel as `2×2`, panel `#0d0e12`, numbers `#ffffff`, kicker `#4ade80`. |
| `F3` | Highlight one phrase. On a pale page the phrase is `#166534` and the rest is `#13201B`. On black the phrase is `#FFFFFF` or `#4ade80`. |
| `F4` | Build the call pair: white action, OR disc `#0d0e12`, solid `#16A34A` that hovers to `#166534`. No movement. |
| `F5` | Build the Awansoft slider: one slide, advance `7000ms`, pause on hover, focus, and builder mode, counter `01 of NN`, frame radius `10px`. |
| `F6` | Keep Previous and Next still. Do not copy the source `translate-x` on the arrows. Reduced motion is opacity only. |
| `F7` | The logo rail runs `38s`, pauses on hover, and uses `12px` tiles. Reduced motion shows the real list in a scroller. |
| `F8` | Return section 2 with `Asked`, `Completed`, `Evidence`, and `Left` for `F1` through `F8`. |

---

## 2. Completion report — return this

Fill every block. `Completed` is `yes` or `no`. `Evidence` is a repo-relative path and the value verified. `Left` is any unimplemented or remaining part (leave empty when finished).

```text
Completion report
Repo:

TaskId: F1
Asked: Files 02 through 57 stay. File 55 still has the short row-of-four exception.
Completed:
Evidence:
Left:

TaskId: F2
Asked: Fact panel is 2x2 on #0d0e12 with white numbers and a #4ade80 kicker.
Completed:
Evidence:
Left:

TaskId: F3
Asked: One accent phrase. Pale page uses #166534. Black page uses #FFFFFF or #4ade80.
Completed:
Evidence:
Left:

TaskId: F4
Asked: Call pair is white, OR, and #16A34A to #166534, with no movement.
Completed:
Evidence:
Left:

TaskId: F5
Asked: Slider shows one slide, advances every 7000ms, pauses, and uses a 10px frame.
Completed:
Evidence:
Left:

TaskId: F6
Asked: Arrows do not translate. Reduced motion is opacity only.
Completed:
Evidence:
Left:

TaskId: F7
Asked: Logo rail is 38s, pauses on hover, and tiles are 12px.
Completed:
Evidence:
Left:

TaskId: F8
Asked: Return this report.
Completed:
Evidence:
Left:

Not checked:
```

---

## 3. How a reviewer verifies

1. A fact panel with five cells, or one row of four cells, fails `F2`.
2. `#16A34A` or `#166534` on a black headline fails `F3`.
3. A hover rule with `translate` on the call pair or the slider arrows fails `F4` or `F6`.
4. `Completed: yes` with an empty `Evidence` path fails that task.
