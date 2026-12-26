# AI Merge Hunk Packet: `02-error-handling-reference.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ - [ ] `/goal` **Relative Path Logging (`WithPath` / `WithFilePath`):** If an error involves a file or directory, attach the clean repository-relative path via `.WithPath(relativePath)` (TOTAL BAN on absolute paths or `file:` URIs).
```
