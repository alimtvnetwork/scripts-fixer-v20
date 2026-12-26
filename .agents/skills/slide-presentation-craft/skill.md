---
name: slide-presentation-craft
description: >-
  Build 1920x1080 ScaledSlide decks following Obsidian + Daylight contrast play,
  G-01/G-04/G-06 highlighter rules, <= 0.20 glow restraint, fast-forward step gates,
  <= 25 words per slide, and the 6 zero-collision layout laws.
---

# Slide Presentation Craft, Contrast Game & Glow Restraint

Read `02-spec/07-design-system/70-slide-presentation-craft-contrast-and-glow-restraint.md` before building or editing slides.

## Binary DO / DO NOT Contract

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Render fixed `1920x1080` `ScaledSlide` with `top >= 120`, `sides 80-110`, `bottom >= 80` | Reflow slides like responsive web pages |
| Keep chrome permanently dark with `--ui-inv-zoom` compensation | Flip controller pill white on light slides |
| Spotlight 1-2 focal cards in Daylight; switch 3-4+ peer grids back to Obsidian | Blind the room with 4 full-white cards |
| Obey `G-01` (max 1 yellow focal item), `G-04` (flat white prices), `G-06` (`"Everything is USD"` once) | Glow prices or drown slides in yellow |
| Cap bg tint `<= 3-4%`, hover glow `<= 0.20` alpha, resting cards pure black shadow | Add neon blooms, `.noise-overlay`, or `.metric-glow` |
| Gate multi-beat slides via `window.__slideNavigationGate` + click-to-fast-forward | Skip unread beats when clicked mid-animation |
| Keep `<= 25` words/slide, zero em-dashes, split 5 items as `3 + 2` | Cram 5 columns or cover faces with text |
