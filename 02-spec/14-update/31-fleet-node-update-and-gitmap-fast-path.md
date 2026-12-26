# 31: Fleet Node Update and GitMap Fast Path

**Spec ID:** `UPD-31`
**Status:** Active (Normative)
**Scope:** Multi-node SSH fleet rollout uniting a universal tool-agnostic SSH/SCP + script path with an optional `gitmap deploy-bin` acceleration fast path, `DeployReportItem` JSON envelope, tree stage diagnostics, and canonical fleet error codes.
**Companion Specs:**

- [29-gitlab-chunked-raw-update-and-binary-manifest.md](./29-gitlab-chunked-raw-update-and-binary-manifest.md)
- [30-multi-binary-atomic-swap-and-fleet-audit.md](./30-multi-binary-atomic-swap-and-fleet-audit.md)
- [../15-distribution-and-runner/09-fleet-config-and-binary-sync-protocol.md](../15-distribution-and-runner/09-fleet-config-and-binary-sync-protocol.md)

---

## 1. Dual-Path Rollout Architecture

Fleet node updates MUST succeed on any SSH-reachable host even when `gitmap` is NOT installed on either the sender or target machine. When `gitmap` IS installed locally and enabled, orchestrators may use the fast path for pooled SSH multiplexing, OS binary header validation, and cross-node tree progress reporting.

```text
Deploy Fleet Request (target = alias | "all", tool = "agm" | "gitmap" | "all", file = <bin>)
  │
  ├─► Fast Path Available? (`gitmap` on PATH & --prefer-gitmap)
  │      ├─► YES ─► `gitmap deploy-bin <target> --file <bin> [--force|--no-install|--dry-run|--dest]`
  │      │              ├─► Inspect stdout via `inspect_deploy_bin_output` (guard masked `✗`/`⊘`)
  │      │              └─► Clean pass? ─► Record `fleet_deployment_audit` -> DONE
  │      │              └─► Binary missing or transport/flag failure? ─► Fallback to Generic Path
  │      └─► NO / Fallback ─► Generic SSH/SCP + Remote Script Engine
  │                             ├─► Pre-flight port/SSH reachability check
  │                             ├─► `scp` upload (fallback: `transfer_file_via_ssh_chunks` stdin stream)
  │                             ├─► Remote atomic replace + `.bak_<ts>` + SHA-256 + `--version` probe
  │                             └─► Record `fleet_deployment_audit` -> DONE
```

---

## 2. Path A — Universal SSH/SCP + Script Path (Zero Dependencies)

1. **Node Discovery:** Resolve host alias, IP, port, SSH user, key path, and target OS from configured fleet registry (`nodes` / SSH config / JSON cluster file). Skip nodes failing TCP connect probe as `SKIPPED_OFFLINE` (never hang indefinitely on dead hosts).
2. **Version Pre-Check:** Probe installed remote version (unless `--force`); skip unchanged nodes as `SKIPPED_SAME_VERSION`.
3. **Resilient Payload Transfer:**
   - Primary: `scp -O` / `scp` with strict connect timeout to remote staging path.
   - Fallback when `scp` or SFTP subsystem fails: chunked base64/binary streaming over standard SSH stdin (`transfer_file_via_ssh_chunks`) with per-chunk or end-to-end SHA-256 verification.
4. **Remote Atomic Swap & Verification:** Execute target-OS sequence specified in [30-multi-binary-atomic-swap-and-fleet-audit.md](./30-multi-binary-atomic-swap-and-fleet-audit.md).

---

## 3. Path B — Optional `gitmap deploy-bin` Fast Path

When `gitmap` is present on the orchestrator workstation:

1. **CLI Contract:**

```bash
gitmap deploy-bin <target|all> --file <local-binary> [--dest <remote-path>] [--force] [--no-install] [--dry-run] [--json]
```

2. **Pre-Transfer Tree Guards (`DeployTreeStageType`):**
   - `liveness-probe`: `1200ms` concurrent TCP/SSH reachability check; offline nodes map to `SkipReasonNodeOffline` (`SKIPPED`).
   - `compatibility-check`: Inspect leading magic bytes of `<local-binary>` against target OS:
     - Windows targets require PE header (`MZ`).
     - Linux targets require ELF header (`\x7fELF`).
     - Mismatched headers mark the target `SkipReasonOSIncompatible` BEFORE consuming bandwidth.
   - `connect` -> `transfer` (`scp` with `streamBinaryToRemote` stdin fallback) -> `verify-checksum` -> `deploy` (atomic swap + alias sync) -> `verify-version` (`remote --version` probe) -> `local-sync`.
