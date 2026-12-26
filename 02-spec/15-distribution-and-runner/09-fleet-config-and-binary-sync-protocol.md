# 09: Fleet Config and Binary Sync Protocol

**Spec ID:** `DIST-09`
**Status:** Active (Normative)
**Scope:** Tool-agnostic machine-to-machine Fleet synchronization (`JsonEnvelope` + `$schema`, `FleetSyncPayload`, `fleet_sync.db`, SCP/chunked-SSH/HTTP/Email/Telegram transport failover, `ConfigBundle` `Accounts`/`Standard`/`Full` ZIP packaging and atomic remote installation, caller IDE self-preservation), PLUS optional GitMap fast path when `gitmap` is installed.
**Companion Specs:**

- [../14-update/30-multi-binary-atomic-swap-and-fleet-audit.md](../14-update/30-multi-binary-atomic-swap-and-fleet-audit.md)
- [../14-update/31-fleet-node-update-and-gitmap-fast-path.md](../14-update/31-fleet-node-update-and-gitmap-fast-path.md)
- [07-universal-run-config-and-self-healing-runner.md](./07-universal-run-config-and-self-healing-runner.md)

---

## 1. Design Principle: Zero Mandatory Tool Dependency

Machine-to-machine synchronization and configuration bundling MUST operate cleanly across heterogeneous Windows, Linux, and macOS fleets **without requiring `gitmap` on either the sender or target machine**:

- **Baseline Path (Always Available):** Standard JSON envelope (`JsonEnvelope<FleetSyncPayload>`) transported over native `scp` / chunked SSH stdin, HTTP/REST, Email (IMAP/SMTP), or Telegram, paired with standard OS archive tools (`Expand-Archive` / `unzip` / `python3 -m zipfile` / `tar`).
- **Optional GitMap Fast Path:** When `gitmap` IS available on the orchestrator, commands such as `gitmap deploy-bin` and `gitmap nodes deploy agm-accounts` provide concurrent SSH pooling, PE/ELF header checks, and automatic mirroring into `~/.gitmap/gitmap.db`, while falling back cleanly to the baseline path whenever `gitmap` is absent or fails.

---

## 2. Canonical Wire Envelope and `FleetSyncPayload` Contract

### 2.1 Transport-Agnostic `JsonEnvelope<T>`

Every machine-to-machine payload MUST be wrapped in `JsonEnvelope<T>` (`ENVELOPE_VERSION_CURRENT = "2.0"`; readers MUST also parse legacy `"1.0.0"` payloads and markdown-fenced JSON blocks via `extract_json_envelope`):

```json
{
  "attributes": {
    "version": "2.0",
    "dataType": "fleet_sync",
    "createdAt": "2026-11-29T14:30:00Z",
    "source": "win-primary"
  },
  "variables": {
    "transport": "ssh-scp",
    "compression": "none"
  },
  "data": {
    "$schema": "agm-fleet-sync-v1.0",
    "message_type": "heartbeat",
    "node": {
      "node_id": "node-win-01",
      "hostname": "win-primary",
      "os": "windows",
      "arch": "amd64",
      "ip": "10.0.1.10",
      "app_version": "4.36.0"
    },
    "instances": [
      {
        "instance_id": "3-1881",
        "name": "work-primary",
        "status": "running",
        "account_email": "ops@example.com",
        "is_caller": false
      }
    ],
    "accounts": [
      {
        "email": "ops@example.com",
        "tier": "pro",
        "updated_at": "2026-11-29T14:25:00Z"
      }
    ],
    "workspaces": [
      {
        "workspace_id": "ws-gitmap",
        "project_path": "repo/gitmap",
        "active_prompt_count": 1
      }
    ],
    "instance_count": 1,
    "email_quotas": [],
    "switch_signals": [],
    "fast_forward_signals": [],
    "timestamp": "2026-11-29T14:30:00Z"
  }
}
```

### 2.2 Reference Language Structs (Rust & Go)

