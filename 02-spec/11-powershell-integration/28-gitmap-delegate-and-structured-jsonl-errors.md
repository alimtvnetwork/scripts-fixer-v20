# GitMap Optional Delegation, Structured JSONL Errors & Legacy `09-`/`25-` Notes

> **/goal** Enable PowerShell runners and fleet deployment scripts to optionally accelerate operations via `gitmap aum` / `gitmap deploy-bin` / `gitmap cluster` while retaining full native PowerShell/OpenSSH fallback, and unify structured JSONL error bridging into `errors.db`.
> **/learn** Probe `Get-Command gitmap` before delegating, fall back cleanly when GitMap is absent, emit single-line JSONL records via `GITMAP_REPORT_ERRORS=json`, and treat `09-multi-site-deployment.md` as canonical over preserved alias `25-multi-site-deployment.md`.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Probe `[bool](Get-Command 'gitmap' -ErrorAction SilentlyContinue)` before calling `gitmap aum`, `gitmap deploy-bin`, `gitmap ssh`, or `gitmap cluster`.
- [ ] `/learn` Provide a native PowerShell / OpenSSH / `local-install.ps1` fallback path whenever GitMap is not installed on the target host.
- [ ] `/goal` Emit `GITMAP_REPORT_ERRORS=json` JSONL records from every non-fatal runner failure so `errors.db` (`InternalErrorRecord`) captures full stage/command/path context.
- [ ] `/learn` Preserve both `09-multi-site-deployment.md` and `25-multi-site-deployment.md` without deleting either file while routing new references to `09-multi-site-deployment.md`.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active

---

## 1. Optional GitMap Delegation Pattern (With Native Fallback)

Repositories MUST remain runnable on clean workstations and CI runners where `gitmap` is not installed. At the same time, when `gitmap` is available on `PATH`, PowerShell scripts unlock faster dependency installation, parallel cluster deployment, SSH reachability checks, and 7-Gate Scorecard telemetry (grounded in `scripts/gitmap-delegate-deploy.ps1`).

### Decision Flow

```text
  PowerShell Orchestrator
     │
     ├─► $hasGitMap = [bool](Get-Command 'gitmap' -ErrorAction SilentlyContinue)
     │
     ├── [$hasGitMap = $true]
     │     ├─ Tooling install   ─► gitmap aum install
     │     ├─ Binary fleet sync ─► gitmap deploy-bin <target> --tool ...
     │     ├─ SSH preflight     ─► gitmap ssh check <node>
     │     └─ Cluster script    ─► gitmap cluster run-script <node> <script> <args>
     │
     └── [$hasGitMap = $false]  (Native Fallback — Always Works)
           ├─ Tooling install   ─► .\local-install.ps1  /  ./local-install.sh
           ├─ Binary fleet sync ─► scp + pwsh/ssh atomic swap (deploy-agm.ps1)
           ├─ SSH preflight     ─► Test-Connection / ssh -o BatchMode=yes ...
           └─ Cluster script    ─► ssh <node> "pwsh -NoProfile -NonInteractive -File ..."
```

### Copyable Delegation & Fallback Helper

