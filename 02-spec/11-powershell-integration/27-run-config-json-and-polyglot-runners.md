# Polyglot `run.config.json` Schema, `env.ini`, Low-RAM Throttling & Runners

> **/goal** Standardize a unified, stack-agnostic runner architecture (`run.config.json`, `config/env.ini`, `run.ps1`, `run.sh`) across Rust/Tauri, Go, Node, and Python projects with `{fePort}`/`{bePort}` token interpolation, self-healing dependency recovery, and Linux `<16GB` RAM throttling.
> **/learn** Drive all stack builds and dev servers from `run.config.json`, load `config/env.ini` dynamically via `WORK` resolution, enforce `--lowmem` / `jobs=1` + `ram-watchdog.sh` on `<16GB` Linux hosts, and clean up spawned PIDs in `finally` / `trap` blocks.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Declare stack ports (`fePort`, `bePort`), prerequisite checks, and lifecycle commands (`install`, `lint`, `test`, `build`, `dev`, `ci`) inside `run.config.json`.
- [ ] `/learn` Interpolate `{fePort}` and `{bePort}` placeholders across commands and environment overrides before execution.
- [ ] `/goal` Load `config/env.ini` `[environment]` key-value pairs dynamically without hardcoding absolute OS paths.
- [ ] `/learn` Throttle Linux hosts with `<16384 MB` RAM to sequential builds (`--lowmem`, `jobs=1`) supervised by `ram-watchdog.sh` (`RAM_WATCHDOG_MIN_MB=500`), while keeping Windows and `>=16GB` hosts unrestricted.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active

---

## 1. Universal `run.config.json` Polyglot Schema

Unlike the Go + React-only `powershell.json` schema in [`02-configuration-schema.md`](./02-configuration-schema.md), `run.config.json` supports any polyglot repository (`rust-tauri`, `go`, `node`, `python`, `fullstack`):

```json
{
  "$schema": "./02-spec/11-powershell-integration/schemas/run.config.schema.json",
  "schemaVersion": 1,
  "projectName": "Example Polyglot App",
  "stack": "rust-tauri",
  "ports": {
    "fePort": 5173,
    "bePort": 8080
  },
  "prerequisites": {
    "rust": true,
    "node": true,
    "pnpm": false,
    "go": false,
    "python": true
  },
  "envFile": "config/env.ini",
  "env": {
    "VITE_API_URL": "http://localhost:{bePort}",
    "VITE_DEV_URL": "http://localhost:{fePort}",
    "RUST_LOG": "info"
  },
  "commands": {
    "install": "npm install --legacy-peer-deps",
    "devFrontend": "npm run dev -- --port {fePort}",
    "devBackend": "cargo run --manifest-path src-tauri/Cargo.toml",
    "dev": "npm run tauri dev",
    "build": "npm run tauri build",
    "lint": "cargo fmt -- --check && cargo clippy --all-targets",
    "test": "cargo test --manifest-path src-tauri/Cargo.toml",
    "ci": "npm run build && cargo test --manifest-path src-tauri/Cargo.toml"
  },
  "selfHeal": {
    "preferGitmapInstall": true,
    "gitmapCommand": "gitmap aum install",
    "fallbackWindowsInstaller": "local-install.ps1",
    "fallbackPosixInstaller": "local-install.sh"
  },
  "lowMemoryPolicy": {
    "linuxRamThresholdMb": 16384,
    "lowRamJobs": 1,
    "ramWatchdogMinMb": 500,
    "watchdogScript": "scripts/ram-watchdog.sh"
  }
}
```

### Token Substitution Rules (`{fePort}`, `{bePort}`)

Every string inside `commands.*` and `env.*` supports exact token substitution:

- `{fePort}` resolves to `config.ports.fePort` (or `-FePort` CLI override if provided).
- `{bePort}` resolves to `config.ports.bePort` (or `-BePort` CLI override if provided).
- Token expansion MUST run once immediately after loading `run.config.json` and parsing CLI overrides, before setting process environment variables or launching child processes.