3. **Masked Failure Detection (`inspect_deploy_bin_output`):**
   - Orchestrators invoking `gitmap deploy-bin` MUST parse output tokens even when process exit code is `0`.
   - Any occurrence of failed node glyphs (`✗`), skipped-due-to-error markers (`⊘`), or zero acknowledged targets converts the step into an explicit error and records telemetry (`E4401`) or triggers Path A fallback.

---

## 4. `DeployReportItem` JSON Envelope & Tree Models

### 4.1 Orchestrator Summary Envelope

```json
{
  "target": "all",
  "tool": "agm",
  "total_duration_ms": 12450,
  "results": [
    {
      "target": "win-dev",
      "ip": "10.0.1.10",
      "tool": "agm",
      "status": "SUCCESS",
      "installer_hash": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
      "previous_version": "4.35.9",
      "deployed_version": "4.36.0",
      "duration_ms": 4810,
      "error": null,
      "verification": {
        "method": "remote-version-check",
        "remote_version": "4.36.0",
        "expected_version": "4.36.0",
        "expected_sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
        "is_remote_acknowledged": true,
        "checked_at": "2026-11-29T14:20:01Z"
      }
    },
    {
      "target": "mac-lap",
      "ip": "10.0.1.24",
      "tool": "agm",
      "status": "SKIPPED_OFFLINE",
      "installer_hash": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
      "previous_version": null,
      "deployed_version": "4.36.0",
      "duration_ms": 1205,
      "error": "liveness-probe timeout after 1200ms",
      "verification": null
    }
  ],
  "retention_warnings": []
}
```

### 4.2 Enum Surfaces (`DeployTreeResult` & `FleetDeployOutcome`)

| Type | Valid Variants |
|---|---|
| `FleetDeployOutcome` status | `SUCCESS`, `FAILED`, `SKIPPED_OFFLINE`, `SKIPPED_SAME_VERSION` |
| `DeployTreeStatusType` | `pass`, `fail`, `skipped` |
| `DeployTreeStageType` | `connect`, `transfer`, `verify-checksum`, `verify-version`, `local-sync`, `liveness-probe`, `compatibility-check`, `deploy` |
| Skip reasons | `SkipReasonNodeOffline`, `SkipReasonOSIncompatible` |

---

## 5. Canonical Error Codes

All fleet rollout failures MUST propagate structured error codes (never silent exit `0` or swallowed `Result` errors):

| Code | Domain | Meaning |
|---|---|---|
| `E4401` | GitMap Fast Path | GitMap fleet deployment failure logged via `record_deployment_speed_error` |
| `E4402` | AGM Fleet Updater | Generic fleet deployment step failure (`record_fleet_deploy_error`) |
| `E9001` | CLI Fleet Dispatch | Top-level CLI orchestrator failure envelope (`execute_fleet_deployment`) |
| `E7001` | Verification Gate | Remote SHA-256 (`HASH_MISMATCH`) or `--version` acknowledgement failure |
| `E404` | Target Resolution | Configured SSH node alias or local deploy binary not found |
| `E9000` | Script Runner | Required companion folder-deployment script missing |
| Exit `2` | Caller Guard | `CALLER_PROTECTION_EXIT_CODE`: target matches caller active IDE without `--force` |

---

## 6. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-31-01` | Fleet rollout succeeds on a clean host lacking `gitmap` using Path A SCP/chunked-SSH transfer | Integration test with `gitmap` absent from PATH |
| `AC-31-02` | Incompatible binary magic bytes (`MZ` sent to Linux host or `\x7fELF` sent to Windows) skip target with `SkipReasonOSIncompatible` before SCP | Unit test checking magic-byte guard |
| `AC-31-03` | Liveness probe bounds unreachable hosts to `<= 1200ms` and reports `SKIPPED_OFFLINE` | Mock unreachable port test measuring total duration |
| `AC-31-04` | Exit code `0` from `gitmap deploy-bin` containing `✗` or `⊘` is flagged as failure by `inspect_deploy_bin_output` | Unit test feeding synthetic tree output |
| `AC-31-05` | `--json` envelope outputs `total_duration_ms`, `results[]` matching `DeployReportItem`, and `retention_warnings[]` | Schema check on CLI stdout JSON |
| `AC-31-06` | Failures populate exact error code (`E4401`, `E4402`, `E7001`, `E9001`, `E404`, or exit `2`) | Error catalog assertion suite |
