# Native Command Safety, Python Stub Filtering & Timeout Execution

> **/goal** Prevent false-positive `NativeCommandError` crashes, eliminate Microsoft Store `WindowsApps` Python stub traps, and guarantee bounded PowerShell execution with exit code `124` timeouts.
> **/learn** Wrap all native executables in `try/finally` `$ErrorActionPreference = 'Continue'` blocks returning scalar `[int]$LASTEXITCODE`, exclude `*\WindowsApps\*` from Python resolution, and run dynamic scripts via temp `.ps1` `-File` execution.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Wrap `git`, `cargo`, `npm`, `go`, `python`, `7z`, and `gh` calls inside `Invoke-NativeCommand` (`try/finally` restoring `$ErrorActionPreference`).
- [ ] `/learn` Pipe foreground native output through `2>&1 | Out-Host` (or `*>&1 | Out-Null` in quiet mode) so stdout lines never corrupt `[int]` return values.
- [ ] `/goal` Filter `Get-Command` candidates with `$_.CommandType -eq 'Application' -and $_.Source -notlike '*\WindowsApps\*'` before invoking Python.
- [ ] `/learn` Execute dynamic PowerShell from Python/Go/Rust via temporary `.ps1` files with `-NoProfile -NonInteractive -ExecutionPolicy Bypass -File` and hard timeout (`124`), never unescaped `-Command`.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active

---

## 1. The `NativeCommandError` Trap & Mandatory `try/finally` Wrapper

Many native CLIs (`git`, `cargo`, `go`, `npm`, `7z`, `gh`) emit normal progress diagnostics (`git pull` branch updates, `go: downloading ...`, `npm warn ...`) to **stderr** even when succeeding with exit code `0`.

When `$ErrorActionPreference = 'Stop'` is active globally in Windows PowerShell 5.1 (or `pwsh` 7.4+ with `$PSNativeCommandUseErrorActionPreference = $true`), redirecting `2>&1` or receiving stderr output causes PowerShell to wrap the stderr line in an `ErrorRecord` and throw a terminating `NativeCommandError` (`RemoteException`) — **aborting a healthy build**.

### The Canonical Native Command Wrapper

```powershell
function Invoke-NativeCommand {
    [CmdletBinding()]
    [OutputType([int])]
    param(
        [Parameter(Mandatory = $true)]
        [string]$FilePath,

        [Parameter()]
        [string[]]$ArgumentList = @(),

        [Parameter()]
        [switch]$Quiet
    )

    $prevEap = $ErrorActionPreference
    $hasNativePref = $null -ne (Get-Variable -Name 'PSNativeCommandUseErrorActionPreference' -ErrorAction SilentlyContinue)
    $prevNativePref = if ($hasNativePref) { $PSNativeCommandUseErrorActionPreference } else { $false }

    $ErrorActionPreference = 'Continue'
    if ($hasNativePref) {
        $PSNativeCommandUseErrorActionPreference = $false
    }

    $exitCode = 0
    try {
        if ($Quiet) {
            & $FilePath @ArgumentList *>&1 | Out-Null
        } else {
            & $FilePath @ArgumentList 2>&1 | Out-Host
        }
        $exitCode = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prevEap
        if ($hasNativePref) {
            $PSNativeCommandUseErrorActionPreference = $prevNativePref
        }
    }

    if ($null -eq $exitCode) {
        $exitCode = 0
    }

    return [int]$exitCode
}
```

### Critical Invariants

1. **Always restore in `finally {}`**: Even on Ctrl-C or unexpected exception, `$ErrorActionPreference` MUST return to `'Stop'`.
2. **Always pipe to `Out-Host` (or `Out-Null`)**: Without `Out-Host`, every line written by the native binary enters the PowerShell function's output stream, turning `return $exitCode` into an `Object[]` (`string[] + int`) and breaking downstream `[int]` typed parameters.
3. **Always coerce `[int]$exitCode`**: Coalescing `$null` to `0` and casting `[int]` ensures callers always receive a scalar integer.
4. **Capturable variant**: When output lines must be inspected (e.g., `git pull` conflict detection), assign `$lines = & $FilePath @ArgumentList 2>&1` inside the same `try/finally` block and explicitly `return` a hashtable or `[PSCustomObject]@{ ExitCode = [int]$exitCode; Lines = @($lines) }`.

