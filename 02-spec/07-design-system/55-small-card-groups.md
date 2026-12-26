# Small Card Groups

> **/goal** Show the brain a small set of peer cards. Two or four is the normal set. Three is allowed only for one decision. More than four is a failure.
> **/learn** This file sits beside files `02` through `54`. Section 13 of the principles file still bans a generic three-card grid with circular icons.

A peer card is a card with the same job as its siblings: ten status cards, four plan cards, three choices. A title plus one support line inside a card is a label pair, not a peer group.

---

## 1. Closed set

Write the count on the group: `data-card-count="4"`.

| Count | When |
| :--- | :--- |
| `1` | One featured card. The live item above a grid is this card. |
| `2` | The normal pair. One row of two, or a stack of two. |
| `4` | The normal set of four. Default layout is `2×2`. One row of four is allowed when each card stays readable at `1280` width. |
| `3` | One decision trio only. The group also has `data-card-reason="decision-trio"`. One row of three. |

`5` or more visible peer cards in one group fails. Five columns fails. Two rows of five fails.

A fact panel is always `2×2`. That panel is specified in [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md). It does not use the one-row-of-four option above.

The same counts apply to equal-weight items inside one card: equal actions, equal stat tiles. A label pair stays a title plus one line.

HTML, Flutter, and Rust use the same counts.

---

## 2. When the data has more than four

Show `2` or `4` peer cards. The rest is one remainder control, or the next page.

The remainder control carries a count, such as `6 more`. It is quieter than the cards. It is not a fifth peer card. Do not draw the hidden cards as faded extras. Do not shrink the cards so that ten fit.

---

## 3. Failure to copy as a structure

A dark operations screen showed one featured live card, then ten equal status cards in five columns and two rows. The ten-card grid fails. Keep the one featured card. Show four status cards in a `2×2`. Put the other six behind the remainder count.

Do not copy names, scores, or sentences from that screen.

---

## 4. What stays as it already is

| Surface | Rule |
| :--- | :--- |
| Principles section 13 | A generic three-card grid with circular icons and one-line blurbs still fails. |
| Three website choice cards | Allowed decision trio. Title plus one support line. No circular icon. |
| File `38` three prices | Allowed decision trio. |
| File `51` mind map | A diagram, not a card group. The branch count stays. |
| Sidebar and data table | A list or a table, not a card group. |
| Quota bar | Not a card group. |

---

## 5. Cross-References

| Reference | Location |
| :--- | :--- |
| Generic three-card ban, still in force | [02-design-principles.md](./02-design-principles.md) |
| Three choice cards | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) |
| Checklist Part C | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
| Runnable instruction and completion report | [../../01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md](../../01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md) |
