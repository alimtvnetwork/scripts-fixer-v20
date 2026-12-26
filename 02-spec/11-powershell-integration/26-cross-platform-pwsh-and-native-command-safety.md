# Cross-Platform `pwsh` Compatibility & Native Command Safety

> **/goal** Provide production-tested, copyable PowerShell helper functions and Python watchdog runners derived from real Antigravity-Manager (`scripts/deploy.ps1`, `scripts/deploy-gitlab.ps1`, `scripts/deploy-agm.ps1`) and GitMap (`run.ps1`, `03-ai-scripts/58-pwsh-runner-with-timeout.py`) implementations.
> **/learn** Enforce `#Requires -Version 5.1`, strict mode, UTF-8 encoding, TLS 1.2, `NativeCommandError` isolation via `try/finally`, `*\WindowsApps\*` Python stub filtering, and temp-`.ps1` `-File` execution with exit code `124` timeout enforcement.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Copy the preamble (`#Requires -Version 5.1`, `Set-StrictMode -Version Latest`, `$ErrorActionPreference = 'Stop'`, UTF-8, TLS 1.2) into every new `.ps1` script.
- [ ] `/learn` Route every native executable (`git`, `cargo`, `go`, `npm`, `python`, `7z`, `taskkill`) through `Invoke-NativeCommand` or `Invoke-NativeCommandCapture`.
- [ ] `/goal` Resolve Python via `Resolve-Python3Executable`, excluding `*\WindowsApps\*` Store stubs and handling `py -3`.
- [ ] `/learn` Invoke PowerShell from Python/Go/Rust orchestrators via temporary `.ps1` files (`-NoProfile -NonInteractive -ExecutionPolicy Bypass -File`) with hard timeout exit `124`.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active

---

## 1. Architecture Overview

Production CLI and desktop repositories bridge three execution layers:

```text
  Orchestrator (Python / Go / Rust)
     │  writes temp script -> invokes `pwsh -NoProfile -NonInteractive -ExecutionPolicy Bypass -File <tmp>.ps1`
     │  timeout watchdog -> returns 124 on subprocess.TimeoutExpired
     ▼
  PowerShell Wrapper (PS 5.1 or pwsh 7+)
     │  1. Strict Mode + UTF-8 + TLS 1.2 + Test-IsWindowsHost
     │  2. Resolve-RepoRootFromCandidates (relative markers, zero hardcoded drive paths)
     │  3. Resolve-Python3Executable (filters out *\WindowsApps\*)
     │  4. Invoke-NativeCommand (try/finally ErrorActionPreference='Continue' + 2>&1 | Out-Host)
     ▼
  Target Toolchain / Polyglot Engine (cargo, go, npm, python, 7z)
```

---

## 2. Schemas & Typed Classes

### 2.1 PowerShell Runtime Classes (`NativeCommandResult` & `RunnerEnvironmentConfig`)

```powershell
class NativeCommandResult {
    [int]$ExitCode
    [string[]]$OutputLines
    [double]$ElapsedSeconds
    [bool]$IsSuccess

    NativeCommandResult([int]$code, [string[]]$lines, [double]$elapsed) {
        $this.ExitCode = $code
        $this.OutputLines = $lines
        $this.ElapsedSeconds = $elapsed
        $this.IsSuccess = ($code -eq 0)
    }
}

class RunnerEnvironmentConfig {
    [string]$RepoRoot
    [string]$PythonExecutable
    [string[]]$PythonPrefixArgs
    [bool]$IsWindowsHost
    [bool]$IsNonInteractive
    [bool]$IsQuiet
}
```

### 2.2 Python Timeout Execution Config (`PwshExecutionConfig`)

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class PwshExecutionConfig:
    """Configuration contract for bounded PowerShell script invocation."""

    timeout_seconds: int = 15
    is_non_interactive: bool = True
    is_no_profile: bool = True
    execution_policy: str = "Bypass"
    timeout_exit_code: int = 124
