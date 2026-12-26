# AI Merge Hunk Packet: `cg-boolean-standards.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 2. **Boolean Prefixes:** Boolean variables and methods MUST be prefixed with `is` or `has` ONLY (e.g., `isReady`, `hasData`). NO `can`/`should`/`was`/`will` prefixes and NO negative booleans.
+ 3. **Implicit Checks:** NEVER explicitly check against `true` or `false` (e.g., `if isReady == true` is a TOTAL BAN).
```
