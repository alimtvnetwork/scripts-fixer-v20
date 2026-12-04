# PowerShell Engine Compatibility, Strict Mode, Encoding & TLS Standards

> **/goal** Guarantee every PowerShell script executes deterministically across Windows PowerShell 5.1 (`powershell.exe`) and cross-platform PowerShell Core (`pwsh` 7+) on Windows, Linux, and macOS.
> **/learn** Enforce `#Requires -Version 5.1`, `Set-StrictMode -Version Latest`, UTF-8 console encoding, TLS 1.2 negotiation, safe `$IsWindows` probing, and positive boolean naming.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Place `#Requires -Version 5.1` on line 1 (written without a space after `#` so PowerShell parses the directive and Markdown heading checks remain clean).
- [ ] `/learn` Enable `Set-StrictMode -Version Latest`, `$ErrorActionPreference = 'Stop'`, and `$ProgressPreference = 'SilentlyContinue'` immediately after `param(...)`.
- [ ] `/goal` Configure `[Console]::OutputEncoding`, `[Console]::InputEncoding`, and `$OutputEncoding` to UTF-8 without throwing on headless redirected streams.
- [ ] `/learn` Guard TLS 1.2 explicitly for `.NET Framework 4.x` (`powershell.exe` 5.1) web calls and check OS platform via a strict-mode-safe helper instead of bare `$IsWindows`.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active

---

## 1. Dual-Engine Baseline (PS 5.1 & `pwsh` 7+)

Production repositories operate on developer workstations running PowerShell 7+ (`pwsh`), Windows Server/CI images shipping Windows PowerShell 5.1 (`powershell.exe`), and Linux/macOS agents running `pwsh`. Every script MUST honor both engines without syntax breakage:

| Requirement | Windows PowerShell 5.1 | PowerShell 7+ (`pwsh`) | Required Practice |
|-------------|------------------------|------------------------|-------------------|
| Minimum version header | Enforced (`5.1.x`) | Enforced (`7.x`) | `#Requires -Version 5.1` on line 1 |
| Strict variable checks | Supported | Supported | `Set-StrictMode -Version Latest` |
| Ternary operator (`a ? b : c`) | **Syntax error** | Supported | **FORBIDDEN** — use `if (...) { ... } else { ... }` |
| Null-coalescing (`??`, `??=`) | **Syntax error** | Supported | **FORBIDDEN** — use explicit `$null -eq $val` guards |
| Pipeline chain (`&&`, `\|\|`) | **Syntax error** | Supported | **FORBIDDEN** — use `$LASTEXITCODE` checks |
| Default TLS protocol | TLS 1.0/1.1 unless set | OS default (TLS 1.2+) | Explicitly enable `[Net.SecurityProtocolType]::Tls12` |
| Automatic OS variables | `$IsWindows` is **unset** | `$IsWindows` is built-in | Use `Test-IsWindowsHost` guard helper |

> **Directive Syntax Note:** PowerShell parses `#Requires -Version 5.1` (no space between `#` and `Requires`) as an official runtime version constraint. Always write `#Requires` without an internal space.

---

## 2. Strict Mode, Error Action & Progress Suppression

After the optional comment-based help block and `[CmdletBinding()] param(...)`, every script MUST initialize execution policy guards in exact order:

```powershell
#Requires -Version 5.1
[CmdletBinding()]
param(
    [switch]$Force,
    [switch]$CI
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
```

### Why Each Guard Is Mandatory

1. **`Set-StrictMode -Version Latest`**: Immediately raises errors for uninitialized variables, nonexistent object properties, and improper function call syntax (`Fn(a, b)` instead of `Fn -A a -B b`).
2. **`$ErrorActionPreference = 'Stop'`**: Ensures cmdlet errors (`Test-Path`, `Get-Content`, `Copy-Item`, `ConvertFrom-Json`) abort or enter `try/catch` instead of silently continuing with corrupt state. (Native binaries require an explicit `try/finally` wrapper covered in [`03-native-command-and-python-invocation.md`](./03-native-command-and-python-invocation.md).)
3. **`$ProgressPreference = 'SilentlyContinue'`**: Eliminates PowerShell 5.1's massive performance penalty in `Invoke-WebRequest` and `Expand-Archive` caused by synchronous console progress bar redraws, and prevents ANSI progress clutter in CI logs.

---

## 3. UTF-8 Console & Stream Encoding

