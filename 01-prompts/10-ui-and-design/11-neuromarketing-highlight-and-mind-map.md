# Neuromarketing Highlight, Mind Map, and Contrast Pairing

> **Prompt version:** 1.0.0
> **Updated:** 2026-11-30
> **Trigger keywords:** `neuromarketing`, `highlight-headline`, `mind-map`, `mindmap`, `contrast-pairing`, `highlight-yellow`

**/goal** Add the highlight headline, the thin-border mind map, and the dark/light ink pair on top of the design system that already exists.

**/learn** You are following this for a weaker agent that will not infer a missing rule. If a rule is deleted, that agent will not remember it. Do not delete.

---

## 0. Hard ban — do not clean up the old specs

1. Do not delete, shorten, rewrite, or "simplify" any sentence in `02-spec/07-design-system/02-design-principles.md` through `50-ai-and-reviewer-design-checklist.md`.
2. Do not delete compact-app rules in `46`–`50` because this prompt adds a headline. Both stay.
3. Do not delete marketing rules in `11-button-system.md` or `33-mega-menu-components.md`.
4. Do not delete slide rules in `24-slide-presentation-system.md` or either `42-` file.
5. Do not delete error-management files under `02-spec/03-error-manage/`.
6. Adding a section, a token, or a cross-link is allowed. Removing a section is not.
7. If two files disagree, do not pick a winner by deleting the loser. Read the surface table in `02-spec/07-design-system/51-neuromarketing-highlight-and-mind-map.md` and follow the row for the surface you are building.
8. Do not invent a hex, a pixel size, or a company name. The values are in file `51`.
9. Do not paste a client sentence, a person name, or a company name from a reference screenshot into the spec or the UI sample. Copy the structure.
10. Do not clone a site by saving its built JavaScript into this repository. Clone only when the user gives a git URL, and clone it outside this repo.

---

## 1. Read these files, in this order

1. `02-spec/07-design-system/51-neuromarketing-highlight-and-mind-map.md`
2. `02-spec/07-design-system/02-design-principles.md` (keep section 14; it still applies)
3. `02-spec/07-design-system/46-contrast-play-notification-and-instance-bars.md`
4. `02-spec/07-design-system/47-css3-03s-motion-waterdrop-and-glow-restraint.md`
5. `02-spec/07-design-system/48-compact-buttons-border-radius-and-icon-grouping.md`
6. `02-spec/07-design-system/04-typography.md`
7. `02-spec/07-design-system/24-slide-presentation-system.md` when the work is a slide

---

## 2. Ink pairing — apply on every new surface

| If the field is | Then the text and icons are |
| :--- | :--- |
| Dark (`#0d0e12`, `#0c0d12`, `#101218`, `#121214`) | Light (`#f4f4f5` or `#ffffff`) |
| Light (`#ffffff`, `#f8fafc`) | Dark (`#181208`) |
| Yellow chip `#ffda46` | Dark `#181208` only |

Failure examples you must not ship:

- White word on `#ffda46`.
- `#181208` word on `#0d0e12`.
- A gold gradient inside the chip. The fill is flat `#ffda46`.
- Replacing the bright-gold theme accent `#FFAE00` with `#ffda46`. They are different tokens. Add `--ds-highlight-yellow`. Do not overwrite `--theme-accent`.

---

## 3. Highlight headline — build it like this

Use it for one sentence that must stick. Three lines. Live DOM text. One red tension word. One yellow decision word.

| Piece | Exact value |
| :--- | :--- |
| Canvas | `#0d0e12` |
| Font, these three lines only | `Plus Jakarta Sans`, weight `800` |
| Other surfaces | Ubuntu, Poppins, JetBrains Mono, unchanged |
| Line A lead | `96px`, white, block indent `160px` on a `1920×1080` canvas |
| Line A tail | `44px`, white, `16px` after the lead word |
| Line B | `94px`, `margin-top: 10px`, bridge word white, tension word `#FF0000` |
| Line C | `64px`, block indent `360px`, `margin-top: 10px` |
| Decision chip | fill `#ffda46`, ink `#181208`, padding `0.08em 0.18em`, radius `0.15em` |
| Chip edge | `0.025em solid #ffad01` |
| Corner ticks | four, `0.085em`, white, border `0.018em solid #ffad01` |
| Cursor mark | `#ffad01`, `0.32em`, bottom-right of the chip |
| Closing words | `rgba(255, 255, 255, 0.9)` |
| Plain-word shadow | `0 2px 8px rgba(0, 0, 0, 0.5)` |
| Reveal | one word at a time, blur `8px` to `0`, opacity `0` to `1`, `300ms` |
| Reduced motion | final frame at once |

