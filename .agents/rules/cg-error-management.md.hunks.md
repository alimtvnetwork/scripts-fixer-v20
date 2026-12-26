# AI Merge Hunk Packet: `cg-error-management.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 3. **appfault / apperror Package:** Go backends must return structured `*apperror.AppError` (or `*appfault.AppError` in reference packages). Use `apperror.Wrap(...)` / `appfault.Wrap(...)` or `New(...)`. Never use raw `errors.New(...)`.
```