```

---

## 3. Complete Copyable PowerShell Helper Library

Save or dot-source these helpers identically in both thin wrappers (AGM `scripts/deploy.ps1`, `scripts/deploy-gitlab.ps1`) and full pipeline scripts (GitMap `run.ps1`):

```powershell
#Requires -Version 5.1
[CmdletBinding()]
param(
    [switch]$Force,
    [switch]$Quiet,
    [switch]$CI
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

function Initialize-RunnerSession {
    [CmdletBinding()]
    param()

    $utf8NoBom = [System.Text.UTF8Encoding]::new($false)
    $script:OutputEncoding = $utf8NoBom
    try {
        if (-not [Console]::IsOutputRedirected) {
            [Console]::OutputEncoding = $utf8NoBom
        }
        [Console]::InputEncoding = $utf8NoBom
    } catch {
        Write-Verbose "Console encoding update skipped: $($_.Exception.Message)"
    }

    try {
        $tls12 = [System.Net.SecurityProtocolType]::Tls12
        if (([System.Net.ServicePointManager]::SecurityProtocol -band $tls12) -eq 0) {
            [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor $tls12
        }
    } catch {
        Write-Verbose "TLS 1.2 negotiation skipped: $($_.Exception.Message)"
    }
}

function Test-IsWindowsHost {
    [CmdletBinding()]
    [OutputType([bool])]
    param()

    $winVar = Get-Variable -Name 'IsWindows' -ErrorAction SilentlyContinue
    if ($null -ne $winVar) {
        return [bool]$winVar.Value
    }
    if ($PSVersionTable.PSEdition -eq 'Desktop') {
        return $true
    }

    return ([System.Environment]::OSVersion.Platform -eq [System.PlatformID]::Win32NT)
}

function Resolve-RepoRootFromCandidates {
    [CmdletBinding()]
    [OutputType([string])]
    param(
        [Parameter(Mandatory = $true)]
        [string]$BaseScriptDir,

        [Parameter()]
        [string[]]$MarkerFiles = @('run.config.json', 'src-tauri/Cargo.toml', 'cli/go.mod', 'package.json')
    )

    $candidates = @(
        $BaseScriptDir,
        (Join-Path $BaseScriptDir '..')
    )

    foreach ($dir in $candidates) {
        if (-not (Test-Path -LiteralPath $dir -PathType Container)) {
            continue
        }
        foreach ($marker in $MarkerFiles) {
            $probe = Join-Path $dir $marker
            if (Test-Path -LiteralPath $probe) {
                return (Resolve-Path -LiteralPath $dir).Path
            }
        }
    }

    return (Get-Location).Path
}

function Resolve-Python3Executable {
    [CmdletBinding()]
    param()

    foreach ($candidate in @('python', 'python3', 'py')) {
        $cmd = Get-Command $candidate -All -ErrorAction SilentlyContinue |
            Where-Object {
                $_.CommandType -eq 'Application' -and
                $_.Source -notlike '*\WindowsApps\*'
            } |
            Select-Object -First 1

        if ($null -eq $cmd) {
            continue
        }

        $prefix = if ($candidate -eq 'py') { @('-3') } else { @() }
        return [PSCustomObject]@{
            Executable = $cmd.Source
            PrefixArgs = $prefix
        }
    }

    return $null
}

function Invoke-NativeCommand {
    [CmdletBinding()]
    [OutputType([int])]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Executable,

        [Parameter()]
        [string[]]$Arguments = @(),

        [Parameter()]
        [switch]$QuietMode
    )

    $prevEap = $ErrorActionPreference
    $hasNativeVar = $null -ne (Get-Variable -Name 'PSNativeCommandUseErrorActionPreference' -ErrorAction SilentlyContinue)
    $prevNative = if ($hasNativeVar) { $PSNativeCommandUseErrorActionPreference } else { $false }

    $ErrorActionPreference = 'Continue'
    if ($hasNativeVar) {
        $PSNativeCommandUseErrorActionPreference = $false
    }

    $exitCode = 0
    try {
        if ($QuietMode) {
            & $Executable @Arguments *>&1 | Out-Null
        } else {
            & $Executable @Arguments 2>&1 | Out-Host
        }
        $exitCode = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prevEap
        if ($hasNativeVar) {
            $PSNativeCommandUseErrorActionPreference = $prevNative
        }
    }

    if ($null -eq $exitCode) {
        $exitCode = 0
    }

    return [int]$exitCode
}

function Invoke-NativeCommandCapture {
    [CmdletBinding()]
    [OutputType([NativeCommandResult])]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Executable,

        [Parameter()]
        [string[]]$Arguments = @()
    )

    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    $prevEap = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $captured = @()
    $exitCode = 0

    try {
        $raw = & $Executable @Arguments 2>&1
        $exitCode = $LASTEXITCODE
        $captured = @($raw | ForEach-Object { "$_" })
    } finally {
        $ErrorActionPreference = $prevEap
        $sw.Stop()
    }

    if ($null -eq $exitCode) {
        $exitCode = 0
    }

    return [NativeCommandResult]::new([int]$exitCode, $captured, $sw.Elapsed.TotalSeconds)
}

