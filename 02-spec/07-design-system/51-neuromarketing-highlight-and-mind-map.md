# 51 — Neuromarketing Highlight, Contrast Pairing, and Mind Map

> **/goal** Add one highlight headline, one mind-map explanation pattern, and one ink-pairing rule on top of every existing design rule.
> **/learn** Do not delete, shorten, or replace any rule in `02-` through `50-`. A weaker agent will not infer a deleted rule. Leave the old sentence in its file.

**Version:** 1.0.0
**Updated:** 2026-11-30
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

This file is additive. Files `02-design-principles.md` through `50-ai-and-reviewer-design-checklist.md` remain in force. Compact app chrome still follows `46`–`50`. Marketing pages still follow `11-button-system.md` and `33-mega-menu-components.md`. Slide decks that are not this headline still follow `24-slide-presentation-system.md` and both `42-` files.

---

## 1. How a weaker agent must use this file

1. Read the older file that matches the surface, then read this file. Do both.
2. If this file and an older file name different surfaces, use the row in the surface table. Do not delete the other row from the older file.
3. If you believe a new rule makes an old rule unnecessary, you are wrong. Keep the old rule.
4. Copy the hex values below. Do not pick a nearby yellow, red, or gray.
5. Do not paste the reference deck's sentence, company name, or person names into a spec or a component. Copy the structure only.

| Surface | Follow these files | Also follow this file for |
| :--- | :--- | :--- |
| Compact app chrome, toasts, tree rows, toolbars | `46` `47` `48` `49` `50` | Ink pairing only. Do not put the headline chip on a toolbar. |
| Marketing pages and mega menus | `10` `11` `33` `41` | Ink pairing and mind map when the page explains a process. |
| Existing slide decks | `24` and both `42-` files | Leave their tokens in place. |
| Highlight headline and mind-map explanation | This file | The values in sections 3, 4, and 5. |

---

## 2. Ink pairing (do this on every surface)

The field decides the ink. Do not put a light word on a light field. Do not put a dark word on a dark field.

| Field | Field examples | Ink |
| :--- | :--- | :--- |
| Dark field | `#0d0e12`, `#0c0d12`, `#101218`, `#121214` | Light ink `#f4f4f5` or white |
| Light field | `#ffffff`, `#f8fafc`, `#ffda46` | Dark ink `#181208` |
| Yellow chip | `#ffda46` only | `#181208` only |

`#ffda46` is the approved highlight yellow for a dark canvas. RGB `255, 218, 70`. HSL `48 100% 64%`. It is a light field, so the word inside it is `#181208` (RGB `24, 18, 8`). White text on `#ffda46` is a failure.

The reference deck's theme accent is `#FFAE00`. That accent is not the chip fill. The reference chip also used a gold gradient (`rgb(255, 224, 102)` to `rgb(255, 204, 0)` to `rgb(230, 168, 0)`). Do not copy that gradient. The chip fill is flat `#ffda46`.

Compact app files still ban wide colored glow, purple chrome, and `rounded-full` toolbars. This section does not cancel those bans.

---

## 3. Highlight headline (presentation)

Use this when one sentence must stick. The sentence is three staggered lines of live DOM text. One tension word is red. One decision word sits in the yellow chip. The other words are light, because the canvas is dark.

Canvas: `#0d0e12`. Font for these three lines only: `Plus Jakarta Sans`, weight `800`. Every other surface keeps Ubuntu, Poppins, and JetBrains Mono from `04-typography.md`. Do not change those fonts.

| Piece | Size | Indent | Color |
| :--- | :--- | :--- | :--- |
| Line A, lead word | `96px` | block `margin-left: 160px` | `#ffffff` |
| Line A, quiet tail | `44px` | `margin-left: 16px` after the lead word | `#ffffff` |
| Line B, bridge word | `94px` | `margin-top: 10px` | `#ffffff` |
| Line B, tension word | `94px` | same line as the bridge word | `#FF0000` |
| Line C, decision chip | `64px` | block `margin-left: 360px`, `margin-top: 10px` | fill `#ffda46`, ink `#181208` |
| Line C, closing words | `64px` | same line as the chip | `rgba(255, 255, 255, 0.9)` |

Indents `160px` and `360px` apply on the `1920×1080` slide canvas from `24-slide-presentation-system.md`. Below a `1280px` canvas, keep the three lines and set both block indents to `0`.

Plain words use this dark separation shadow, and no colored glow: `0 2px 8px rgba(0, 0, 0, 0.5)`. The reference deck also used `0 8px 22px rgba(0, 0, 0, 0.55)`. Do not copy the `22px` blur onto app chrome, buttons, or tree rows. File `47` still caps those surfaces.

Chip geometry, copied from the reference and recolored:

