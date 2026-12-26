# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 4. Append new numbered cards (`75-`, `76-`, `77-`, ...) additively without deleting `02-*` through `58-*`, and never install third-party skill packs.
+ ### V2 Delta Extraction Workflow (`Plan 580`)
+ When updating an existing archive (e.g., `<downloads>/v2/UI UX/UI UX.mht`):
+ 1. Unpack MHT safely with `--no-download` into `extracted/`.
+ 2. Run targeted `--url ...` extraction ONLY on new/retry rows lacking embedded cues into `extracted-delta/` (`--max-frames 12`).
+ 3. Read every new `<NN>-<slug>/README.md` + inspect keyframes to catch auto-caption errors (`"Gist"` -> `Geist`, `"3 sons"` -> `3 suns`, `"roll status"` -> `role="status"`).
+ 4. Copy curated visual examples into `02-spec/07-design-system/assets/v2-examples/` using lowercase kebab-case names.
+ 5. Update `76-notifications-visibility-toast-timer-and-inline-alerts.md` / `77-v2-ui-patterns-concentric-radius-badges-table-actions-and-clarity-test.md` and `00-universal-ai-contract.md`.
```
