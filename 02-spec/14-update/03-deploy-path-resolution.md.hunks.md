# AI Merge Hunk Packet: `03-deploy-path-resolution.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   "deployPath": "<install-dir>/bin-run"
+             echo "export PATH=\"${dir}:\$PATH\"  # <binary>-path" >> "$profile"
```
