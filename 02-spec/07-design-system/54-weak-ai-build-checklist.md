# Weak-AI Build Checklist

> **/goal** Execute one step at a time. Do not skip a step because a later step feels more important.
> **/learn** Part A is the earlier plan. Part B is the hover, progress bar, and design logger. Part C is the small card group and the completion report. Part D is the form input, the label, and the ban on moving a button. Part E is the content-builder click record. Part F is the fact panel, the call pair, and the Awansoft slider. All six are in force. The ban list is [59-strictly-avoid.md](./59-strictly-avoid.md).

If a step's file is missing, stop and write that file before the next step. Do not delete a file to "simplify" the list.

---

## Part A — earlier plan

- [ ] **A1.** Leave files `02` through `51` in `02-spec/07-design-system/` as they are. Adding a cross-link is allowed. Deleting a sentence is not.
- [ ] **A2.** Leave error-manage files in place. Do not pick an envelope winner by deleting the other envelope.
- [ ] **A3.** Read [52-anti-slop-floor.md](./52-anti-slop-floor.md) section 1 before building a page. No `transition: all`. No animated `width` or `height`. Focus ring is instant. Reduced motion shows the final frame. No invented metric. No tracked small-cap eyebrow. No purple-blue gradient. No card inside a card. No emoji icon. First screen fits `1280×800`, near 80 words, one ask.
- [ ] **A4.** Apply the file `51` exception. The three-line highlight may use tension `#FF0000` and chip `#ffda46` with ink `#181208`. An ordinary headline does not get a random colored word.
- [ ] **A5.** Follow [13-smallest-complete-change.md](../02-coding-guidelines/06-ai-optimization/13-smallest-complete-change.md). Do not install Ponytail. Do not delete error handling, security, or accessibility to shorten a diff. Do not delete spec sentences.
- [ ] **A6.** A review verdict is `confirmed`, `needs_validation`, or `rejected`. Do not confirm your own finding. Do not copy attack steps.
- [ ] **A7.** A teaching figure uses one real object, one accent, and numbers from the same model. Do not import an isometric kit into app chrome.
- [ ] **A8.** Do not install Hallmark, Impeccable, ECC, Ponytail, or a security-audit skill pack. Take the ideas in file `52` section 2 only.

---

## Part B — hover, progress, logger

- [ ] **B1.** Read [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) before styling a hover.
- [ ] **B2.** Put `data-hover-kind` on the control. Closed set: `none`, `shade`, `edge-stripe`, `invert`. One kind only.
- [ ] **B3.** Dark instance card rest: fill `#0e1017`, border `#1e2432`, radius `4px`, stripe opacity `0`.
- [ ] **B4.** Dark instance card hover: fill `#131722`, border `#2e374d`, left stripe opacity `1`. Stripe is `3px`, `left: 1px`, inset `4px` top and bottom, radius pill, color `#facc15`, `300ms`.
- [ ] **B5.** Do not scale or translate the card. Shadow is the `1px` inset, the `1px` ring, and `0 2px 8px -2px`. Sky wash stays at or under `6%`.
- [ ] **B6.** Keep `#facc15` on the stripe and `#ffda46` on the file `51` chip. Do not swap them.
- [ ] **B7.** White choice card rest: fill `#ffffff`, title `#181208`, support `#475569`, radius `16px` on that card only. Three cards, title plus one line. Skip is a separate outline pill.
- [ ] **B8.** White `shade` hover: fill `#e8eef6`, ink stays `#181208`.
- [ ] **B9.** Light `edge-stripe`: `3px` on the right, color `#1d4ed8`, not a gradient, not purple, not wider than `3px`. Use it sometimes, not on every card.
- [ ] **B10.** `invert` hover: fill `#0e1017`, title `#f4f4f5`, support `#cbd5e1`. Use it on one decision card, not on every card.
- [ ] **B11.** Use the same hex and the same `300ms` in HTML, Flutter, and Rust.
- [ ] **B12.** Quota track is `10px` tall, `8px` nodes at `20/40/60/80` only. Fill stops: `#ef4444`, `#f97316`, `#eab308`, `#10b981`, `#1af18d`. `#1af18d` is the last stop of this bar only.
- [ ] **B13.** Dark quota track `#171025` and border `#40285e` stay on this bar only. Do not paint a navbar, button, toast, or card with those hexes. File `46` still bans them there.
- [ ] **B14.** Row opacity `0.85` to `1` in `200ms` is the quota bar only. Card hover stays `300ms`. Fill clip is `240ms`.

> **Clarification Note (Plan 580 — Master Precedence):** Per [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), ALL standard UI transitions (including buttons, cards, toasts, and accordions) use **`300ms cubic-bezier(0.4, 0, 0.2, 1)`** (`--ds-dur-ui`). Any legacy `150ms`/`200ms`/`1000ms` values apply only as explicit opt-in exceptions (`<= 100ms` press shade, `<= 150ms` dense table cell hover, or scoped quota bar).
- [ ] **B15.** Design logger runs only when `isDesignLoggerEnabled` is true in development. Production does not mount it.
- [ ] **B16.** A click writes `SourceFile`, `ComponentName`, `PointerKind`, `CssVar`, `PreviousValue`, `NextValue`, and `ChangeStack`. Hover does not write a record.
- [ ] **B17.** Do not copy the Avansoft studio default primary `#7c3aed`. Do not clone a guessed onsoft URL.
- [ ] **B18.** Do not copy a reference sentence, a person name, or a company name into the sample. Copy the structure.

---

## Part C — small card groups and the completion report

