---
name: gitmap-kanban-board-ui
description: >-
  Implement 3-to-5 lane Kanban boards with dual HTML5+Pointer DnD, keyboard
  reordering, aria-live announcements, and fixed-height drop targets.
---

# GitMap Kanban Board UI

Read `02-spec/07-design-system/67-kanban-board-and-pointer-dnd.md` first.

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Support dual HTML5 + Pointer DnD plus keyboard `Space`/arrow reorder | Ship mouse-only drag-and-drop |
| Show dashed-gold ghost + `3px` insertion beam during drag | Collapse empty lanes to `0px` height |
| Restrict `scale(1.05)` strictly to active drag state | Scale Kanban cards on routine hover |
| Offer confirmation or `8s` Undo toast on destructive drop zones | Silently destroy records on drop |