---

## 2. Python Discovery Excluding Windows Store Stubs (`*\WindowsApps\*`)

Windows 10/11 ships zero-byte App Execution Aliases (`python.exe`, `python3.exe`) inside `%LOCALAPPDATA%\Microsoft\WindowsApps\`. Invoking those stubs launches the Microsoft Store GUI or exits with `9009` / `49`, hanging or breaking automation scripts.

```powershell
function Resolve-PythonExecutable {
    [CmdletBinding()]
    param()

    foreach ($candidate in @('python', 'python3', 'py')) {
        $found = Get-Command $candidate -All -ErrorAction SilentlyContinue |
            Where-Object {
                $_.CommandType -eq 'Application' -and
                $_.Source -notlike '*\WindowsApps\*'
            } |
            Select-Object -First 1

        if ($null -eq $found) {
            continue
        }

        $prefixArgs = if ($candidate -eq 'py') { @('-3') } else { @() }
        return [PSCustomObject]@{
            Executable = $found.Source
            PrefixArgs = $prefixArgs
        }
    }

    return $null
}
```

### Invocation Pattern

```powershell
$pyInfo = Resolve-PythonExecutable
if ($null -eq $pyInfo) {
    Write-Error "Python 3 is required. Install Python 3 (excluding Microsoft Store stubs) and retry."
    exit 1
}

$allArgs = @() + $pyInfo.PrefixArgs + @($ScriptPath) + $ScriptArgs
$exitCode = Invoke-NativeCommand -FilePath $pyInfo.Executable -ArgumentList $allArgs
exit $exitCode
```

For Go/Rust callers locating Python on Windows, apply the identical `WindowsApps` exclusion rule (see `02-spec/13-generic-cli/26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md`).

---

## 3. Temp-`.ps1` File Execution & Timeout Watchdog (`exit 124`)

Passing multi-line PowerShell snippets via `-Command "..."` from Python, Go, or Rust fails due to `$var` double-interpolation, nested quote corruption, and hanging background prompts without timeouts.

Every external orchestrator executing PowerShell snippets MUST write a temporary `.ps1` script and execute it via `-File` under a hard timeout (reference implementation: `03-ai-scripts/58-pwsh-runner-with-timeout.py`):

| Flag / Contract | Value | Rationale |
|-----------------|-------|-----------|
| Binary lookup order | `pwsh` -> `powershell` -> `powershell.exe` | Prefers PowerShell 7+ across OSes, falls back to PS 5.1 on Windows |
| Required flags | `-NoProfile -NonInteractive -ExecutionPolicy Bypass -File <path>` | Isolates user `$PROFILE`, blocks interactive prompts, prevents quoting bugs |
| Temp file extension | `.ps1` in OS temp dir (`tempfile.gettempdir()`) | Required by `-File`; cleaned up unconditionally in `finally {}` |
| Encoding | UTF-8 (`encoding="utf-8"`, LF `\n`) | Safe cross-platform parsing |
| Timeout exit code | `124` | Matches POSIX `timeout(1)` contract when `subprocess.TimeoutExpired` fires |

### Minimal Reference Pattern (Python)

```python
def run_pwsh_with_timeout(command: str, timeout_sec: int = 15) -> int:
    pwsh_bin = shutil.which("pwsh") or shutil.which("powershell") or "powershell.exe"
    fd, script_path = tempfile.mkstemp(prefix="pwsh_guard_", suffix=".ps1")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(command.rstrip() + "\n")
        proc = subprocess.run(
            [pwsh_bin, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True,
            text=True,
            timeout=timeout_sec,
            check=False,
        )
        return proc.returncode
    except subprocess.TimeoutExpired:
        return 124
    finally:
        if os.path.exists(script_path):
            os.remove(script_path)
```

---

## 4. Cross-References

- [`02-engine-compatibility-and-strict-mode.md`](./02-engine-compatibility-and-strict-mode.md) — Engine baseline and strict mode setup
- [`04-manifest-driven-runner-and-error-bridge.md`](./04-manifest-driven-runner-and-error-bridge.md) — Manifest schema, JSONL error reporting, and CI guards
- [`../../11-powershell-integration/26-cross-platform-pwsh-and-native-command-safety.md`](../../11-powershell-integration/26-cross-platform-pwsh-and-native-command-safety.md) — Full helper templates
