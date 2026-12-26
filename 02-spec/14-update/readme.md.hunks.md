# AI Merge Hunk Packet: `readme.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ ### Release & install (13–31)
+ | 24b | [24-update-check-mechanism/readme.md](./24-update-check-mechanism/readme.md) | Non-blocking, parallel, status-script-driven update-check subsystem | ✅ Active |
+ | 24 | [25-release-pinned-installer.md](./25-release-pinned-installer.md) | Release-pinned per-version installer contract (`install.sh` / `install.ps1`) | ✅ Active |
+ | 25 | [26-installer-multi-version-fallback-and-release-blocks.md](./26-installer-multi-version-fallback-and-release-blocks.md) | Multi-version probe fallback and structured release-block resolution | ✅ Active |
+ | 26 | [26-repo-major-version-migrator.md](./26-repo-major-version-migrator.md) | Repository major-version migration contract across release channels | ✅ Active |
+ | 27 | [27-generic-installer-behavior.md](./27-generic-installer-behavior.md) | Generic cross-platform installer execution, PATH & verification behavior | ✅ Active |
+ | 28 | [28-worker-push-instruction.md](./28-worker-push-instruction.md) | Worker push instruction and release-branch hygiene contract | ✅ Active |
+ | 29 | [29-gitlab-chunked-raw-update-and-binary-manifest.md](./29-gitlab-chunked-raw-update-and-binary-manifest.md) | GitLab raw + API v4 update check, `binary-info.json`, Cloudflare guard, 7z chunk verify | ✅ Active |
+ | 30 | [30-multi-binary-atomic-swap-and-fleet-audit.md](./30-multi-binary-atomic-swap-and-fleet-audit.md) | Paired GUI+CLI swap, polite shutdown, `--version` probe, pruning (`N=3`), SQLite audit | ✅ Active |
+ | 31 | [31-fleet-node-update-and-gitmap-fast-path.md](./31-fleet-node-update-and-gitmap-fast-path.md) | Multi-node cluster rollout: SSH/SCP path + optional `gitmap deploy-bin` + error codes | ✅ Active |
+ ### Prefix Collision Disambiguation (21–26)
+ Several legacy specification filenames in `02-spec/14-update/` share numeric prefixes because earlier sequential iterations preserved backward links. Do NOT delete or rename those files blindly; treat them according to this non-destructive mapping:
+ | Numeric Prefix | Canonical Primary File | Duplicate / Sibling File(s) on Disk | Disambiguation Note |
+ |---|---|---|---|
+ | `21-` | [21-network-requirements.md](./21-network-requirements.md) | [21-config-file.md](./21-config-file.md) | `21-config-file.md` mirrors [22-config-file.md](./22-config-file.md); preserve both links for backward references |
+ | `22-` | [22-config-file.md](./22-config-file.md) | [22-update-command-workflow.md](./22-update-command-workflow.md) | `22-update-command-workflow.md` mirrors [23-update-command-workflow.md](./23-update-command-workflow.md) |
+ | `23-` | [23-update-command-workflow.md](./23-update-command-workflow.md) | [23-install-script-version-probe.md](./23-install-script-version-probe.md) | `23-install-script-version-probe.md` (heading `# 17`) mirrors [24-install-script-version-probe.md](./24-install-script-version-probe.md) |
+ | `24-` | [24-install-script-version-probe.md](./24-install-script-version-probe.md) | [24-update-check-mechanism/readme.md](./24-update-check-mechanism/readme.md) | Directory `24-update-check-mechanism/` covers the dual-channel runtime update checker contract |
+ | `26-` | [26-installer-multi-version-fallback-and-release-blocks.md](./26-installer-multi-version-fallback-and-release-blocks.md) | [26-repo-major-version-migrator.md](./26-repo-major-version-migrator.md) | Two distinct specs share `26-`; reference each by full filename rather than bare numeric prefix |
+      13–24  Release & install (includes disambiguated 21–24 legacy aliases)
+      25–31  Release installers, GitLab chunked raw channel, multi-binary swap & fleet sync
+      32+    Future additions (do NOT renumber existing files)
```