Below a `1280px` canvas, keep the three lines and set the `160px` and `360px` indents to `0`.

Do not use the chip radius `0.15em` on a toolbar. Toolbars stay `rounded-[3px]` or `rounded-[4px]`.

Do not use the `22px` text shadow from the reference deck. Do not add a colored glow to the headline. Do not put a second border around the slide.

---

## 4. Mind map — build the thin one

Use a mind map to show how to do a task. Do not use a single harsh sentence instead of the map.

| Piece | Exact value |
| :--- | :--- |
| Canvas | `#0d0e12` |
| Node fill | `#f8fafc` |
| Node ink | `#181208` |
| Node border | `1px solid #e2e8f0` |
| Node radius | `4px` |
| Connector | `2px` in the branch color |
| Branch mark | `8px` dot, not a frame |
| Selected node | one node, `1px` outline in the branch color |

Branch colors, closed set: `#0284c7`, `#059669`, `#b45309`, `#e11d48`, `#dc2626`, `#0891b2`.

Do not draw a `2px` or thicker saturated border around every node. That pattern was rejected. A little border, with the color living in the connector and the dot, is the pattern to build.

One root. Branches may show a count. Children may show a duration. One selected node is the gap the reader should notice.

---

## 5. Neuromarketing sequence

Do these steps in order. Do not skip to a paragraph.

1. Three-line headline. Tension word red. Decision word in the yellow chip.
2. Mind map of the chunks.
3. Selected node on the missing chunk.
4. Reveal one chunk at a time over `300ms`.
5. Stop. Do not add a sentence that insults the reader or says the work is dead.

Search-visibility sample, structure only:

- Tension word `missing`. Chip word `map`.
- Branches `Crawl`, `Page`, `Intent` (selected), `Proof`, `Return`.

---

## 6. What you still enforce from the old files

Repeat these. They were not removed.

- Compact buttons: `h-6`, `h-7`, `h-8`. Radius `3px` or `4px`. No `rounded-full` toolbar.
- App motion: `300ms cubic-bezier(0.4, 0, 0.2, 1)`. No hover `translate-x`, no hover `padding-left`, no `hover:scale-110` on icons.
- Glow on app chrome: only a tree or instance row may use a rim of `8px` or less. No purple wash. No `#40285e`. No `#171025`.
- Badge salt: `0 1px 1px rgba(0, 0, 0, 0.35)`.
- Toasts: dark glass, no `richColors`.
- Slide quiz shadows in `42-slide-quiz-preview-chrome-and-default-shadows.md` stay on quiz slides.

---

## 7. Done when

- [ ] File `51` is still present and files `02` through `50` still contain their previous rules.
- [ ] `--ds-highlight-yellow` is `#ffda46` and the chip ink is `#181208`.
- [ ] The headline is three lines, one `#FF0000` word, one chip, live DOM text.
- [ ] The mind map uses `1px` node borders and a `2px` colored connector.
- [ ] No thick colored frame on every node.
- [ ] No white text on `#ffda46`.
- [ ] No client name, person name, or reference-deck sentence copied into the sample.
- [ ] Compact toolbar radius is still `2px`–`4px`.
- [ ] `prefers-reduced-motion` shows the final headline and the final map at once.

---

## 8. Probes (answer from file `51`, do not guess)

1. What is the chip fill? `#ffda46`.
2. What is the chip ink? `#181208`.
3. What is the tension color? `#FF0000`.
4. What node border is allowed? `1px solid #e2e8f0`.
5. What mind-map pattern is forbidden? A saturated border of `2px` or thicker on every node.
6. Which file still caps app-chrome glow? `47-css3-03s-motion-waterdrop-and-glow-restraint.md`.
7. Does this prompt delete file `46`? No.