```powershell
function Invoke-FleetDeployOrFallback {
    [CmdletBinding()]
    [OutputType([int])]
    param(
        [Parameter(Mandatory = $true)]
        [string]$TargetNode,

        [Parameter(Mandatory = $true)]
        [string]$DeployScriptPath,

        [Parameter()]
        [string[]]$ScriptArgs = @(),

        [Parameter()]
        [switch]$UseDeployBin,

        [Parameter()]
        [switch]$SkipPing
    )

    $hasGitMap = [bool](Get-Command 'gitmap' -ErrorAction SilentlyContinue)

    if (-not $SkipPing -and $TargetNode -notin @('localhost', '127.0.0.1', '.')) {
        $isReachable = $false
        if ($hasGitMap) {
            $pingCode = Invoke-NativeCommand -Executable 'gitmap' -Arguments @('ssh', 'check', $TargetNode) -QuietMode
            $isReachable = ($pingCode -eq 0)
        }
        if (-not $isReachable) {
            $isReachable = Test-Connection -ComputerName $TargetNode -Count 1 -Quiet -ErrorAction SilentlyContinue
        }
        if (-not $isReachable) {
            Write-Error "Target node '$TargetNode' unreachable via GitMap SSH and ICMP."
            return 1
        }
    }

    if ($hasGitMap -and $UseDeployBin) {
        $binArgs = @('deploy-bin', $TargetNode) + $ScriptArgs
        return (Invoke-NativeCommand -Executable 'gitmap' -Arguments $binArgs)
    }

    if ($hasGitMap) {
        $clusterArgs = @('cluster', 'run-script', $TargetNode, $DeployScriptPath) + $ScriptArgs
        return (Invoke-NativeCommand -Executable 'gitmap' -Arguments $clusterArgs)
    }

    $sshCmd = "pwsh -NoProfile -NonInteractive -ExecutionPolicy Bypass -File `"$DeployScriptPath`" $($ScriptArgs -join ' ')"
    return (Invoke-NativeCommand -Executable 'ssh' -Arguments @($TargetNode, $sshCmd))
}
```

### 7-Gate Scorecard Parsing (`VG-01` .. `VG-07`)

When `gitmap cluster run-script` or native SSH streams remote deployment gates back to PowerShell, aggregate results cleanly via `[ordered]@{}` without regex fragility:

```powershell
function Get-SevenGateScorecard {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$OutputLines
    )

    $rawText = $OutputLines -join "`n"
    $gates = [ordered]@{
        'VG-01' = $false
        'VG-02' = $false
        'VG-03' = $false
        'VG-04' = $false
        'VG-05' = $false
        'VG-06' = $false
        'VG-07' = $false
    }

    foreach ($gateId in @($gates.Keys)) {
        if ($rawText -match "\[PASS\]\s+$gateId") {
            $gates[$gateId] = $true
        }
    }

    return $gates
}
```

---

## 2. Structured JSONL Error Telemetry & `errors.db` Bridge

Parent CLIs (`gitmap update --report-errors json`, `gitmap cmdupdate/updatereport.go`) spawn `run.ps1` / `run.sh` with:

- `GITMAP_REPORT_ERRORS=json`
- `GITMAP_REPORT_ERRORS_FILE=<temp-dir>/gitmap-update-errors-<timestamp>.jsonl`
- `GITMAP_DEBUG_REPO_DETECT=1` (optional)

### End-to-End Ingestion Pipeline

```text
  run.ps1 (Write-ReportError) / run.sh (write_report_error)
     │  appends 1 compressed JSON line per failure/detect event
     ▼
  $env:GITMAP_REPORT_ERRORS_FILE (*.jsonl)
     │  parsed post-run by Go orchestrator (updatereport.go -> countReportEntries)
     ▼
  gitmap-errors.db / .gitmap/errors.db  (InternalErrorRecord)
     │  inspected via `gitmap errors` / `gitmap error-details` / `gitmap errors --last`
```

### JSONL Payload Contract

```json
{"timestamp":"2026-11-29T14:30:00.0000000Z","stage":"docs-npm-build","command":"npm run build","exitCode":1,"cwd":"repo-root","message":"npm run build did not produce dist/ output","paths":{"expectedDist":"dist","packageJson":"package.json"},"os":"windows"}
```

| Field | Type | Description |
|-------|------|-------------|
| `timestamp` | string | UTC ISO-8601 (`[DateTime]::UtcNow.ToString('o')` / `date -u +%Y-%m-%dT%H:%M:%SZ`) |
| `stage` | string | Logical step (`toolchain-preflight`, `docs-npm-install`, `docs-npm-build`, `repo-detect`, `deploy-copy`) |
| `command` | string | Exact command or check identifier executed |
| `exitCode` | integer | Native scalar `$LASTEXITCODE` (`0` for `repo-detect` info traces) |
| `cwd` | string | Working directory at failure point (redact secrets before emitting) |
| `message` | string | Human-readable failure summary |
| `paths` | object | Contextual key-value map (`detail`, `level`, `expectedDist`, `packageJson`) |
| `os` | string | `'windows'` or `'unix'` |

---

## 3. Non-Destructive Cross-Reference Note on Legacy `09-` & `25-` Duplicates

Within `02-spec/11-powershell-integration/`, two historical specification files contain the same WordPress multi-site deployment specification (`wpPlugins.sites` Base64 credentials and `run.ps1 -uas` flow):

- **Canonical Earlier Entry:** [`09-multi-site-deployment.md`](./09-multi-site-deployment.md)
- **Preserved Sequence Alias:** [`25-multi-site-deployment.md`](./25-multi-site-deployment.md)

**Policy:** Per the strictly additive, zero-deletion invariant, **neither file is removed**. All new specifications and cross-references point to `09-multi-site-deployment.md` as the primary authoritative document while `25-multi-site-deployment.md` remains intact so existing external links and checklists never break.

---

## 4. Cross-References

- [`26-cross-platform-pwsh-and-native-command-safety.md`](./26-cross-platform-pwsh-and-native-command-safety.md) — Core wrappers & timeout guards
- [`27-run-config-json-and-polyglot-runners.md`](./27-run-config-json-and-polyglot-runners.md) — Polyglot `run.config.json` runners
- [`09-multi-site-deployment.md`](./09-multi-site-deployment.md) — Canonical WordPress multi-site deployment spec
- [`02-coding-guidelines/09-powershell-integration/04-manifest-driven-runner-and-error-bridge.md`](../02-coding-guidelines/09-powershell-integration/04-manifest-driven-runner-and-error-bridge.md) — Normative error bridge & CI guidelines
