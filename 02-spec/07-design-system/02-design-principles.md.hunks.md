# AI Merge Hunk Packet: `02-design-principles.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ ## 15. Additive Highlight, Mind Map, and Approved Yellow
+ Leave sections 1 through 14 in this file. They still apply. Also follow [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md). Do not delete a section because section 15 exists.
+ 1. Dark field, light ink. Light field, dark ink. Yellow chip `#ffda46` is a light field, so its ink is `#181208`.
+ 2. The highlight chip fill is flat `#ffda46`. Do not replace it with `#FFAE00` or a gold gradient.
+ 3. A mind map uses a `1px` neutral node border and a `2px` colored connector. A thick colored frame on every node is forbidden.
+ 4. Compact app glow, radius, and purple bans in files `46`–`50` stay in force on app chrome.
+ 5. Explain a process with the three-line headline and the mind map. Do not replace that structure with one harsh sentence.
+ ## 16. Additive Hover, Quota Bar, and Design Logger
+ Leave sections 1 through 15 in this file. Also follow [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) and execute [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md). Do not delete a section because section 16 exists.
+ 1. One control uses one hover kind: `none`, `shade`, `edge-stripe`, or `invert`.
+ 2. A dark instance card hover shows a `3px` `#facc15` left stripe and a slightly darker fill. It does not scale.
+ 3. A white card may darken to `#e8eef6`, gain a `3px` `#1d4ed8` right stripe, or invert to a dark fill with light ink. Not all three, and not on every card.
+ 4. The quota bar uses the stops in file `53`. `#1af18d` and the purple track stay on that bar only.
+ 5. The design logger mounts in development only.
+ ## 17. Additive Small Card Groups
+ Leave sections 1 through 16 in this file. Section 13 still bans a generic three-card grid with circular icons. Also follow [55-small-card-groups.md](./55-small-card-groups.md).
+ 1. A peer card group shows `1`, `2`, or `4` cards.
+ 2. `3` is a decision trio, marked `data-card-reason="decision-trio"`.
+ 3. `5` or more peer cards in one group fails. The overflow is one remainder control with a count, or the next page.
+ 4. The three choice cards, the three prices, and the mind map stay.
+ ## 18. Additive Form Hover — Strict Avoid
+ Leave sections 1 through 17 in this file. Also follow [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md).
+ 1. A form input uses radius `12px` or `16px`. A form button uses at most `12px`. A toolbar stays at `2px`–`4px`.
+ 2. Hover changes color over `300ms`. `transform` stays `none` on a button, an input, a label, and a choice card.
+ 3. The solid button hover fill is `#166534` with ink `#FFFFFF`. A pale field `#F0FDF4` or `#DCFCE7` uses ink `#13201B`.
+ 4. A wide hover glow and a light halo on a white card fail. The allowed shadow is `0 1px 2px rgba(19, 32, 27, 0.08)`.
+ ## 19. Additive Fact Panel, Call Pair, and Slider
+ Leave sections 1 through 18 in this file. Also follow [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md).
+ 1. A fact panel is four cells, two in each row. A fifth cell fails. A row of four fails for this panel.
+ 2. One headline may highlight one phrase. On a pale page that phrase is `#166534`. On a black page it is `#FFFFFF` or `#4ade80`. `#16A34A` on black fails.
+ 3. The call pair is one control: a white action, an OR disc, and a solid green action. Hover does not move it.
+ 4. The Awansoft slider shows one slide, advances every `7000ms`, and pauses on hover. Its arrows do not translate.
+ ## 20. Additive Strictly Avoid Index
+ Leave sections 1 through 19 in this file. The ban list is [59-strictly-avoid.md](./59-strictly-avoid.md). A fail in that table is a fail. The contracts stay in files `46` through `58`.
+ | Highlight, mind map, approved yellow | [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) |
+ | Hover, quota bar, design logger | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) |
+ | Weak-AI checklist | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
+ | Small card groups | [55-small-card-groups.md](./55-small-card-groups.md) |
+ | Form hover strict avoid | [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md) |
+ | Builder record | [57-builder-record.md](./57-builder-record.md) |
+ | Fact panel, call pair, slider | [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md) |
+ | Strictly avoid index | [59-strictly-avoid.md](./59-strictly-avoid.md) |
```