---

## 2. Polyglot Stack Profiles

| Stack (`stack`) | `prerequisites` | Sample `commands.build` | Sample `commands.dev` |
|-----------------|-----------------|-------------------------|-----------------------|
| `rust-tauri` | `rust`, `node`, `python` | `npm run tauri build` | `npm run tauri dev` |
| `go` | `go`, `node`, `pnpm` | `go build -o ./bin/app ./cli` | `go run ./cmd/server --port {bePort}` |
| `node` | `node`, `pnpm` | `pnpm run build` | `pnpm dev -- --port {fePort}` |
| `python` | `python` | `python -m zipapp app_pkg -o dist/tool.pyz` | `python -m uvicorn app.main:app --port {bePort}` |
| `fullstack` | `go` or `python`, `node` | `pnpm run build && go build ./...` | Concurrent FE (`{fePort}`) + BE (`{bePort}`) with PID trap |

---

## 3. `config/env.ini` Dynamic Environment Contract

Grounded in `03-ai-scripts/73-env-work-manager.py`, portable tasks and runners read runtime variables from `config/env.ini` (falling back to `$WORK/ini-env/env.ini` when shared across sibling repositories):

```ini
[environment]
WORK = ../
APP_ENV = development
API_PORT = 8080
LOG_DIR = .logs
```

### Rules for `env.ini`

1. Section header MUST be `[environment]`.
2. Relative values (e.g., `.logs`, `../`) resolve relative to `$RepoRoot` or `$env:WORK`.
3. Never commit secrets, personal API tokens, or hardcoded user home directories (OS drive user profiles or system home roots) into tracked `env.ini` files.
4. Both `run.ps1` and `run.sh` skip `[section]` headers and `#`/`;` comments cleanly, expanding `${VAR}` if referenced and exporting into the child process environment (`[System.Environment]::SetEnvironmentVariable(..., 'Process')` / `export KEY="VAL"`).

---

## 4. Linux `<16GB` RAM Throttling & `ram-watchdog.sh` Supervision

Compiling large Rust/Tauri or C++ workspaces on memory-constrained Linux VMs (`< 16384 MB`, e.g., `6 GB–8 GB` without `swapon` permission) triggers unlogged kernel OOM kills (`SIGKILL`, exit `101`) leaving partial `target/` artifacts.

### Mandatory RAM Gating Policy

1. **Detection (`Linux` only)**: Read `MemTotal` from `/proc/meminfo`: `int($2 / 1024)` MB.
2. **Threshold (`16384 MB` / `16 GB`)**:
   - **Windows** (any RAM) and **Linux `>= 16384 MB`**: unrestricted parallelism (`nproc` / `ProcessorCount`, normal workspace `cargo` build).
   - **Linux `< 16384 MB`** (or explicit `-LowMem` / `--lowmem`):
     - Force sequential per-crate / single-job compilation (`CARGO_BUILD_JOBS=1`, `--jobs 1`, `--lowmem`).
     - Supervise long `cargo` / build PIDs with `scripts/ram-watchdog.sh` (samples `MemAvailable` every `5s`; aborts cleanly before kernel OOM when `MemAvailable < RAM_WATCHDOG_MIN_MB`, default `500 MB`, logging peak memory and minimum `MemAvailable`).

---

## 5. Self-Healing Dependency Recovery & Process Cleanup

```text
  run.ps1 / run.sh
     │
     ├─► Load run.config.json + config/env.ini + expand {fePort}/{bePort}
     ├─► Verify prerequisites (go / node / pnpm / rustc / cargo / python)
     │      └─ Missing tool?
     │            ├─ If gitmap exists ─► gitmap aum install
     │            └─ Else if local-install.{ps1,sh} exists ─► run installer
     │            └─ Self-rerun with original arguments
     ├─► Execute target command(s) (track child PIDs)
     └─► finally {} / trap EXIT INT TERM ─► terminate tracked child PIDs cleanly
```

