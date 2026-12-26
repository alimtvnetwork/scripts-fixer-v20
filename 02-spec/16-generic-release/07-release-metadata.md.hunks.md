# AI Merge Hunk Packet: `07-release-metadata.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ - **TOTAL BAN on Absolute Paths:** Never include `/home/...`, `<USERPROFILE>/...`, or `/root/...` in release notes or changelogs.
+ - **TOTAL BAN on `file:` URIs:** Never use `file:` URI links in public release announcements or documentation.
```
