# Elementor Comparison Tracking — CSV, Checking Folder, Viewer, and Operator Reporting

This document defines the shared comparison-tracking convention for the
universal Elementor fine-tune pixel-perfect loop
(`01-prompts/34-wordpress-modification/02-universal-elementor-finetune-pixel-perfect-loop-prompt.md`).
It is the contract between the agent running the loop, the CSV that records
every page and screen, the comparison viewer the operator looks at, and the
one-line issue reports the operator pastes back.

The looping prompt's public gist is `9ee32e9568d0afc4ee4c49c86bedb9e8`
(file `elementor-modify-pixel-perfect-loop.md`,
`https://gist.github.com/karim-california/9ee32e9568d0afc4ee4c49c86bedb9e8`);
the gist-to-file mapping is recorded in
`03-ai-scripts/72-update-gist-prompts.py`. Do not confuse it with the
deployment prompt's gist.

## The per-project folder (parameter)

All tracking artefacts live inside one per-project elementor-fix folder at
the project root. The folder name is a per-project parameter that defaults
to `05-elementor-fix`:

```text
<project>/05-elementor-fix/
```

The Awansoft instance of this folder is `05-elementor-fix` at the Awansoft
repo root; it was renamed from the originally requested name on 2026-11-25.
Every path in this document is written against the default
`05-elementor-fix`; a project that uses a different folder name substitutes
its own name in the same positions. The universal prompt and the per-project
folders work together: the prompt defines the loop, this layout defines
where the loop's evidence lives for one project, so the same prompt can run
against many projects without their evidence colliding.

## CSV schema — `05-elementor-fix/elementor-comparison.csv`

One row per page per screen. The file sits at the root of the elementor-fix
folder. Columns are fixed, in this order, with the exact header names below.
Do not rename, reorder, or drop a column; the viewer reads the same names
as JSON keys.

| Column | Meaning |
| :--- | :--- |
| `base_slug` | Slug of the page on the read-only base (reference) site. |
| `elementor_slug` | Slug of the same page on the Elementor (target) site. |
| `backup_slug` | Slug of the pre-flight draft backup copy of the Elementor page (the `-old` backup copy), as recorded in `backups.json`. |
| `page_title` | Human-readable page title, as shown on the live page. |
| `page_type` | Page kind, e.g. `page` or `post`. |
| `screen` | Viewport id from `screens.json` (see Screen values below). |
| `base_url` | Full URL of the base-site page. |
| `elementor_url` | Full URL of the Elementor-site page. |
| `base_screenshot` | Screenshot path relative to the elementor-fix folder, e.g. `<page-slug>/<screen>/base.png`. |
| `elementor_screenshot` | Screenshot path relative to the elementor-fix folder, e.g. `<page-slug>/<screen>/elementor-before.png`. |
| `after_screenshot` | Screenshot path relative to the elementor-fix folder, e.g. `<page-slug>/<screen>/elementor-after.png`. |
| `diff_score_pct` | Pillow pixel-mismatch percentage between base and Elementor-after screenshots for this screen (0–100); blank until a diff has run. |
| `status` | Row state: `pending`, `in-progress`, `pass`, `fail`, or `blocked`. |
| `issue` | Operator-written description of what is wrong on this screen; empty means nothing reported. |
| `notes` | Free-form agent notes (root cause, fix applied, iteration number). |

### Screen values

The `screen` column holds the `screens.json` viewport `id`, never a
free-text label. The nine canonical ids, from the looping prompt's
`screens.json` definition, are:

| `screen` id | Viewport |
| :--- | :--- |
| `desktop-4k` | Desktop 4K / Ultra-Wide — 3840x2160 |
| `desktop-fhd` | Desktop Full HD (Standard) — 1920x1080 |
| `desktop-laptop` | Laptop / MacBook Standard — 1440x900 |
| `tablet-landscape` | Tablet Landscape — 1024x768 |
| `tablet-portrait` | Tablet Portrait / Vertical — 768x1024 |
| `mobile-landscape` | Mobile Landscape View — 844x390 |
| `mobile-landing-tab` | Mobile Large / Phablet View — 428x926 |
| `mobile-landing-standard` | Mobile Landing Standard — 390x844 |
| `mobile-small` | Mobile Compact — 320x568 |

Desktop, Tablet (landscape / portrait), and Mobile (Landing / Tab /
Landscape) are the three families the looping prompt compares; the ids
above are the exact values the CSV and the viewer use for them.

### Status values

| Status | Meaning |
| :--- | :--- |
| `pending` | Not yet reviewed (default for a new row). |
| `in-progress` | A fix iteration is in progress for this screen. |
| `pass` | Matches the base site on this screen; no fix needed. |
| `fail` | Differs from the base site; a fix iteration is required. |
| `blocked` | Cannot be compared or fixed yet (state the reason in `notes`). |

## Checking-folder layout

Inside the elementor-fix folder, one folder per page, one folder per screen
inside it. The page folder name is the `base_slug`; the screen folder name
is the `screen` id.