- [ ] **C1.** Leave files `02` through `54` in place. Principles section 13 still bans a generic three-card grid with circular icons.
- [ ] **C2.** Read [55-small-card-groups.md](./55-small-card-groups.md). A peer group shows `1`, `2`, or `4` cards. `3` requires `data-card-reason="decision-trio"`. Write `data-card-count` on the group.
- [ ] **C3.** Audit the repo you were asked to edit. List every peer group with `5` or more cards, with the file path and the count. In gitmap, if there is no product UI, write that and list the spec files you opened.
- [ ] **C4.** Change each failing group to `1`, `2`, or `4`, or to one decision trio. Record the before count and the after count. Overflow is one remainder control with a count, or the next page.
- [ ] **C5.** Leave the three choice cards, the three-price table in file `38`, and the file `51` mind map in place.
- [ ] **C6.** Dark stripe stays `#facc15`. Quota fill still ends at `#1af18d`. Chip stays `#ffda46`.
- [ ] **C7.** Do not add a dependency. Do not clone Onsoft. Do not wait on that clone.
- [ ] **C8.** Return the completion report in [13-small-card-groups-and-completion.md](../../01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md) section 4. Every task has `Asked`, `Completed`, `Evidence`, and `Left`. End with `Not checked`.

---

## Part D — form input, label, and the still button

- [ ] **D1.** Leave files `02` through `55` and the existing bullets in `.ai-memory/strictly-avoid.md` in place.
- [ ] **D2.** Read [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md). Quote one pass row and one fail row from section 3.
- [ ] **D3.** Input radius is `12px` or `16px`. Hover border is `#16A34A`, with one `3px` side in `#166534`. No inset glow. No translate.
- [ ] **D4.** Field label is `14px` ink `#13201B`. Stage chip is `12px`. Inactive ink `#6A7F75` becomes `#13201B` on hover and the chip stays put. Current chip is `#16A34A` / `#FFFFFF`.
- [ ] **D5.** Solid button rest `#16A34A` / `#FFFFFF`. Hover fill `#166534`. `transform: none`. Shadow blur on that button is at most `2px`.
- [ ] **D6.** A choice card does not use `translate3d(6px, 0, 0)` or `scale(1.05)`. Selected fill `#F0FDF4` keeps ink `#13201B`.
- [ ] **D7.** Do not copy Awansoft `--shadow-lift`, `--shadow-glow`, magnetic `strength: 0.22`, or `active:translate-y-[1px]`. The `12px` button radius is the only Awansoft number this form keeps.
- [ ] **D8.** Return the report in [14-input-hover-strict-avoid.md](../../01-prompts/10-ui-and-design/14-input-hover-strict-avoid.md) section 4.

---

## Part E — content builder record

- [ ] **E1.** Leave [36-website-content-builder-mode.md](./36-website-content-builder-mode.md) in place, including the `?builder=1` gate and the zip export.
- [ ] **E2.** Read [57-builder-record.md](./57-builder-record.md). `before` stays the original. `after` is current. `history` stores `at`, `from`, and `to`.
- [ ] **E3.** Locate the edit by `where`, then `source` (`file → key`), then the `context` line that starts with `→ `.
- [ ] **E4.** Apply `after` at that key. If `source` is missing, stop and say so.
- [ ] **E5.** Return the report in [15-builder-record.md](../../01-prompts/10-ui-and-design/15-builder-record.md).

---

## Part F — fact panel, call pair, and slider

- [ ] **F1.** Leave files `02` through `57` in place. File `55` still allows one row of four for a short action row.
- [ ] **F2.** Read [58-fact-panel-call-pair-and-slider.md](./58-fact-panel-call-pair-and-slider.md). A fact panel is `2×2` on `#0d0e12`. Numbers are `#ffffff`. The kicker is `#4ade80`.
- [ ] **F3.** One accent phrase. Pale page: `#166534` on `#13201B`. Black page: `#FFFFFF` or `#4ade80`. `#16A34A` on black fails.
- [ ] **F4.** Call pair: white action, OR disc `#0d0e12`, solid `#16A34A` hovering to `#166534`. No translate.
- [ ] **F5.** Awansoft slider: one slide, `7000ms`, pause on hover, focus, and builder mode, counter `01 of NN`, frame `10px`.
- [ ] **F6.** Slider arrows change color only. Reduced motion is opacity only.
- [ ] **F7.** Logo rail: `38s`, pause on hover, tile radius `12px`.
- [ ] **F8.** Return the report in [16-fact-panel-and-slider.md](../../01-prompts/10-ui-and-design/16-fact-panel-and-slider.md).

---

## Done when

1. Files `02` through `51` still contain their previous rules.
2. A dark instance card hover shows the `3px` `#facc15` left stripe and the darker fill, with no scale.
3. A white card uses one of `shade`, right-side `#1d4ed8` stripe, or `invert`.
4. The quota bar matches the stops and the `8px` nodes in file `53`.
5. A production build has no design-logger attribute.
6. The reply says what was not checked.
7. A peer card group shows `1`, `2`, or `4` cards, or one decision trio of `3`.
8. The completion report has one block for `C1` through `C8`, and each block has `Asked` and `Completed`.
9. A button, an input, a label, and a choice card keep `transform: none` on hover.
10. Pale fills `#F0FDF4` and `#DCFCE7` use ink `#13201B`. The solid button hover fill is `#166534` with ink `#FFFFFF`.
11. A content-builder record keeps `before`, `after`, `history`, `where`, and `source`. File `36` still has the gate and the zip.
12. A fact panel is `2×2`. A black headline does not use `#16A34A` for its accent phrase. The slider arrows do not translate.
13. A dark field uses light ink. A light field uses dark ink. Dark on dark fails. Light on light fails. File `59` is the ban list.
