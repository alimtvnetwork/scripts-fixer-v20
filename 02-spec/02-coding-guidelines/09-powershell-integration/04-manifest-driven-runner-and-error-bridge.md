# Manifest-Driven Runners, JSONL Error Bridge & CI Non-Interactive Rules

> **/goal** Eliminate hardcoded runner paths and interactive prompt hangs by loading `run.config.json` / `deploy-manifest.json`, bridging non-fatal diagnostics via `GITMAP_REPORT_ERRORS=json`, and banning `Read-Host` under CI mode.
> **/learn** Load shared manifests via relative paths, emit single-line JSONL records when `GITMAP_REPORT_ERRORS=json` is active, and fail fast whenever `-CI` / `-NonInteractive` encounters an interactive prompt branch.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Read deploy subdirectory names from `deploy-manifest.json` (`appSubdir`, `legacyAppSubdirs`) and project commands/ports from `run.config.json` instead of duplicating literals.
- [ ] `/learn` Implement `Write-ReportError` observing `GITMAP_REPORT_ERRORS=json` and `GITMAP_REPORT_ERRORS_FILE=<path>` so parent CLI orchestrators ingest structured failures.
- [ ] `/goal` Reject or fail fast on `Read-Host` whenever `-CI`, `$env:CI`, `$env:GITHUB_ACTIONS`, or non-interactive handles are detected.
- [ ] `/learn` Keep all manifest paths strictly repository-relative with zero drive-letter roots, user home directories, or local URI schemes.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active

---

## 1. Manifest-Driven Configuration Loading

Runners MUST separate orchestration code (`run.ps1` / `run.sh`) from project metadata:

1. **`deploy-manifest.json`** (`cli/constants/deploy-manifest.json`): Single source of truth for deployed binary directory names (`appSubdir`, `legacyAppSubdirs`, `binaryName`, `sourceRepoSubdir`), shared identically across `run.ps1`, `run.sh`, `install.sh`, and compiled binary `//go:embed` constants.
2. **`run.config.json`**: Central polyglot manifest declaring `projectName`, `stack`, `ports` (`fePort`, `bePort`), `prerequisites`, `commands`, `envFile` (`config/env.ini`), and `lowMemoryPolicy`.

### Canonical Loader Pattern

```powershell
function Import-JsonManifest {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$ManifestPath
    )

    if (-not (Test-Path -LiteralPath $ManifestPath -PathType Leaf)) {
        return $null
    }

    $raw = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8
    if ([string]::IsNullOrWhiteSpace($raw)) {
        throw "Manifest is empty: $ManifestPath"
    }

    return ($raw | ConvertFrom-Json)
}
```

### Relative Root Discovery Rule

Never hardcode workstation work directories or OS home paths inside runner scripts. Always resolve `$RepoRoot` relative to `$PSScriptRoot` (checking marker files such as `run.config.json`, `src-tauri/Cargo.toml`, or `cli/go.mod` in `$PSScriptRoot` then `$PSScriptRoot\..`), falling back to `(Get-Location).Path`.

---

## 2. Structured JSONL Error Telemetry Bridge (`GITMAP_REPORT_ERRORS=json`)

When an outer CLI (`gitmap update --report-errors json`) invokes `run.ps1` or `run.sh`, it creates a writable report path and exports two environment variables (see `cli/cmdupdate/updatereport.go`):

| Environment Variable | Value | Purpose |
|----------------------|-------|---------|
| `GITMAP_REPORT_ERRORS` | `json` | Enables JSONL telemetry emission |
| `GITMAP_REPORT_ERRORS_FILE` | `<temp-report.jsonl>` | Append target for one JSON object per line |
| `GITMAP_DEBUG_REPO_DETECT` | `1` | Enables verbose `[DETECT]` step tracing mirrored to JSONL |
| `GITMAP_QUIET` | `1` | Suppresses verbose stdout while retaining `[npm]` / error lines |

### JSONL Record Schema & PowerShell Helper