---

## 6. Complete Copyable Polyglot Runners

### 6.1 `run.ps1` (PS 5.1 & `pwsh` 7+ Compatible)

```powershell
#Requires -Version 5.1
[CmdletBinding()]
param(
    [ValidateSet('dev', 'build', 'lint', 'test', 'ci', 'install')]
    [string]$Mode = 'dev',
    [int]$FePort = 0,
    [int]$BePort = 0,
    [switch]$CI,
    [switch]$LowMem,
    [switch]$SkipSelfHeal
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$ScriptDir = $PSScriptRoot
$TrackedProcessIds = New-Object System.Collections.Generic.List[int]

function Import-EnvIniFile {
    param([string]$IniPath, [string]$RepoRoot)

    if (-not (Test-Path -LiteralPath $IniPath -PathType Leaf)) {
        return
    }
    foreach ($rawLine in (Get-Content -LiteralPath $IniPath -Encoding UTF8)) {
        $line = $rawLine.Trim()
        if ([string]::IsNullOrWhiteSpace($line) -or $line.StartsWith('#') -or $line.StartsWith(';') -or $line.StartsWith('[')) {
            continue
        }
        $eqIdx = $line.IndexOf('=')
        if ($eqIdx -le 0) {
            continue
        }
        $key = $line.Substring(0, $eqIdx).Trim()
        $val = $line.Substring($eqIdx + 1).Trim()
        if ($key -eq 'WORK' -and -not [System.IO.Path]::IsPathRooted($val)) {
            $val = (Resolve-Path -LiteralPath (Join-Path $RepoRoot $val) -ErrorAction SilentlyContinue).Path
        }
        if (-not [string]::IsNullOrWhiteSpace($key)) {
            [System.Environment]::SetEnvironmentVariable($key, $val, 'Process')
        }
    }
}

function Expand-PortTokens {
    param([string]$Template, [int]$ResolvedFePort, [int]$ResolvedBePort)

    if ([string]::IsNullOrWhiteSpace($Template)) {
        return ''
    }
    return $Template.Replace('{fePort}', "$ResolvedFePort").Replace('{bePort}', "$ResolvedBePort")
}

function Invoke-ShellCommandLine {
    param([string]$CommandLine)

    $prevEap = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $exitCode = 0
    try {
        if ($PSVersionTable.PSEdition -eq 'Core' -and -not $IsWindows) {
            & sh -c $CommandLine 2>&1 | Out-Host
        } else {
            & cmd.exe /d /c $CommandLine 2>&1 | Out-Host
        }
        $exitCode = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prevEap
    }
    if ($null -eq $exitCode) { $exitCode = 0 }
    return [int]$exitCode
}

function Invoke-SelfHealAndRerun {
    param([string]$RepoRoot, [hashtable]$OriginalParams)

    if ($SkipSelfHeal) {
        throw 'Required toolchain missing and -SkipSelfHeal was specified.'
    }
    $hasGitMap = [bool](Get-Command 'gitmap' -ErrorAction SilentlyContinue)
    if ($hasGitMap) {
        $code = Invoke-ShellCommandLine -CommandLine 'gitmap aum install'
        if ($code -ne 0) { throw "gitmap aum install failed with exit code $code" }
    } else {
        $installer = Join-Path $RepoRoot 'local-install.ps1'
        if (-not (Test-Path -LiteralPath $installer -PathType Leaf)) {
            throw "Missing toolchain and neither gitmap nor local-install.ps1 was found."
        }
        $pwshExe = if (Get-Command 'pwsh' -ErrorAction SilentlyContinue) { 'pwsh' } else { 'powershell.exe' }
        & $pwshExe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File $installer
        if ($LASTEXITCODE -ne 0) { throw "local-install.ps1 failed with exit code $LASTEXITCODE" }
    }

    $selfArgs = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $PSCommandPath, '-SkipSelfHeal')
    foreach ($k in $OriginalParams.Keys) {
        $v = $OriginalParams[$k]
        if ($v -is [switch]) {
            if ($v.IsPresent) { $selfArgs += "-$k" }
        } else {
            $selfArgs += @("-$k", "$v")
        }
    }
    $runner = if (Get-Command 'pwsh' -ErrorAction SilentlyContinue) { 'pwsh' } else { 'powershell.exe' }
    & $runner @selfArgs
    exit $LASTEXITCODE
}

$configPath = Join-Path $ScriptDir 'run.config.json'
if (-not (Test-Path -LiteralPath $configPath -PathType Leaf)) {
    Write-Error "Missing run.config.json at: $configPath"
    exit 1
}

$config = Get-Content -LiteralPath $configPath -Raw -Encoding UTF8 | ConvertFrom-Json
$resolvedFe = if ($FePort -gt 0) { $FePort } elseif ($null -ne $config.ports.fePort) { [int]$config.ports.fePort } else { 5173 }
$resolvedBe = if ($BePort -gt 0) { $BePort } elseif ($null -ne $config.ports.bePort) { [int]$config.ports.bePort } else { 8080 }

$iniRel = if ($config.envFile) { $config.envFile } else { 'config/env.ini' }
Import-EnvIniFile -IniPath (Join-Path $ScriptDir $iniRel) -RepoRoot $ScriptDir

if ($null -ne $config.env) {
    foreach ($prop in $config.env.PSObject.Properties) {
        $expanded = Expand-PortTokens -Template ([string]$prop.Value) -ResolvedFePort $resolvedFe -ResolvedBePort $resolvedBe
        [System.Environment]::SetEnvironmentVariable($prop.Name, $expanded, 'Process')
    }
}

$missingTools = @()
if ($null -ne $config.prerequisites) {
    foreach ($req in $config.prerequisites.PSObject.Properties) {
        if (-not [bool]$req.Value) { continue }
        $binName = switch ($req.Name) {
            'rust' { 'cargo' }
            default { $req.Name }
        }
        if ($null -eq (Get-Command $binName -ErrorAction SilentlyContinue)) {
            $missingTools += $binName
        }
    }
}

if ($missingTools.Count -gt 0) {
    Write-Warning "Missing prerequisites: $($missingTools -join ', ')"
    Invoke-SelfHealAndRerun -RepoRoot $ScriptDir -OriginalParams $PSBoundParameters
}

$effectiveMode = if ($CI) { 'ci' } else { $Mode }
$targetCmd = Expand-PortTokens -Template ([string]$config.commands.$effectiveMode) -ResolvedFePort $resolvedFe -ResolvedBePort $resolvedBe
if ([string]::IsNullOrWhiteSpace($targetCmd)) {
    Write-Error "No command defined in run.config.json for mode '$effectiveMode'."
    exit 1
}

Push-Location $ScriptDir
try {
    $exitCode = Invoke-ShellCommandLine -CommandLine $targetCmd
    exit $exitCode
} finally {
    foreach ($childPid in $TrackedProcessIds) {
        Stop-Process -Id $childPid -Force -ErrorAction SilentlyContinue
    }
    Pop-Location
}
```

