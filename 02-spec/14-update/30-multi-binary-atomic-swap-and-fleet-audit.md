# 30: Multi-Binary Atomic Swap and Fleet Audit

**Spec ID:** `UPD-30`
**Status:** Active (Normative)
**Scope:** Paired GUI+CLI binary swap, polite process termination with OS kernel lock delays, timestamped `.bak_<ts>` backups, Windows `.old` move retry loop, post-deploy SHA-256 and remote `--version` probes excluding IDE shadow paths, deployment retention pruning (`N = 3`), and SQLite `fleet_deployment_audit` DDL.
**Companion Specs:**

- [04-rename-first-deploy.md](./04-rename-first-deploy.md)
- [06-handoff-mechanism.md](./06-handoff-mechanism.md)
- [07-cleanup.md](./07-cleanup.md)
- [29-gitlab-chunked-raw-update-and-binary-manifest.md](./29-gitlab-chunked-raw-update-and-binary-manifest.md)
- [31-fleet-node-update-and-gitmap-fast-path.md](./31-fleet-node-update-and-gitmap-fast-path.md)

---

## 1. Paired GUI + CLI Binary Surface and Shadow Exclusion

Desktop and CLI ecosystems shipping dual entrypoints (for example Antigravity Manager GUI + CLI, or `gitmap` + `gm` alias) MUST update every registered binary location together in a single transaction so GUI and CLI versions never drift.

### 1.1 Canonical Target Paths

