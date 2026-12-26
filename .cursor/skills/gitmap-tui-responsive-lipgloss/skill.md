---
name: gitmap-tui-responsive-lipgloss
description: >-
  Build responsive Bubble Tea TUIs and Lipgloss terminal outputs honoring
  NO_COLOR, TERM=dumb, GITMAP_THEME=mono, WindowSizeMsg, and WCAG AA contrast.
---

# GitMap TUI Responsive Lipgloss

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Propagate `tea.WindowSizeMsg` into every child tab and viewport | Hardcode fixed 40-char truncation or unbounded lists |
| Honor `NO_COLOR=1`, `TERM=dumb`, and `GITMAP_THEME=mono` with zero ANSI | Emit raw escape sequences unconditionally |
| Bind styles to `termout.ActivePalette()` with WCAG AA contrast | Hardcode low-contrast muted foreground hex colors |
| Support keyboard navigation (`Tab`/`Shift+Tab`, `1-9`, `?` help) | Rely on mouse-only TUI interaction |
