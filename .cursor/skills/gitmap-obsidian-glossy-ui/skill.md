---
name: gitmap-obsidian-glossy-ui
description: >-
  Build Obsidian 4-plane dark and Crisp Light cards, specular hairlines, and
  still-shade glossy buttons complying with 00-universal-ai-contract.md.
---

# GitMap Obsidian Glossy UI

Read `02-spec/07-design-system/00-universal-ai-contract.md` and `69-glossy-buttons-tables-modals-and-states.md` first.

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Use the 16 semantic `--ds-*` tokens from `tokens/universal-tokens.css` | Leak `#171025`/`#40285E`/`#1AF18D` outside quota bars |
| Use `.ds-btn-glossy` (`300ms` overlay opacity, `transform: none`) | Use `transition: all`, `.shine-sweep`, or hover scale/lift |
| Cap light-surface shadow blur at `<= 2px` | Render heavy drop shadows on light surfaces |
| Limit peer cards per row to `1`, `2`, or `4` (`3` decision trio only) | Ship 5+ crowded peer cards in a single row |