### 6.2 `run.sh` (POSIX Equivalent with Linux `<16GB` RAM Check & `trap`)

```bash
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
CONFIG_FILE="${SCRIPT_DIR}/run.config.json"
MODE="dev"
FE_PORT=0
BE_PORT=0
IS_CI=false
IS_LOWMEM=false
CHILD_PIDS=()

cleanup() {
    for pid in "${CHILD_PIDS[@]:-}"; do
        kill "$pid" 2>/dev/null || true
    done
}
trap cleanup EXIT INT TERM

for arg in "$@"; do
    case "$arg" in
        --ci) MODE="ci"; IS_CI=true ;;
        --lowmem) IS_LOWMEM=true ;;
        --build|-b) MODE="build" ;;
        --lint|-l) MODE="lint" ;;
        --test|-t) MODE="test" ;;
        --install|-i) MODE="install" ;;
    esac
done

detect_linux_ram_mb() {
    if [ "$(uname -s 2>/dev/null || echo '')" = "Linux" ] && [ -r /proc/meminfo ]; then
        awk '/^MemTotal:/ { printf "%d", int($2 / 1024); exit }' /proc/meminfo
        return
    fi
    echo "0"
}

TOTAL_RAM_MB="$(detect_linux_ram_mb)"
if [ "$TOTAL_RAM_MB" -gt 0 ] && [ "$TOTAL_RAM_MB" -lt 16384 ]; then
    IS_LOWMEM=true
    export CARGO_BUILD_JOBS=1
fi

load_env_ini() {
    local ini_path="$1"
    [ -f "$ini_path" ] || return 0
    while IFS='=' read -r raw_key raw_val; do
        local key val
        key="$(printf '%s' "$raw_key" | xargs)"
        val="$(printf '%s' "${raw_val:-}" | xargs)"
        case "$key" in
            ""|\#*|\;*|[*) continue ;;
        esac
        export "$key=$val"
    done < "$ini_path"
}

load_env_ini "${SCRIPT_DIR}/config/env.ini"

if [ ! -f "$CONFIG_FILE" ]; then
    printf '[ERROR] Missing run.config.json at %s\n' "$CONFIG_FILE" >&2
    exit 1
fi

PY_BIN="$(command -v python3 || command -v python || true)"
if [ -z "$PY_BIN" ]; then
    printf '[ERROR] Python 3 is required to parse run.config.json.\n' >&2
    exit 1
fi

CMD_LINE="$("$PY_BIN" - "$CONFIG_FILE" "$MODE" "$FE_PORT" "$BE_PORT" <<'PYEOF'
import json, sys
cfg = json.load(open(sys.argv[1], encoding="utf-8"))
mode = sys.argv[2]
fe = int(sys.argv[3]) or cfg.get("ports", {}).get("fePort", 5173)
be = int(sys.argv[4]) or cfg.get("ports", {}).get("bePort", 8080)
raw = cfg.get("commands", {}).get(mode, "")
print(raw.replace("{fePort}", str(fe)).replace("{bePort}", str(be)))
PYEOF
)"

if [ -z "$CMD_LINE" ]; then
    printf '[ERROR] No command configured for mode: %s\n' "$MODE" >&2
    exit 1
fi

if [ "$IS_LOWMEM" = true ] && [ -f "${SCRIPT_DIR}/scripts/ram-watchdog.sh" ]; then
    . "${SCRIPT_DIR}/scripts/ram-watchdog.sh"
    bash -c "$CMD_LINE" &
    BUILD_PID=$!
    CHILD_PIDS+=("$BUILD_PID")
    start_watchdog "$BUILD_PID"
    wait "$BUILD_PID"
    BUILD_RC=$?
    stop_watchdog || exit 1
    exit "$BUILD_RC"
fi

cd "$SCRIPT_DIR"
exec bash -c "$CMD_LINE"
```

---

## 7. Cross-References

- [`02-configuration-schema.md`](./02-configuration-schema.md) — Legacy Go + React `powershell.json` schema
- [`26-cross-platform-pwsh-and-native-command-safety.md`](./26-cross-platform-pwsh-and-native-command-safety.md) — Dual-engine PS helpers & timeout runner
- [`28-gitmap-delegate-and-structured-jsonl-errors.md`](./28-gitmap-delegate-and-structured-jsonl-errors.md) — Optional GitMap delegation & JSONL telemetry