- Padding `0.08em 0.18em`.
- Radius `0.15em`. This radius is for the chip only. Compact toolbars stay `2px`–`4px` from file `48`.
- Edge `0.025em solid #ffad01`.
- Four corner ticks, each `0.085em`, white fill, `0.018em` solid `#ffad01` border.
- One cursor mark at the bottom-right, fill `#ffad01`, size `0.32em`.
- Do not add a second border around the slide.

Reveal: each word goes from `filter: blur(8px)` and `opacity: 0` to `blur(0)` and `opacity: 1`, one word after the previous word, over `300ms` (`--ds-dur-ui` from file `47`). The reference duration was not measured, so use this house duration. Under `prefers-reduced-motion: reduce`, show the final frame at once.

```html
<h1 class="ds-highlight-headline">
  <span class="ds-highlight-line ds-highlight-line-a">
    <span class="ds-highlight-lead">Seeing</span>
    <span class="ds-highlight-tail">the gap</span>
  </span>
  <span class="ds-highlight-line ds-highlight-line-b">
    <span class="ds-highlight-bridge">the</span>
    <span class="ds-highlight-tension">missing</span>
  </span>
  <span class="ds-highlight-line ds-highlight-line-c">
    <span class="ds-highlight-chip"><span class="ds-highlight-chip-ink">map</span></span>
    <span class="ds-highlight-close">in one view?</span>
  </span>
</h1>
```

The words `Seeing`, `missing`, and `map` are a structure sample. Replace them with the message for the slide. Keep one red tension word and one yellow decision word.

---

## 4. Mind map (explanation, not decoration)

Use a mind map when the user must see how to do a thing. Do not replace the map with one threat sentence. A flat line such as "without this, the site is dead" is a failure. Show the chunks, and mark the missing chunk.

The first reference image, with a thick colored frame on every node, has too much border. Do not build that.

Build the second reference instead:

| Piece | Value |
| :--- | :--- |
| Canvas | `#0d0e12` |
| Node fill | `#f8fafc` (light field) |
| Node ink | `#181208` |
| Node border | `1px solid #e2e8f0` |
| Node radius | `4px` |
| Connector | `2px` stroke in that branch's color |
| Branch mark | `8px` dot in the branch color, on the node, not a frame |
| Selected node | the same fill, plus `1px` outline in the branch color |
| Count or duration | text inside the node, same dark ink |

Closed branch colors. Anything else does not exist for this map:

| Role | Hex |
| :--- | :--- |
| Info | `#0284c7` |
| Success | `#059669` |
| Warning | `#b45309` |
| Danger | `#e11d48` |
| Critical | `#dc2626` |
| Cyan | `#0891b2` |

Forbidden on a mind map:

- A border of `2px` or thicker in a saturated color around every node.
- A different heavy frame color on every node.
- White text on the light node fill.
- A colored glow behind the nodes.
- More than one selected node.

Allowed layout: one root, branches with a count, children with a duration such as `2h`, and one selected node. Collapsed branches show the count. Expanded branches show the children. The connector color stays with its branch.

---

## 5. Neuromarketing method

1. Name the gap with the three-line headline in section 3.
2. Show the way through with the mind map in section 4.
3. Highlight one missing node with the selected-node outline.
4. Reveal one chunk at a time, in the same `300ms` step as the headline.
5. Do not add a paragraph that restates the map in a harsher sentence.

Worked method, search visibility, without using a threat sentence:

- Headline tension word: `missing`. Decision chip: `map`.
- Map branches: `Crawl`, `Page`, `Intent` (selected), `Proof`, `Return`.
- The selected node is the gap. The other nodes are the path.

Do not print the words "your website is dead".

---

## 6. Tokens to add, not to swap over old tokens

```css
:root {
  --ds-highlight-yellow: #ffda46;
  --ds-highlight-ink: #181208;
  --ds-highlight-edge: #ffad01;
  --ds-tension-red: #ff0000;
  --ds-headline-canvas: #0d0e12;
  --ds-mindmap-node: #f8fafc;
  --ds-mindmap-node-border: #e2e8f0;
}
```

Do not change `--ds-accent-success`, `--theme-accent`, or the `46` surface tokens to these values. Add these tokens beside them.

---

## 7. Cross-References

| Reference | Location |
| :--- | :--- |
| Principles, section 14 stays in force | [02-design-principles.md](./02-design-principles.md) |
| Compact contrast, still in force | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) |
| Glow cap, still in force on app chrome | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Compact radius, still in force on toolbars | [48-compact-buttons-border-radius-and-icon-grouping.md](./48-compact-buttons-border-radius-and-icon-grouping.md) |
| AI instruction | [../../01-prompts/10-ui-and-design/11-neuromarketing-highlight-and-mind-map.md](../../01-prompts/10-ui-and-design/11-neuromarketing-highlight-and-mind-map.md) |
| Hover stripe is a different yellow (`#facc15`) | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) |
| Anti-slop floor, this chip is a named exception | [52-anti-slop-floor.md](./52-anti-slop-floor.md) |