Implementations keep wire structs strictly typed:

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize)]
pub struct FleetSyncPayload {
    #[serde(rename = "$schema")]
    pub schema: String,
    pub message_type: String,
    pub node: FleetNodeInfo,
    pub instances: Vec<FleetInstanceSync>,
    pub accounts: serde_json::Value,
    pub workspaces: Vec<FleetWorkspaceSync>,
    pub timestamp: String,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub instance_count: Option<usize>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub email_quotas: Option<serde_json::Value>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub switch_signals: Option<serde_json::Value>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub fast_forward_signals: Option<serde_json::Value>,
}
```

```go
type FleetSyncPayload struct {
    Schema             string              `json:"$schema"`
    MessageType        string              `json:"message_type"`
    Node               FleetNodeInfo       `json:"node"`
    Instances          []FleetInstanceSync `json:"instances"`
    Accounts           any                 `json:"accounts"`
    Workspaces         []FleetWorkspaceSync `json:"workspaces"`
    Timestamp          string              `json:"timestamp"`
    InstanceCount      *int                `json:"instance_count,omitempty"`
    EmailQuotas        any                 `json:"email_quotas,omitempty"`
    SwitchSignals      any                 `json:"switch_signals,omitempty"`
    FastForwardSignals any                 `json:"fast_forward_signals,omitempty"`
}
```

---

## 3. Local State Persistence (`fleet_sync.db`)

Synchronized node topology persists in a dedicated SQLite database (`fleet_sync.db`) opened in WAL mode with PascalCase relational tables and `ONLINE_THRESHOLD_SECS = 300`:

```sql
PRAGMA journal_mode = WAL;
PRAGMA busy_timeout = 5000;

