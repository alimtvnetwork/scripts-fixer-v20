---
name: gitmap-cmdui-web-hardening
description: >-
  Harden embedded cli/cmdui web servers with theme tokens, XSS-safe DOM writes,
  CSRF/Origin validation, path containment, and bounded HTTP timeouts.
---

# GitMap `cmdui` Web Hardening

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Use `textContent` and explicit DOM construction in embedded JS | Interpolate untrusted values into `innerHTML` |
| Set `ReadTimeout`, `WriteTimeout`, `IdleTimeout`, and `MaxHeaderBytes` | Serve HTTP with unbounded timeouts |
| Validate `filepath.Rel` workspace containment on file/editor routes | Trust raw user paths or shell-interpolate filenames |
| Emit dark+light CSS tokens via `uipref.ThemeTokensCSS()` | Hardcode single-polarity palettes or drop `--card-rgb` |
