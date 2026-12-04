# Small Card Groups, and the Completion Report

> **Prompt version:** 1.0.0
> **Updated:** 2026-11-30
> **Trigger keywords:** `card-count`, `small-card-group`, `completion-report`, `two-or-four`

**/goal** Improve the design system by keeping card groups small, then come back with a completion report that states what was asked and what was finished.

**/learn** Paste this file to another AI. That AI executes Part C in `02-spec/07-design-system/54-weak-ai-build-checklist.md` and returns the report in section 4. A reviewer checks the report against the files.

If this prompt and file `55` disagree on a count, file `55` wins. Then update this prompt so they match.

---

## 0. Hard ban

1. Do not delete or shorten a sentence in design-system files `02` through `54`.
2. Do not delete the generic three-card ban in principles section 13. A decision trio is a separate, named case.
3. Do not install a skill pack, and do not wait on an Onsoft clone. The clone was still unfinished when this instruction was written. Do not invent its URL.
4. Do not copy a person name, a brand name, or a sentence from a reference screenshot.
5. In the gitmap repo, edit specs and prompts. Do not invent a product screen inside gitmap. In a UI repo the user names, also fix the card groups in that repo.

---

## 1. Read first

1. `02-spec/07-design-system/55-small-card-groups.md`
2. `02-spec/07-design-system/54-weak-ai-build-checklist.md` Part C
3. `02-spec/07-design-system/53-hover-progress-and-design-logger.md`
4. `02-spec/07-design-system/02-design-principles.md` section 13, then sections 15 through 17

---

## 2. The card rule

A peer group shows `1`, `2`, or `4` cards. `3` is allowed only with `data-card-reason="decision-trio"`. `5` or more fails. Five columns fails.

Four cards default to `2×2`. The overflow is one quieter remainder control with a count, or the next page. Equal buttons and equal stat tiles inside one card use the same counts.

The ten equal status cards in five columns are the failure. Keep one featured card, show four status cards, and put the other six on the remainder control.

The three choice cards, the three prices, and the mind map stay.

---

## 3. Tasks

Execute these in order. Each task has an id. The report in section 4 repeats that id.

| Id | Asked |
| :--- | :--- |
| `C1` | Leave files `02` through `54` in place. Confirm principles section 13 still bans a generic three-card icon grid. |
| `C2` | Apply file `55`. New peer groups use `data-card-count` of `1`, `2`, `3`, or `4`. Count `3` also has `data-card-reason="decision-trio"`. |
| `C3` | Audit the repo you were told to edit. List every peer card group with `5` or more cards. Give the file path and the count. If the repo is gitmap and it has no product UI, write `No product UI in gitmap` and list the spec files you checked. |
| `C4` | Change each failing group to `1`, `2`, or `4`, or to a decision trio of `3`. Record the before count and the after count. |
| `C5` | Leave the three choice cards, the three-price table, and the mind map in place. |
| `C6` | Confirm the dark stripe is still `#facc15` and the quota bar still ends at `#1af18d`. Confirm the chip is still `#ffda46`. |
| `C7` | Do not add a dependency and do not clone Onsoft. |
| `C8` | Return section 4 in the chat, one block per task, plus the line `Not checked`. |

---

## 4. Completion report — return this

Copy this shape. Fill every block. `Completed` is `yes` or `no`. `Evidence` is a repo-relative path and the count, the hex, or the sentence you found. `Left` is the part of that task you did not finish. An empty `Left` means the task is finished.

```text
Completion report
Repo:

TaskId: C1
Asked: Leave files 02 through 54 in place. Confirm principles section 13 still bans a generic three-card icon grid.
Completed:
Evidence:
Left:

TaskId: C2
Asked: Apply file 55. Counts are 1, 2, 4, and a decision trio of 3.
Completed:
Evidence:
Left:

TaskId: C3
Asked: List every peer card group with 5 or more cards.
Completed:
Evidence:
Left:

TaskId: C4
Asked: Change each failing group and record before and after counts.
Completed:
Evidence:
Left:

TaskId: C5
Asked: Leave the three choice cards, the three-price table, and the mind map.
Completed:
Evidence:
Left:

TaskId: C6
Asked: Stripe #facc15, quota end #1af18d, chip #ffda46.
Completed:
Evidence:
Left:

TaskId: C7
Asked: No new dependency and no Onsoft clone.
Completed:
Evidence:
Left:

TaskId: C8
Asked: Return this report.
Completed:
Evidence:
Left:

Not checked:
```

---

## 5. How a reviewer verifies

1. `Completed: yes` with an empty `Evidence` fails that task.
2. A group that still shows `5` or more peer cards fails `C4`.
3. A missing principles section 13 fails `C1`.
4. A changed chip, stripe, or quota end-stop fails `C6`.
5. The reviewer does not take the report as proof until the evidence path still contains the claimed value.

---

## 6. Probes

1. What counts are allowed? `1`, `2`, `4`, and `3` only as a decision trio.
2. What does a group of ten status cards become? One featured card, four status cards, and a remainder count for the other six.
3. Does a generic three-card icon grid pass? No. Principles section 13 still bans it.
4. What must the AI return? The section 4 report, with `Asked` and `Completed` on every task.
