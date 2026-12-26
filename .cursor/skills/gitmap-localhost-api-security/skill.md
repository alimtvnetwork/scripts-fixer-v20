---
name: gitmap-localhost-api-security
description: >-
  Enforce loopback binding, Host/Origin DNS-rebinding guards, CSPRNG CSRF tokens,
  strict CORS allowlists, and redacted secret scrubbing on local Go API servers.
---

# GitMap Localhost API Security

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Bind local dashboards to `127.0.0.1` by default | Bind unauthenticated exec servers to `0.0.0.0` |
| Validate `Host`/`Origin` and CSRF tokens on mutating endpoints | Trust `Access-Control-Allow-Origin: *` |
| Enforce `http.MaxBytesReader` and explicit server timeouts | Leave unbounded request bodies or idle connections |
| Scrub tokens, passwords, cookies, and PEM blocks via `cli/redactutil` | Log raw credentials or unredacted URLs in errors |
