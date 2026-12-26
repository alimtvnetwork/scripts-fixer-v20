# AI Merge Hunk Packet: `99-consistency-report.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ | [06-Seedable-Config](../../06-seedable-config-architecture/readme.md) — `BackgroundUpdateCheckEnabled`, `CheckIntervalHours`, `PendingUpdateWarningEnabled`, `Storage.Backend` | 00, 07, 09 | ✅ Keys named per existing config conventions; will need a follow-up entry in the seedable-config registry when implemented |
+ | [Self-update apply phase](../02-self-update-overview.md) — rename-first deployment | 00, 06 (`do-update` invokes pinned installer which uses rename-first) | ✅ Detection layer (this folder) and apply layer (parent folder) are cleanly separated |
+ | [Install scripts](../19-install-scripts.md) | 02 (status JSON `Install.*` fields), 06 (`do-update`) | ✅ `do-update` invokes the same one-liners documented there |
+ | [Version-pinned installers](../../16-generic-release/09-version-pinned-release-installers.md) | 02, 06 | ✅ Status JSON `Install.*.Command` MUST be the pinned one-liner — not the "latest" redirect |
+ | [Enum standards](../../17-consolidated-guidelines/07-enum-standards.md) | 04, 05 | ✅ Strict `ParseUpdateStatus()` mandated |
```
