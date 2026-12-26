---
name: gitmap-playwright-visual-gates
description: >-
  Verify React and embedded web UIs with headless Playwright checks for zero
  horizontal overflow, zero overlapping clickable rects, contrast, and stillness.
---

# GitMap Playwright Visual Gates

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Audit routes at both `1440x900` desktop and `390x844` mobile viewports | Rely on text-only unit tests for visual regressions |
| Assert zero horizontal overflow and zero overlapping clickable rects | Ship clipped dropdowns, toasts covering modals, or overlap |
| Verify `>= 4.5:1` text contrast and `>= 3:1` form input outline contrast | Allow light-on-light or dark-on-dark badges |
| Verify `transform === 'none'` on hover and reduced-motion compliance | Approve hover scale/lift or `.shine-sweep` animations |
