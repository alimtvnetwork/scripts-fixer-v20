# AI Merge Hunk Packet: `11-deployment-patterns.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ VERSION=$(grep -oP "Version:[[:space:]]+\K[0-9.]+" "${PLUGIN_SLUG}.php")
```