```powershell
function Write-ReportError {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Stage,

        [Parameter(Mandatory = $true)]
        [string]$Command,

        [Parameter(Mandatory = $true)]
        [int]$ExitCode,

        [Parameter(Mandatory = $true)]
        [string]$Message,

        [Parameter()]
        [hashtable]$Paths = @{}
    )

    $isJsonMode = ($env:GITMAP_REPORT_ERRORS -eq 'json')
    $reportFile = $env:GITMAP_REPORT_ERRORS_FILE
    if (-not $isJsonMode -or [string]::IsNullOrWhiteSpace($reportFile)) {
        return
    }

    $osTag = if (Test-IsWindowsHost) { 'windows' } else { 'unix' }
    $entry = [ordered]@{
        timestamp = [DateTime]::UtcNow.ToString('o')
        stage     = $Stage
        command   = $Command
        exitCode  = $ExitCode
        cwd       = (Get-Location).Path
        message   = $Message
        paths     = $Paths
        os        = $osTag
    }

    $jsonLine = ($entry | ConvertTo-Json -Compress -Depth 5)
    try {
        Add-Content -LiteralPath $reportFile -Value $jsonLine -Encoding UTF8 -ErrorAction Stop
    } catch {
        Write-Warning "Failed to append JSONL telemetry entry to '$reportFile': $($_.Exception.Message)"
    }
}
```

### Key Rules

- Every JSONL object MUST be single-line compressed (`-Compress`) so line-counting parsers (`countReportEntries`) remain exact.
- Always surface file-write failures via `Write-Warning` rather than silent `catch {}`.

---

## 3. CI `-NonInteractive` Bans on `Read-Host`

Scripts launched under `pwsh -NonInteractive`, CI runners (`CI=true`, `GITHUB_ACTIONS=true`), or parent CLI wrappers (`gitmap update`, `58-pwsh-runner-with-timeout.py`) MUST NEVER block on `Read-Host`, `$Host.UI.PromptForChoice`, or interactive `pause` calls.

### Non-Interactive Detection Helper

```powershell
function Test-IsNonInteractiveMode {
    [CmdletBinding()]
    [OutputType([bool])]
    param(
        [switch]$CI
    )

    if ($CI -or $env:CI -eq 'true' -or $env:GITHUB_ACTIONS -eq 'true') {
        return $true
    }
    if (-not [Environment]::UserInteractive -or [Console]::IsInputRedirected) {
        return $true
    }

    return $false
}
```

### Enforcement Rule

- Replace `Read-Host` conflict/confirmation menus with explicit fail-fast exits (`exit 1`) printing the exact CLI flag needed (`-ForcePull`, `-Yes`, `-Force`) whenever `Test-IsNonInteractiveMode` returns `$true`.
- Generated scripts (update handoff `.ps1` files, self-installers) MUST contain **zero** `Read-Host` calls regardless of environment variables.

---

## 4. Compliance & Review Checklists

### Pre-Commit PowerShell Checklist

- [ ] `#Requires -Version 5.1` on line 1; zero PowerShell 7-only syntax (`?:`, `??`, `&&`).
- [ ] `Set-StrictMode -Version Latest`, `$ErrorActionPreference = 'Stop'`, `$ProgressPreference = 'SilentlyContinue'`.
- [ ] UTF-8 console setup (`[Console]::OutputEncoding`) + TLS 1.2 guard (`-bor`).
- [ ] `Test-IsWindowsHost` used instead of bare `$IsWindows`.
- [ ] All native binaries routed through `Invoke-NativeCommand` (`try/finally` + `2>&1 | Out-Host` + `[int]$LASTEXITCODE`).
- [ ] Python discovery excludes `*\WindowsApps\*`.
- [ ] External runners execute scripts via temp `.ps1` `-File` with hard timeout `124`.
- [ ] `GITMAP_REPORT_ERRORS=json` emits single-line UTF-8 JSONL records.
- [ ] Zero `Read-Host` calls reachable under `-CI` / `-NonInteractive` / `IsInputRedirected`.
- [ ] Zero absolute OS paths (no drive-letter roots, OS user home paths, or local file URI schemes) and strictly UNIX LF (`\n`).

---

## 5. Cross-References

- [`../../11-powershell-integration/27-run-config-json-and-polyglot-runners.md`](../../11-powershell-integration/27-run-config-json-and-polyglot-runners.md) — Full `run.config.json` schema & polyglot examples
- [`../../11-powershell-integration/28-gitmap-delegate-and-structured-jsonl-errors.md`](../../11-powershell-integration/28-gitmap-delegate-and-structured-jsonl-errors.md) — GitMap delegation + `errors.db` bridge
- [`../../13-generic-cli/22-self-update-gold-standard.md`](../../13-generic-cli/22-self-update-gold-standard.md) — Non-interactive handoff rules
