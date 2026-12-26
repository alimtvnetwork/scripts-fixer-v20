# Strictly Avoid

> **/goal** One ban list for the design rules from this conversation. A fail in the table is a fail.
> **/learn** The contracts stay in the files named below. This file does not replace them. If a row here and a sentence in that file disagree, that file wins. Do not delete files `02` through `58`.

Form hover stays in [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md) and [../../.ai-memory/avoid/05-form-hover-avoid.md](../../.ai-memory/avoid/05-form-hover-avoid.md). This file adds the rest.

---

## 1. What to read, in order

| Step | Read | Learn |
| :--- | :--- | :--- |
| 1 | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) | Parts A through F, one box at a time |
| 2 | [52-anti-slop-floor.md](./52-anti-slop-floor.md) | Page floor, and the named exceptions |
| 3 | [55-small-card-groups.md](./55-small-card-groups.md) | How many peer cards, and where the overflow goes |
| 4 | [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) | Chip, tension word, three-line headline, thin mind map |
| 5 | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) | Dark-glass contrast play |
| 6 | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) | One hover kind, quota bar, development-only logger |
| 7 | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) | `300ms` CSS3, no icon shift, glow cap |
| 8 | [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md) | Still form controls, dark ink on a pale field |
| 9 | [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md) | Two facts per row, one phrase, call pair, slider |
| 10 | [57-builder-record.md](./57-builder-record.md) | Click record beside file `36` |
| 11 | [65-spatial-breathing-proximity-and-whitespace-ux.md](./65-spatial-breathing-proximity-and-whitespace-ux.md) | `30%–50%` whitespace, `2×` proximity, `2×` focal room, `45–75ch` measure, subtract before squeezing |

---

## 2. How to present a card

| Pass | Fail |
| :--- | :--- |
| `data-card-count` is `1`, `2`, or `4` | Five or more peer cards in one group |
| Four facts are `data-card-layout="2x2"`, two cells in each row | A fact panel in one row of four, or a fifth fact |
| Count `3` also has `data-card-reason="decision-trio"` | A generic three-card grid with circular icons |
| Overflow is one remainder control with a count, or the next page | A fifth peer card, or a row of faded extras |
| A title plus one support line is a label pair | Treating that pair as another peer card |

File `55` still allows one row of four for a short action row. A fact panel does not use that option.

---

## 3. Neuromarketing and contrast

| Pass | Fail |
| :--- | :--- |
| A dark field uses light ink. A light field uses dark ink. | Dark ink on a dark field, or light ink on a light field |
| Chip fill `#ffda46`, chip ink `#181208` | White text on the chip, or bright-gold `#FFAE00` used as the chip |
| One tension word `#FF0000` on the file `51` headline | A random colored word on an ordinary headline |
| Mind-map border `1px solid #e2e8f0` | A thick saturated frame on every node |
| Dark field uses light ink (`#ffffff` or `#f4f4f5`) | `#16A34A` or `#166534` on a black headline |
| Pale field uses ink `#13201B` or `#181208` | Light green `#4ade80` as the phrase on a pale page |
| Black-page phrase is `#FFFFFF` or `#4ade80` | The darker green from the black reference headline |
| One phrase, two or three words | A second highlighted phrase in the same headline |
| Pale fills `#F0FDF4` and `#DCFCE7` use ink `#13201B` | White or pale text on those fills |
| Quota purples `#171025` and `#40285e` stay on the quota bar | Those purples on a navbar, button, toast, or card |
| `#facc15` is the dark left stripe. `#ffda46` is the chip. `#1af18d` is the last quota stop | Swapping those three hexes |

---

## 4. Hover and CSS3

| Pass | Fail |
| :--- | :--- |
| One `data-hover-kind`: `none`, `shade`, `edge-stripe`, or `invert` | Two hover kinds on one control |
| Color, border, opacity, or shadow over `300ms` | `transform` on hover or active for a button, input, label, card, fact cell, or slider arrow |
| Dark stripe is `3px` on the left, `#facc15` | A stripe that scales the card, or a purple-blue gradient stripe |
| Light stripe is `3px` on the right, `#1d4ed8`, used sometimes | That stripe on every card |
| Listed properties only: `background-color`, `border-color`, `color`, `opacity`, `box-shadow` | `transition: all`, or animating `width`, `height`, `top`, `left` |
| `:focus-visible` ring with no delay | A delayed focus ring |
| Reduced motion shows the content. Slider change is opacity only | A y-move on the slide, or a hidden slide when motion is reduced |
| Light-surface shadow blur at most `2px` | `0 10px 24px`, `0 18px 36px`, `--shadow-lift`, `--shadow-glow` `0 0 60px` |
| Call pair and form button stay still. Solid hover is `#166534` | Magnetic `0.22`, `.shine-sweep`, `active:translate-y-[1px]`, arrow `translate-x` |

---

## 5. Slider, builder, and names

| Pass | Fail |
| :--- | :--- |
| One quote, advance `7000ms`, pause on hover, focus, and builder mode | A second quote in the main pane, or `--shadow-lift` on the frame |
| Logo rail `38s`, pause on hover, tile radius `12px` | Copying the source tile radius `20px` |
| Builder record keeps `before`, `after`, `history`, `where`, and `source` | Dropping `before`, or inventing a source path |
| Sample copy is generic | A person name, clinic name, country claim, phone number, or quote from a reference screen |
| Files `02` through `58` stay | Deleting a spec sentence so a later file can "win" |
| Ideas from file `52` section 2 | Installing Hallmark, Impeccable, ECC, Ponytail, or a security-audit skill pack |

---

## 5b. Spatial breathing, proximity, and measure (`65-`)

| Pass | Fail |
| :--- | :--- |
| `30%–50%` open breathing space (`40%–50%` landing/modals, `>= 30%` dense UI) | Filling every pixel edge-to-edge with zero breathing channels |
| `gap_outer >= 2 * gap_inner` around every group (Wertheimer proximity) | Uniform `8px` spacing or outer gap smaller than inner gap |
| Primary hero/headline/CTA gap `>= 2 * standard` screen gap | Giving the primary element equal or tighter spacing than siblings |
| Multi-line prose narrowed to `45ch–75ch` (`max-w-[65ch]`) | Stretching prose lines full width past `75ch` |
| Remove or demote one overflowing element before shrinking gaps | Compressing `gap-4` to `gap-1` or `p-4` to `p-1` to cram items |

---

## 6. Cross-References

| Reference | Location |
| :--- | :--- |
| Step checklist | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
| Avoid gateway | [../../.ai-memory/strictly-avoid.md](../../.ai-memory/strictly-avoid.md) |
| Avoid checkpoint | [../../.ai-memory/avoid/06-design-system-avoid.md](../../.ai-memory/avoid/06-design-system-avoid.md) |
