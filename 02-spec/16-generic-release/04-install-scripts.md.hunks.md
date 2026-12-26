# AI Merge Hunk Packet: `04-install-scripts.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+         echo "     export PATH=\"${dir}:\$PATH\""
+         echo "export PATH=\"${dir}:\$PATH\"" >> "$profile"
```
