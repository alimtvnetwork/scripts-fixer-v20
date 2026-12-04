# Builder Record

> **Prompt version:** 1.0.0
> **Updated:** 2026-11-30
> **Trigger keywords:** `builder`, `builder-record`, `content-builder`, `breadcrumb`

**/goal** Apply a content-builder export from the record in file `57`, and come back with what was asked and what was finished.

**/learn** Read file `36` for the gate, the modes, and the zip. Read file `57` for the live record. If they disagree on a field name, file `57` wins for the record and file `36` wins for the zip. Do not delete either file.

---

## 0. Hard ban

1. Do not delete a sentence in files `02` through `56`.
2. Do not publish the draft to production. The export is applied by a developer or by this task.
3. Do not copy an email address, a client name, or a live site URL out of the Awansoft source.
4. Do not treat this as the color logger. Token clicks stay in file `53`.

---

## 1. Tasks

| Id | Asked |
| :--- | :--- |
| `E1` | Leave file `36` in place. Confirm it still has the `?builder=1` gate and the zip export. |
| `E2` | Use the live record. `before` stays the original. `after` is the current value. `history` is the stack of `at`, `from`, and `to`. |
| `E3` | Find the spot from `where`, then from `source` (`file → key`), then from the `context` line that starts with `→ `. |
| `E4` | Apply `after` at that source key. If `source` is missing, say so and do not invent a path. |
| `E5` | Return section 2 with `Asked`, `Completed`, `Evidence`, and `Left` for `E1` through `E5`. |

---

## 2. Completion report — return this

```text
Completion report
Repo:

TaskId: E1
Asked: File 36 still has the builder gate and the zip export.
Completed:
Evidence:
Left:

TaskId: E2
Asked: The record keeps before, after, and a history stack.
Completed:
Evidence:
Left:

TaskId: E3
Asked: The spot is where, then source, then the context line marked with an arrow.
Completed:
Evidence:
Left:

TaskId: E4
Asked: Apply after at the source key. Do not invent a path.
Completed:
Evidence:
Left:

TaskId: E5
Asked: Return this report.
Completed:
Evidence:
Left:

Not checked:
```