```text
05-elementor-fix/
├── elementor-comparison.csv
├── comparison-viewer.html
└── <page-slug>/
    └── <screen>/
        ├── base.png
        ├── elementor-before.png
        └── elementor-after.png
```

- `base.png` — screenshot of the base (reference) site on this screen.
- `elementor-before.png` — screenshot of the Elementor site before the
  current fix iteration on this screen.
- `elementor-after.png` — screenshot of the Elementor site after the
  current fix iteration on this screen; this is the image compared
  against `base.png` for `diff_score_pct`.
- The CSV's three screenshot columns point at these files with paths
  relative to the elementor-fix folder, e.g.
  `home/desktop-fhd/base.png`. Never store an absolute path in the CSV.
- Screenshots are evidence, not source: they are never committed to Git.
  The elementor-fix folder's screenshots (and `data/config.db`, if present
  in the project) belong in `.gitignore`, per the looping prompt's
  screenshot-hygiene rule. The CSV and the generated viewer may be
  committed; the PNGs may not.

## The viewer — `01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html`

The viewer is a single self-contained HTML file (inline CSS and JavaScript,
zero external dependencies) that opens locally via `file://`. It is the
template; the per-project copy is generated from it, never edited in place.

### Generating the per-project viewer from the CSV

1. Copy the template into the project's elementor-fix folder as
   `05-elementor-fix/comparison-viewer.html`.
2. Fill the `window.COMPARISON_DATA` JSON block in the copy from
   `05-elementor-fix/elementor-comparison.csv`: one JSON object per CSV
   row, using the exact CSV column names as keys, in CSV row order.
   Leave the rest of the file untouched.
3. Open `05-elementor-fix/comparison-viewer.html` in a browser. No
   server is needed.
4. Regenerate (repeat steps 1–2, overwriting the copy) whenever the CSV
   gains rows, a `diff_score_pct` changes, or a new `elementor-after.png`
   is captured. Operator-written issues live in the CSV, not in the
   viewer, so regenerating never loses them — copy any issue text back
   into the CSV `issue` column first if it was typed only in the viewer.

### What the viewer shows

- One section per page (grouped by `base_slug`), one card per CSV row.
- Per card: page title, base slug / Elementor slug / backup (`-old`) slug,
  screen name (with dimensions), side-by-side Base vs Elementor-after
  images (with Elementor-before shown alongside them), `diff_score_pct`,
  and status.
- Image paths are the CSV's relative screenshot paths, resolved from the
  elementor-fix folder. A missing image shows as an empty labelled slot,
  never as a broken-image icon that blocks the rest of the card.
- A header summary counts rows, rows with an issue, rows marked `pass`,
  and rows marked `fail`.

### Copy buttons

- **Copy this issue** (per row): copies exactly one line —
  `Base slug: <base_slug> | Elementor slug: <elementor_slug> | Screen: <screen> | Issue: <operator text>`
  — using `navigator.clipboard`, with a hidden-textarea fallback for
  `file://` contexts where the clipboard API is unavailable. The button
  does nothing (and says so) when the row's issue field is empty.
- **Copy all reported issues** (header): copies every row with a
  non-empty issue, one line per row in the same format, in CSV row order.
- Changing the issue field or the status selector updates the row in the
  viewer's memory immediately, so the copy buttons always copy what is
  currently typed and selected.

## Operator reporting flow

1. The agent sends the operator the generated
   `05-elementor-fix/comparison-viewer.html` (or its location) after a
   comparison run, with the CSV up to date.
2. The operator opens the viewer and finds the page and screen that look
   wrong.
3. On that row, the operator writes what is wrong in the **Issue** field
   (one concrete discrepancy, e.g. "hero heading sits 24px too low and
   overlaps the button on mobile landing").
4. The operator sets the row's **Status** selector to `fail` (or
   `blocked`, with the reason in the issue text if the page cannot be
   judged).
5. The operator presses **Copy this issue** and pastes the line back to
   the agent in chat. For several rows, the operator repeats steps 3–5
   per row, or presses **Copy all reported issues** once and pastes the
   whole block.
6. The agent takes each pasted line, finds the matching CSV row by
   `base_slug` + `screen`, records the issue text in the CSV `issue`
   column, and runs the next fix iteration for that page and screen.
   The agent then re-captures `elementor-after.png`, recomputes
   `diff_score_pct`, updates the CSV, regenerates the viewer, and the
   operator re-checks the same row.
7. When a row matches the base site, the agent (or operator) sets its
   status to `pass`; the row stays in the CSV as the passing record.

## Rules the agent must keep

- Relative paths only, everywhere: in the CSV, in the viewer data, and
  in any report. Never write an absolute filesystem path into a
  deliverable.
- One row per page per screen. A page compared on six screens has six
  rows, not one.
- `diff_score_pct` is a measured Pillow mismatch percentage, not an
  estimate. Blank means "not yet measured".
- The backup slug in every row is the real pre-flight draft backup copy
  from `backups.json`, created before the first mutation of that page.
- Do not edit the template
  (`01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html`)
  per project; generate the per-project copy instead.