function Stop-TargetProcessesGracefully {
    [CmdletBinding()]
    [OutputType([bool])]
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$ProcessNames,

        [Parameter()]
        [int]$GraceSeconds = 3,

        [Parameter()]
        [int]$SettleMilliseconds = 1000
    )

    $active = @(Get-Process -Name $ProcessNames -ErrorAction SilentlyContinue)
    if ($active.Count -eq 0) {
        return $true
    }

    if (Test-IsWindowsHost) {
        $killArgs = @()
        foreach ($name in $ProcessNames) {
            $exe = if ($name.EndsWith('.exe')) { $name } else { "$name.exe" }
            $killArgs += @('/im', $exe)
        }
        $killArgs += '/t'
        [void](Invoke-NativeCommand -Executable 'taskkill.exe' -Arguments $killArgs -QuietMode)
    } else {
        foreach ($name in $ProcessNames) {
            [void](Invoke-NativeCommand -Executable 'pkill' -Arguments @('-TERM', '-x', $name) -QuietMode)
        }
    }

    $deadline = [DateTime]::UtcNow.AddSeconds($GraceSeconds)
    while ([DateTime]::UtcNow -lt $deadline) {
        Start-Sleep -Milliseconds 400
        $remaining = @(Get-Process -Name $ProcessNames -ErrorAction SilentlyContinue)
        if ($remaining.Count -eq 0) {
            Start-Sleep -Milliseconds $SettleMilliseconds
            return $true
        }
    }

    if (Test-IsWindowsHost) {
        $forceArgs = @('/f')
        foreach ($name in $ProcessNames) {
            $exe = if ($name.EndsWith('.exe')) { $name } else { "$name.exe" }
            $forceArgs += @('/im', $exe)
        }
        $forceArgs += '/t'
        [void](Invoke-NativeCommand -Executable 'taskkill.exe' -Arguments $forceArgs -QuietMode)
    } else {
        foreach ($name in $ProcessNames) {
            [void](Invoke-NativeCommand -Executable 'pkill' -Arguments @('-KILL', '-x', $name) -QuietMode)
        }
    }

    Start-Sleep -Milliseconds $SettleMilliseconds
    $stillAlive = @(Get-Process -Name $ProcessNames -ErrorAction SilentlyContinue)
    return ($stillAlive.Count -eq 0)
}
```

---

## 4. Python Thin Wrapper Pattern (`deploy.ps1` / `deploy-gitlab.ps1`)

PowerShell scripts serving as ergonomic CLI front-ends for cross-platform Python engines (e.g., AGM `scripts/deploy.ps1` -> `03-ai-scripts/58-smart-build-and-deploy.py`) MUST remain thin argument translators:

1. Validate `Test-Path -LiteralPath $PyScript` before resolving Python.
2. Discover Python via `Resolve-Python3Executable` (ignoring `*\WindowsApps\*`).
3. Translate PowerShell switches (`-Force`, `-LowMem`, `-CliOnly`, `-CheckOnly`, `-TargetNode`, `-DeployRepoDir`, `-SshKeyPath`) into canonical CLI flags (`--force`, `--lowmem`, `--cli-only`, `--check-only`, `--node`, `--deploy-repo-dir`, `--ssh-key`).
4. Execute inside `Push-Location $RepoRoot` / `try { ... } finally { Pop-Location }` and preserve `exit $LASTEXITCODE`.

---

## 5. Temp-`.ps1` Timeout Runner (`03-ai-scripts/58-pwsh-runner-with-timeout.py`)

When an AI agent, test suite, or Python orchestrator executes arbitrary PowerShell blocks:

```python
import os
import shutil
import subprocess
import tempfile
import time