| Platform | Binary / Package Targets | Primary Locations |
|---|---|---|
| Windows GUI + CLI (`agm`) | `agm-ui.exe`, `agm-alim.exe`, `agm.exe` (+ optional `.pdb`) | `%LOCALAPPDATA%\Programs\agm-alim\`, `%LOCALAPPDATA%\agm-cli\agm.exe` |
| Linux / macOS GUI + CLI (`agm`) | `agm-ui`, `agm-alim`, `agm` | `~/.antigravity_tools/bin/`, `~/.local/bin/`, `/usr/local/bin/`, `/usr/bin/agm-alim` |
| GitMap CLI | `gitmap.exe` / `gitmap`, companion alias `gm.exe` / `gm` | `~/.local/bin/`, `/usr/local/bin/`, `%LOCALAPPDATA%\Programs\gitmap\` |

### 1.2 Mandatory Shadow Path Exclusion (`*\agy\bin\*`)

During target discovery, binary replacement, and post-deploy `--version` verification probes, deployment engines MUST explicitly skip IDE runtime shadow paths and instance sandboxes:

- Skip Windows paths matching `*\agy\bin\*` and `*\.antigravity_tools\instances\*`.
- Skip POSIX paths matching `*/agy/bin/*` and `*/.antigravity_tools/instances/*`.
- Rationale: Instance-managed shims in `agy/bin` may point to stale snapshots or pinned versions; probing them produces false version-mismatch failures (`E7001`).

---

## 2. Caller Protection and Polite Process Termination

### 2.1 Caller IDE Self-Preservation

Before terminating any local or CLI-managed running instance, the terminator MUST call `detect_caller_instance_id()` (comparing ancestor process PIDs and working metadata):

- Targeting the caller's active IDE process without `--force` MUST fail fast with exit code `2` (`CALLER_PROTECTION_EXIT_CODE = 2`).
- Self-PID exclusion guarantees an updater CLI (`agm deploy local`) never kills itself mid-swap.

### 2.2 Local Termination Sequence

| OS | Discovery | Polite Signal & Grace | Forceful Fallback | Kernel Lock Settling Delay |
|---|---|---|---|---|
| Windows | `tasklist.exe /FO CSV /NH` matching target image names | `taskkill.exe /PID <pid>`, wait `500ms` | `taskkill.exe /F /PID <pid>`, poll up to `25 x 100ms` | `800ms` final sleep after last process exits |
| Linux / macOS | Process table scan excluding self PID | `kill -15 <pid>`, wait `400ms` | `kill -9 <pid>` | `800ms` final sleep after exit |

### 2.3 Remote SSH Termination Sequence

| OS | Command Sequence | Critical Safety Invariant |
|---|---|---|
| Linux / macOS | `pkill -x "$target" \|\| true; sleep 1; pkill -9 -x "$target" \|\| true` | MUST use exact process matching `-x`; NEVER use `pkill -f`, which matches the wrapping SSH `sh -c` command string and severs the deployment connection |
| Windows PowerShell | `taskkill /im $p; Start-Sleep -Seconds 3; taskkill /f /im $p; Start-Sleep -Seconds 1` | `3s` polite flush grace + `1s` post-kill kernel file-handle settling delay; emit deterministic markers `AGM_WAS_RUNNING` or `AGM_NOT_RUNNING` |

Every remote termination MUST also record `ShutdownTriggerSourceType::FleetRemote` in audit state so post-deploy diagnostics distinguish planned updates from unexpected crashes.

---

## 3. Rename-First Atomic Swap, `.bak_<ts>` Backups, and Retry Loop

### 3.1 Local Swap (`atomic_swap` / `single_swap`)

1. Preserve existing binary at `<bin>.old.<epoch_ms>` (moving out of the active inode before copying).
2. Stage new payload using `parallel_split_copy_file` when payload size `>= MIN_PARALLEL_COPY_BYTES`, else standard buffered copy.
3. Validate `len() > 0` on every written target, synchronize `.pdb` debug files when present, and execute `<target_cli> --version`.
4. If any step fails, immediately restore `<bin>.old.<epoch_ms>` over `<bin>` before propagating error.

### 3.2 Remote Swap Retry Loop and Backup Snapshot

Remote hosts (especially Windows targets under Defender/Explorer scanning) frequently hold transient sharing violations immediately after process termination:

1. **Timestamped Backup Snapshot:** Copy or move active binary to `$target.bak_<yyyyMMdd_HHmmss>` before replacing.
2. **Windows `.old` Move Retry Loop:** Attempt `Move-Item -Path $target -Destination "$target.old" -Force` up to **5 attempts** spaced **200ms** apart; run `Stop-Process -Name <target_stem> -Force` between retries if locked. If `$target.old` remains undeletable, fall back to `$target.<ticks>.bak`.
3. **Linux Atomic Rename:** Stage into `$target.stage.$$`, apply `chmod 755`, verify `sha256sum`, and atomically swap via `mv -f $target.stage.$$ $target`.
4. **Rollback Trigger:** On staging copy error, SHA-256 mismatch (`HASH_MISMATCH`), or failed version probe (`E7001`), restore `$target.bak_<yyyyMMdd_HHmmss>` back to `$target`.

---

## 4. Post-Deploy Verification Gate (SHA-256 + Remote `--version`)

Deployment MUST NEVER mark a target `SUCCESS` purely from SSH exit code `0`. Two independent proofs are mandatory:

1. **Byte Digest Proof:** Compute SHA-256 on the target host at the final installed binary path and assert exact case-insensitive equality against `expected_sha256` from the sender.
2. **Runtime Execution Proof (`--version`):** Execute the installed CLI binary (`build_windows_version_probe_script` or `build_linux_version_probe_script`, skipping `*\agy\bin\*`) and parse the version string.

Resulting structured verification payload (`VerificationEvidence`):

```json
{
  "method": "remote-version-check",
  "remote_version": "4.36.0",
  "expected_version": "4.36.0",
  "expected_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "is_remote_acknowledged": true,
  "checked_at": "2026-11-29T14:15:22Z"
}
```

---

## 5. Deployment Retention Pruning (`N = 3`)

Long-lived hosts and build servers accumulate multi-megabyte deployment backups and staging directories. Retention pruning keeps disk usage bounded safely:

| Constant / Type | Value / Definition | Purpose |
|---|---|---|
| `MAX_KEPT_DEPLOYMENTS` | `3` | Maximum timestamped backups / retained release snapshots per target |
| `TEMP_STAGING_DIR_NAME` | `"agm-deploy"` | Temporary staging folder under OS temp / work dir eligible for clearing |
| `RELEASE_DIR_NAME` | `"dist-release"` | Build artifact directory scanned for historical snapshot pruning |
| `RetentionAction` | `PruneTarget \| ClearTemp \| ListKept` | Supported CLI/module operations (`agm deploy prune [target] [--dry-run] [--json]`) |

### Safety Invariants

- Collect `running_install_paths()` and `in_flight_paths` BEFORE computing delete candidates.
- Assert no active running binary path or in-flight staging file is ever present in the delete set.
- Execute non-fatal cleanup warnings (`retention_warnings` in JSON output) so transient lock contention on an old `.bak` file does not retroactively fail an already verified deployment.

---

## 6. SQLite `fleet_deployment_audit` DDL and Worked CLI Output

Every local and remote deployment writes an audit ledger row into `fleet_updater.db` (mirrored to `~/.gitmap/gitmap.db` or `%LOCALAPPDATA%\gitmap-cli\data\gitmap.db` when GitMap telemetry is enabled):

```sql
PRAGMA journal_mode = WAL;
PRAGMA busy_timeout = 5000;

CREATE TABLE IF NOT EXISTS fleet_deployment_audit (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    installer_id TEXT NOT NULL,
    package_hash TEXT NOT NULL,
    tool_name TEXT NOT NULL,
    sender_alias TEXT NOT NULL,
    sender_ip TEXT NOT NULL,
    target_alias TEXT NOT NULL,
    target_ip TEXT NOT NULL,
    from_version TEXT,
    to_version TEXT NOT NULL,
    status TEXT NOT NULL,
    duration_ms INTEGER DEFAULT 0,
    error_log TEXT,
    tail_logs TEXT,
    created_at TEXT NOT NULL,
    completed_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_fleet_deploy_installer ON fleet_deployment_audit(installer_id);
CREATE INDEX IF NOT EXISTS idx_fleet_deploy_target ON fleet_deployment_audit(target_alias);
```

Lifecycle values: `installer_id` uses `inst_<uuid_simple>`; `status` transitions `STAGED` -> `COMPLETED` (`SUCCESS`) or `FAILED` (`SKIPPED_OFFLINE` / `SKIPPED_SAME_VERSION` tracked for target rollups).

### Worked CLI Output (`agm deploy node-win --json`)

```json
{
  "target": "node-win",
  "tool": "agm",
  "total_duration_ms": 4820,
  "results": [
    {
      "target": "node-win",
      "ip": "10.0.1.42",
      "tool": "agm",
      "status": "SUCCESS",
      "installer_hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "previous_version": "4.35.9",
      "deployed_version": "4.36.0",
      "duration_ms": 4695,
      "error": null,
      "verification": {
        "method": "remote-version-check",
        "remote_version": "4.36.0",
        "expected_version": "4.36.0",
        "expected_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "is_remote_acknowledged": true,
        "checked_at": "2026-11-29T14:15:22Z"
      }
    }
  ],
  "retention_warnings": []
}
```

---

## 7. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-30-01` | Targeting caller's own IDE instance without `--force` exits `2` (`CALLER_PROTECTION_EXIT_CODE`) before kill/swap | Unit test simulating matching caller PID / instance ID |
| `AC-30-02` | Remote Linux termination uses `pkill -x` (never `pkill -f`) with `1s` delay | Inspect generated shell command string in `lifecycle` unit test |
| `AC-30-03` | Remote Windows swap creates `.bak_<yyyyMMdd_HHmmss>` and retries `.old` move `5 x 200ms` with fallback `.bak` | Mock locked `.exe` script returning access-denied 3 times then succeeding |
| `AC-30-04` | Version probe excludes `*\agy\bin\*` and `*\.antigravity_tools\instances\*` | Unit test verifying shadow paths are filtered before `--version` check |
| `AC-30-05` | SHA-256 mismatch (`HASH_MISMATCH`) or version mismatch restores `.bak_<ts>` automatically | Fault-injection test asserting original binary restored and `status == FAILED` |
| `AC-30-06` | Retention pruning keeps at most `MAX_KEPT_DEPLOYMENTS = 3` and preserves `running_install_paths()` | `agm deploy prune --dry-run --json` test with 6 synthetic snapshots |
| `AC-30-07` | SQLite ledger creates `fleet_deployment_audit` with both indexes in WAL mode | Schema migration unit test opening fresh DB and asserting `PRAGMA table_info` |