CREATE TABLE IF NOT EXISTS FleetNodes (
    node_id TEXT PRIMARY KEY,
    hostname TEXT NOT NULL,
    os TEXT NOT NULL,
    arch TEXT NOT NULL,
    ip TEXT,
    app_version TEXT,
    last_seen_at TEXT NOT NULL,
    payload_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS FleetInstances (
    node_id TEXT NOT NULL,
    instance_id TEXT NOT NULL,
    name TEXT NOT NULL,
    status TEXT NOT NULL,
    account_email TEXT,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (node_id, instance_id)
);

CREATE TABLE IF NOT EXISTS FleetWorkspaces (
    node_id TEXT NOT NULL,
    workspace_id TEXT NOT NULL,
    project_path TEXT NOT NULL,
    active_prompt_count INTEGER DEFAULT 0,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (node_id, workspace_id)
);

CREATE VIEW IF NOT EXISTS FleetSummaryView AS
SELECT
    n.node_id,
    n.hostname,
    n.os,
    n.ip,
    n.app_version,
    n.last_seen_at,
    COUNT(DISTINCT i.instance_id) AS instance_count,
    COUNT(DISTINCT w.workspace_id) AS workspace_count
FROM FleetNodes n
LEFT JOIN FleetInstances i ON i.node_id = n.node_id
LEFT JOIN FleetWorkspaces w ON w.node_id = n.node_id
GROUP BY n.node_id;
```

Any node whose `last_seen_at` exceeds `300` seconds behind current UTC time transitions cleanly from `ONLINE` to `STALE`/`OFFLINE` without deleting historical workspace mappings.

---

## 4. Multi-Transport Failover Matrix

| Transport | Trigger / Scope | Delivery & Fallback Mechanics | Requires GitMap? |
|---|---|---|---|
| **SSH / SCP** | Direct LAN/VPN hosts | Primary: `scp` binary/bundle to remote staging; Fallback: chunked SSH stdin stream (`transfer_file_via_ssh_chunks`) with SHA-256 verify | No |
| **HTTP / REST** | Nodes exposing peer API port | Direct `POST /api/fleet/sync` & `GET /api/fleet/status` using `JsonEnvelope<FleetSyncPayload>` | No |
| **Email (IMAP/SMTP)** | Air-gapped / NAT-blocked nodes | Attach zipped/enveloped JSON sync or account bundle (`agm-email-config.json`), parsed via `extract_json_envelope` | No |
| **Telegram** | Lightweight control & heartbeats | Compact status heartbeat notifications and remote trigger commands | No |
| **GitMap Fast Path** | Optional developer convenience | `gitmap deploy-bin` / `gitmap nodes deploy agm-accounts --json` + audit mirror in `~/.gitmap/gitmap.db` | Optional |

---

## 5. `ConfigBundle` Packaging Tiers and Atomic Remote Install

### 5.1 Bundle Tier Definitions (`ConfigBundleType`)

Configuration synchronization supports three scoped ZIP bundle tiers packaged into deterministic temp filenames `agm_config_<tag>_<uuid>.zip`:

| Tier (`ConfigBundleType`) | Included Files & Directories | Use Case |
|---|---|---|
| `Accounts` (`accounts`) | `accounts.json` + recursive `accounts/` directory | Quick credential & quota sync across existing configured nodes |
| `Standard` (`standard`) | `Accounts` + `gui_config.json`, `update_settings.json`, `email_vault.db`, `email_passwords.db`, `agm-email-config.json`, `email-credentials.json` | Full workstation parity excluding cloud DB admin credentials |
| `Full` (`full`) | `Standard` + `supabase_config.json` | Complete bootstrap of a brand-new node or replacement primary server |

### 5.2 Staging, Checksum & Remote Extract Waterfall

1. **Package & Hash:** Write ZIP atomically in temp storage, skipping SQLite transient `-wal`/`-shm` journals or capturing clean snapshots where needed, then compute lowercase 64-hex SHA-256.
2. **Transfer:** Deliver archive to remote temp directory via `scp`, chunked SSH stream, or configured transport.
3. **Verify Hash Before Mutating State:** Assert SHA-256 on target host equals sender hash BEFORE unpacking over `%USERPROFILE%\.antigravity_tools` (Windows) or `~/.antigravity_tools` (Linux/macOS).
4. **Multi-Tool Extract Waterfall:**
   - **Windows:** PowerShell `Expand-Archive -Path $zip -DestinationPath $target -Force`.
   - **POSIX:** Try `unzip -o -q "$zip" -d "$target"` -> fallback `python3 -m zipfile -e "$zip" "$target"` -> fallback `tar -xf "$zip" -C "$target"`.
5. **Cleanup & Self-Preservation Guard:** Remove staged `agm_config_*.zip` immediately after extraction; if config refresh triggers instance reload/restart, enforce `detect_caller_instance_id()` self-preservation (abort with exit code `2` unless `--force`).

---

## 6. Optional GitMap Fast Path Integration

When `gitmap` IS installed locally and enabled:

1. **Binary Sync:** Dispatch `gitmap deploy-bin <target|all> --file <bin> [--force] [--json]` as documented in [31-fleet-node-update-and-gitmap-fast-path.md](../14-update/31-fleet-node-update-and-gitmap-fast-path.md).
2. **Account Sync Shortcut:** Dispatch `gitmap nodes deploy agm-accounts --json` for multi-node account replication across pre-registered cluster nodes.
3. **Audit Dual-Write:** Mirror deployment records into `~/.gitmap/gitmap.db` (Windows: `%LOCALAPPDATA%\gitmap-cli\data\gitmap.db`) alongside local `fleet_updater.db`.
4. **Strict Output Audit & Fallback:** Always check BOTH process exit code AND `inspect_deploy_bin_output`. If `gitmap` is missing from `PATH`, returns non-zero, or emits `✗` / `⊘`, automatically fall back to `scripts/deploy-gitmap.{ps1,sh}` or Path A native `scp`/chunked-SSH without losing the rollout.

---

## 7. Command Examples, Operational Suggestions & Sync Checklist

### 7.1 Concrete Command Examples

```bash
agm deploy node-win --tool agm --json

agm fleet bundle-sync --tier standard --target node-linux-02

gitmap deploy-bin all --file dist/agm-linux-amd64 --json

gitmap nodes deploy agm-accounts --json
```

### 7.2 Operational Suggestions

- **Prefer `Accounts` or `Standard` over `Full` in untrusted CI:** Keep `supabase_config.json` scoped strictly to trusted operator nodes unless provisioning new infra.
- **Stage Before Restarting Instances:** Always verify remote ZIP SHA-256 and extract completely BEFORE sending instance restart signals so crashed downloads never wipe active account files.
- **Keep Transports Independent:** Run periodic `fleet_sync.db` heartbeats over HTTP or Email so SSH-only firewall outages still keep node inventory accurate inside the `300s` threshold.

### 7.3 Blind-AI Pre-Sync Checklist & Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-FLEET-09-01` | `JsonEnvelope` wraps `FleetSyncPayload` with `version: "2.0"` and `$schema: "agm-fleet-sync-v1.0"`, parsing both `1.0.0` and markdown-fenced JSON | Serialization roundtrip test across `1.0.0` and `2.0` payloads |
| `AC-FLEET-09-02` | `ConfigBundle` tiers (`Accounts`, `Standard`, `Full`) strictly include exact tier file sets and exclude lower-privileged secrets from `Accounts` | Inspect generated `zipfile.namelist()` per tier |
| `AC-FLEET-09-03` | SHA-256 mismatch aborts extraction BEFORE writing to `.antigravity_tools` | Mutate 1 byte of staged `.zip` and assert target configs untouched |
| `AC-FLEET-09-04` | POSIX extraction falls back cleanly from `unzip` to `python3 -m zipfile` to `tar` when `unzip` is absent | Run extraction with `unzip` hidden from `PATH` |
| `AC-FLEET-09-05` | Sync works end-to-end when `gitmap` executable is missing from both hosts | Integration test with `gitmap` absent using native SCP / chunked SSH |
| `AC-FLEET-09-06` | `fleet_sync.db` initializes `FleetNodes`, `FleetInstances`, `FleetWorkspaces`, and `FleetSummaryView` in WAL mode (`ONLINE_THRESHOLD_SECS = 300`) | SQLite schema + freshness query test |
| `AC-FLEET-09-07` | Restarting caller's own IDE instance without `--force` fails with exit `2` | Caller protection unit test |
