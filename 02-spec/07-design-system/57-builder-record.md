# Builder Record for an AI

> **/goal** Tell a weaker agent how one click in the content builder becomes a change it can apply.
> **/learn** File `36` is the builder. This file is the live record that file adds on top. Do not delete file `36`.

The builder is a review overlay. A person clicks a heading, a picture, a menu link, an icon, or a card group on the real page. The page stores the change. Production keeps rendering the source. A developer, or an AI, applies the export later.

The color logger in file `53` is a different tool. That one records a token and a hex. This one records copy, media, and order.

---

## 1. What one click stores

`recordChange` writes one record per element id.

| Field | Meaning |
| :--- | :--- |
| `type` | `text`, `image`, `menu`, `icon`, or `order` |
| `before` | The value the first time this id was edited. Later edits do not replace it. |
| `after` | The value on the page now. |
| `history` | The stack. Each step is `at`, `from`, and `to`. |
| `section` | The section name, from the nearest heading, header, or footer. |
| `where` | The breadcrumb, for example `Hero › Item 2: Proof › Heading (h3)`. |
| `context` | The section as plain lines. The edited line starts with `→ `. |
| `source` | `src/content/home.ts → home.hero.title` when the text matched a content file. |
| `origin` | The plain text the element had when it was first tagged. |
| `size` | Font-size multiplier. `1` means untouched. |
| `accent` | The word painted with the brand gradient, when the person changed that. |

Menu records live in `store.menu`. Every other record lives in `store.pages[path][id]`. The store `version` is `2`.

The first history step uses the original as `from`. The next step uses the previous `after` as `from`. `before` stays the original for the whole stack.

---

## 2. How the page knows what was clicked

The builder waits until the DOM is quiet, then tags elements.

| Attribute | Value |
| :--- | :--- |
| `data-builder-id` | The content key, or a stable id from the page and the text. |
| `data-builder-type` | `text`, `image`, `menu`, or `icon`. A reorder writes type `order`. |
| `data-bm-section-name` | The section label. |
| `data-bm-source` | The file and the key, joined with `→`. |
| `data-bm-origin` | The text at first tag. |

Text matches a content file by the rendered sentence. The index flattens `src/content/*.ts` to a depth of `6`. The same sentence maps to one file and one key.

A click on the builder's own panel is ignored. Those nodes carry `data-bm-root`. Nodes marked `data-bm-ignore` are ignored too.

Modes are `text`, `images`, `menu`, and `layout`. Text starts on a double-click. Images, menu, and layout start on a single click. The Off switch is a separate on/off flag. It hides the chrome and leaves the draft on the page. File `36` already lists these modes. Its older ledger used the type name `layout`. The live type name for a reorder is `order`.

---

## 3. What an AI does with the export

1. Read `where` to find the spot.
2. Read `source` and open that file at that key.
3. Read `context` and find the line that starts with `→ `.
4. Replace that source value with `after`.
5. Read `history` only when the path of the edit matters. The page should end on `after`, not on an earlier step.
6. Leave `before` in the report so a reviewer can see the original.

If `source` is missing, use `where`, `section`, and `origin`. Do not invent a file path.

The export gate, the zip layout, and the screenshot pair stay in file `36`. This file does not replace them.

---

## 4. Sample the AI can follow

```text
Change
- Type: text
- Where: Hero › Item 2: Proof › Heading (h3)
- Source: src/content/home.ts → home.hero.title
- Before: One line of the original heading
- After: One line of the edited heading
- History: 1 step, from the original to the edit
- Context: the section lines, edited line marked with an arrow
```

Do not paste a client name, an email address, or a live site URL into the sample.

---

## 5. Cross-References

| Reference | Location |
| :--- | :--- |
| Builder modes, gate, and zip | [36-website-content-builder-mode.md](./36-website-content-builder-mode.md) |
| Color click logger, a different record | [53-hover-progress-and-design-logger.md](./53-hover-progress-and-design-logger.md) |
| Instruction | [../../01-prompts/10-ui-and-design/15-builder-record.md](../../01-prompts/10-ui-and-design/15-builder-record.md) |