Windows PowerShell 5.1 defaults `[Console]::OutputEncoding` to the legacy OEM code page (e.g., `IBM437` / `GBK`) and `$OutputEncoding` to US-ASCII, corrupting Unicode box-drawing characters (`─`, `│`, `✓`, `✗`) and multi-byte JSON payloads over pipes or SSH.

```powershell
function Initialize-Utf8ConsoleEncoding {
    [CmdletBinding()]
    param()

    $utf8NoBom = [System.Text.UTF8Encoding]::new($false)
    $OutputEncoding = $utf8NoBom
    try {
        if (-not [Console]::IsOutputRedirected) {
            [Console]::OutputEncoding = $utf8NoBom
        }
        [Console]::InputEncoding = $utf8NoBom
    } catch {
        Write-Verbose "Console encoding adjustment skipped for non-interactive handle: $($_.Exception.Message)"
    }
}
```

### Encoding Rules

- Use UTF-8 **without BOM** (`[System.Text.UTF8Encoding]::new($false)`) when piping JSON/JSONL to Go, Rust, Python, or Node tools.
- Only emit UTF-8 **with BOM** (`\xEF\xBB\xBF`) when generating legacy `.ps1` files consumed by Windows PowerShell 5.1 containing non-ASCII string literals.
- Never omit `-Encoding UTF8` (or `utf8NoBOM` on `pwsh` 7+) when calling `Set-Content` or `Add-Content`.

---

## 4. TLS 1.2 Negotiation Guard

Windows PowerShell 5.1 runs on `.NET Framework 4.x`, where `SystemDefault` may still omit TLS 1.2 on older Windows Server / VM images, causing `Invoke-RestMethod` or `Invoke-WebRequest` against GitHub, GitLab, or NuGet to fail with `Could not create SSL/TLS secure channel`.

```powershell
function Enable-Tls12SecurityProtocol {
    [CmdletBinding()]
    param()

    try {
        $tls12 = [System.Net.SecurityProtocolType]::Tls12
        if (([System.Net.ServicePointManager]::SecurityProtocol -band $tls12) -eq 0) {
            [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor $tls12
        }
    } catch {
        Write-Verbose "TLS 1.2 security protocol configuration skipped: $($_.Exception.Message)"
    }
}
```

Use `-bor` (bitwise OR) rather than overwriting `SecurityProtocol = Tls12` directly so TLS 1.3 remains enabled whenever the OS supports it.

---

## 5. Safe Cross-Platform OS Detection (`Test-IsWindowsHost`)

Under `Set-StrictMode -Version Latest`, directly evaluating `if ($IsWindows)` crashes on Windows PowerShell 5.1 because `$IsWindows` is never populated by Desktop CLR.

```powershell
function Test-IsWindowsHost {
    [CmdletBinding()]
    [OutputType([bool])]
    param()

    $isWinVar = Get-Variable -Name 'IsWindows' -ErrorAction SilentlyContinue
    if ($null -ne $isWinVar) {
        return [bool]$isWinVar.Value
    }

    if ($PSVersionTable.PSEdition -eq 'Desktop') {
        return $true
    }

    return ([System.Environment]::OSVersion.Platform -eq [System.PlatformID]::Win32NT)
}

function Test-IsLinuxHost {
    [CmdletBinding()]
    [OutputType([bool])]
    param()

    $isLinuxVar = Get-Variable -Name 'IsLinux' -ErrorAction SilentlyContinue
    if ($null -ne $isLinuxVar) {
        return [bool]$isLinuxVar.Value
    }

    return $false
}
```

### Mandatory Naming & Conditional Rules

- Every boolean function MUST use `Test-Is*` or `Test-Has*` (`Verb-Noun` PascalCase) and every boolean variable MUST start with `$is` or `$has` (e.g., `$isWindowsHost`, `$hasGitMap`, `$isDryRun`).
- NEVER compare a boolean against `$true` or `$false` (`if ($isWindowsHost -eq $true)` is banned; write `if ($isWindowsHost)`).
- NEVER mix positive and negative polarity or nest `if` statements; use early `return` guard clauses.

---

## 6. Cross-References

- [`03-native-command-and-python-invocation.md`](./03-native-command-and-python-invocation.md) — Native stderr handling, Python stub filtering, and timeout runner
- [`04-manifest-driven-runner-and-error-bridge.md`](./04-manifest-driven-runner-and-error-bridge.md) — Config manifests, JSONL bridge, and CI non-interactive rules
- [`../../11-powershell-integration/26-cross-platform-pwsh-and-native-command-safety.md`](../../11-powershell-integration/26-cross-platform-pwsh-and-native-command-safety.md) — Complete reusable implementation library