def find_powershell_binary() -> str:
    """Prefer cross-platform pwsh, then Windows powershell."""
    return shutil.which("pwsh") or shutil.which("powershell") or "powershell.exe"


def run_pwsh_script_file(script_path: str, timeout_seconds: int = 15) -> int:
    """Run an existing .ps1 file with non-interactive bypass and hard timeout 124."""
    pwsh_bin = find_powershell_binary()
    cmd = [
        pwsh_bin,
        "-NoProfile",
        "-NonInteractive",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        script_path,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_seconds, check=False)
        if proc.stdout:
            print(proc.stdout.strip())
        if proc.stderr:
            print(proc.stderr.strip())
        return proc.returncode
    except subprocess.TimeoutExpired:
        return 124


def run_pwsh_inline_via_temp(command: str, timeout_seconds: int = 15) -> int:
    """Materialize PowerShell snippet to temp .ps1 so $variables never pre-expand."""
    temp_path = os.path.join(tempfile.gettempdir(), f"pwsh_runner_{os.getpid()}_{int(time.time() * 1000)}.ps1")
    try:
        with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(command + "\n")
        return run_pwsh_script_file(temp_path, timeout_seconds=timeout_seconds)
    finally:
        if os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except OSError:
                pass
```

---

## 6. Worked Samples

### Sample A — Thin Python Delegation Invocation (`scripts/deploy.ps1`)

```powershell
Initialize-RunnerSession
$repoRoot = Resolve-RepoRootFromCandidates -BaseScriptDir $PSScriptRoot
$pyInfo = Resolve-Python3Executable
if ($null -eq $pyInfo) {
    Write-Error "Python 3 not found (excluding WindowsApps stubs)."
    exit 1
}

$pyArgs = @() + $pyInfo.PrefixArgs + @((Join-Path $repoRoot '03-ai-scripts/58-smart-build-and-deploy.py'), '--deploy', '--node', 'current')
if ($Force) { $pyArgs += '--force' }

Push-Location $repoRoot
try {
    $code = Invoke-NativeCommand -Executable $pyInfo.Executable -Arguments $pyArgs -QuietMode:$Quiet
    exit $code
} finally {
    Pop-Location
}
```

### Sample B — Timeout Guard Output (`exit 124`)

```text
=== PowerShell Execution Guard ===
Engine:  pwsh
Script:  <temp>/pwsh_runner_14208_1764422400123.ps1
Timeout: 15s

[STDERR] Timeout: Command exceeded 15s hard limit (elapsed: 15.02s)
Exit Code: 124
```

---

## 7. Cross-References

- [`02-coding-guidelines/09-powershell-integration/02-engine-compatibility-and-strict-mode.md`](../02-coding-guidelines/09-powershell-integration/02-engine-compatibility-and-strict-mode.md) — Engine baseline rules
- [`02-coding-guidelines/09-powershell-integration/03-native-command-and-python-invocation.md`](../02-coding-guidelines/09-powershell-integration/03-native-command-and-python-invocation.md) — Native command & stub filtering standards
- [`27-run-config-json-and-polyglot-runners.md`](./27-run-config-json-and-polyglot-runners.md) — `run.config.json` polyglot runners
