# Embedded Assets, Python Script Automation & Packaging, and Hybrid GUI+CLI Binaries

> **/goal** Standardize compile-time asset embedding (`//go:embed`, Rust `include_str!/OnceLock` with disk-override fallback), release zip packaging (`bin_zip`), Python script automation (`70-python-task-standards-engine.py`, `zipapp`/`PyInstaller`, `WindowsApps` exclusion), Windows hybrid GUI+CLI console attachment (`attach_parent_console`), and caller IDE self-preservation (`CALLER_PROTECTION_EXIT_CODE = 2`).
> **/learn** Embed fallback templates directly in release binaries with disk overrides, package companion scripts into versioned archives, resolve Python safely without Windows Store stubs, enforce `AppError` / `Result[T]` / `ParsableCliEnum` in Python helpers, attach parent consoles on Windows GUI executables, and fail fast with exit code `2` when destructive commands target the caller's active IDE.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Embed fallback assets at compile time (`//go:embed` in Go; `include_str!` + `OnceLock` with disk-override candidate ladder in Rust).
- [ ] `/learn` Exclude `*\WindowsApps\*` stubs when resolving `python3`/`python`/`py` from Go, Rust, or PowerShell orchestrators.
- [ ] `/goal` Enforce `@dataclass(frozen=True) AppError`, `Result[T]`, `BaseParsableEnum` (with `all_values`, `is_valid`, `try_parse`, `parse`), and `ITaskRepository` across Python automation scripts.
- [ ] `/learn` Invoke `attach_parent_console()` on Windows hybrid GUI+CLI binaries whenever CLI arguments (`args.len() > 1`) are supplied, and enforce `CALLER_PROTECTION_EXIT_CODE = 2` on caller IDE targets without `--force`.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active
> **Reference Implementations:** `cli/helpdoc/print.go`, `cli/cmddeployfolder/deploy_folder.go`, `03-ai-scripts/70-python-task-standards-engine.py`, `agm-modules/src/modules/cli/{script_template_loader.rs,bin_zip.rs,types.rs,args.rs}`, `agm-modules/src/modules/instance/caller_ide_exit_code_enforcer.rs`

---

## 1. Compile-Time Asset Embedding & Disk-Override Ladders

### 1.1 Go (`//go:embed`)

Grounded in `cli/helpdoc/print.go` and `cli/constants/deploy-manifest.json`:

```go
package assets

import (
	"embed"
	"encoding/json"
)

//go:embed *.md deploy-manifest.json
var EmbeddedFS embed.FS

func ReadHelpTopic(name string) ([]byte, error) {
	return EmbeddedFS.ReadFile(name + ".md")
}
```

### 1.2 Rust (`include_str!` + `OnceLock` Disk-Override Ladder)

Grounded in `agm-modules/src/modules/cli/script_template_loader.rs`:

```rust
use std::path::{Path, PathBuf};
use std::sync::OnceLock;

const DEFAULT_INSTALL_PS1: &str = include_str!("../../../resources/templates/install.ps1");
static CACHE_INSTALL_PS1: OnceLock<String> = OnceLock::new();

const TEMPLATE_CANDIDATE_DIRS: &[&str] = &[
    "resources/templates",
    "src-tauri/resources/templates",
    "templates",
];

fn find_template_on_disk(file_name: &str) -> Option<PathBuf> {
    for dir in TEMPLATE_CANDIDATE_DIRS {
        let candidate = Path::new(dir).join(file_name);
        if candidate.is_file() {
            return Some(candidate);
        }
    }
    let exe_dir = std::env::current_exe().ok()?.parent()?.to_path_buf();
    let adjacent = exe_dir.join("resources").join("templates").join(file_name);
    if adjacent.is_file() { Some(adjacent) } else { None }
}

pub fn get_install_ps1() -> &'static str {
    CACHE_INSTALL_PS1.get_or_init(|| {
        match find_template_on_disk("install.ps1") {
            Some(path) => match std::fs::read_to_string(&path) {
                Ok(text) if !text.trim().is_empty() => text,
                Ok(_) => DEFAULT_INSTALL_PS1.to_string(),
                Err(err) => {
                    tracing::warn!(path = ?path, error = %err, "disk template unreadable; using embedded fallback");
                    DEFAULT_INSTALL_PS1.to_string()
                }
            },
            None => DEFAULT_INSTALL_PS1.to_string(),
        }
    })
}
```

**Why This Pattern?** Developers iterating locally edit `resources/templates/install.ps1` and see instant live behavior without recompiling, while standalone deployed binaries remain 100% self-contained via `include_str!`.

---

## 2. Release Zip Packaging (`cli/bin_zip.rs`)

Grounded in `agm-modules/src/modules/cli/bin_zip.rs`:

1. **Multi-Binary Resolution:** Scans candidate build directories (`src-tauri/target/.../release`, `target/release`, `dist`, `current_exe().parent()`, `$LOCALAPPDATA/Programs/<app>`) and mirrors UI alias binaries (`agm-ui` <-> `agm-alim`) alongside the CLI binary (`agm`).
2. **Embedded Companion Installers:** Writes `install.ps1` and `install.sh` (from `script_template_loader`) into both the archive and Downloads staging directory (`<Downloads>/<Project>-v<version>/`).
3. **7-Zip LZMA2 Ultra + Pure-Rust Fallback:**
   - Probes `7z` / `7z.exe` (standard PATH + `$env:ProgramData/chocolatey/bin/7z.exe` + `$env:ProgramFiles/7-Zip/7z.exe` + `/usr/bin/7z`).
   - Runs `7z a -tzip -mx=9 -y <out.zip> <binaries...> install.ps1 install.sh` with `BELOW_NORMAL_PRIORITY_CLASS` (`0x00004000`) on Windows so desktop responsiveness never freezes.
   - Falls back to standard `7z a -tzip -y` then pure-Rust `zip::ZipWriter` (`CompressionMethod::Deflated`) if 7-Zip is unavailable.
4. **Duplicate Re-Compression Guard & Reveal:** Checks `is_existing_zip_valid` (`is_file() && metadata.len() > 0`) before re-compressing, and reveals the staged archive in Explorer (`explorer.exe /select,<path>`) or `xdg-open`.

---

## 3. Python Script Automation & Binary Packaging

### 3.1 Python Resolution Excluding `WindowsApps` Store Stubs (`cmddeployfolder` Parity)

Go (`cli/cmddeployfolder/deploy_folder.go`) and Rust CLI delegates that invoke companion Python automation scripts (`03-ai-scripts/55-deploy-workflow-engine.py`, `54-deploy-folder-distribution.py`) MUST check candidates in priority order (`python3`, `python`, `py`) and **reject Windows Store App Execution Aliases (`WindowsApps`)**:

```go
func ResolvePythonExecutable() (exe string, prefix []string, isFound bool) {
	for _, cand := range []string{"python3", "python", "py"} {
		resolved, err := exec.LookPath(cand)
		if err != nil {
			continue
		}
		if strings.Contains(strings.ToLower(resolved), `\windowsapps\`) ||
			strings.Contains(strings.ToLower(resolved), "/windowsapps/") {
			continue
		}
		if cand == "py" {
			return resolved, []string{"-3"}, true
		}
		return resolved, nil, true
	}
	return "", nil, false
}
```

### 3.2 Standalone Python Packaging Guide (`zipapp` & `PyInstaller`)

| Distribution Need | Recommended Packager | Command / Contract | Asset Access Pattern |
|-------------------|----------------------|--------------------|----------------------|
| **Stdlib-only fleet script** (target has Python 3) | `zipapp` (builtin) | `python -m zipapp app_pkg -p "/usr/bin/env python3" -o dist/tool.pyz` | `importlib.resources.files(__package__).joinpath("asset.sql").read_text()` |
| **Zero-Python host** (single native binary) | `PyInstaller --onefile` | `pyinstaller --onefile --clean --name tool --add-data "templates:templates" cli/main.py` | Probe `getattr(sys, "_MEIPASS", Path(__file__).resolve().parent)` |
| **Native C-compiled single binary** | `Nuitka --onefile` | `python -m nuitka --onefile --include-data-dir=templates=templates cli/main.py` | Relative to `Path(__file__).resolve().parent` |

### 3.3 Python Task Standards Engine (`03-ai-scripts/70-python-task-standards-engine.py`)

Every Python CLI helper or automation module MUST follow the structured monadic engine contract:

1. **`@dataclass(frozen=True) class AppError`**: Fields `code`, `message`, `operation`, `details`, `cause_message`, with `to_dict()` and `__str__()`.
2. **`Result[T]` Monad**: `Result.ok(value)`, `Result.fail(error)`, affirmative `is_safe` / `has_error` properties, and guarded `.value` / `.error` accessors.
3. **`ParsableCliEnum` (`BaseParsableEnum(str, Enum)`)** with **4 canonical helpers** (plus `as_str`):
   - `all_values()` / `values()` -> `list[str]`
   - `is_valid(raw_value: str)` -> `bool`
   - `try_parse(raw_value: str)` -> `Self | None`
   - `parse(raw_value: str)` -> `Result[Self]` (returns `AppError("VALIDATION_ERROR", ...)` on mismatch)
4. **`ITaskRepository` (`Protocol`) + `SqliteTaskRepository`**: Isolates SQL behind an interface using `PRAGMA busy_timeout = 5000` and returning `Result[...]`.
5. **`ExitCodeType(IntEnum)`**: `SUCCESS = 0`, `GENERAL_ERROR = 1`, `USAGE_ERROR = 2`, `CONFIG_ERROR = 3`, `PERMISSION_ERROR = 4`, `RUNTIME_ERROR = 5`.

```python
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, IntEnum
from typing import Any, Generic, Optional, TypeVar

T = TypeVar("T")
E = TypeVar("E", bound="ParsableCliEnum")


class ExitCodeType(IntEnum):
    SUCCESS = 0
    GENERAL_ERROR = 1
    USAGE_ERROR = 2
    CONFIG_ERROR = 3
    PERMISSION_ERROR = 4
    RUNTIME_ERROR = 5


@dataclass(frozen=True)
class AppError:
    code: str
    message: str
    operation: str = ""
    details: dict[str, Any] = field(default_factory=dict)
    cause_message: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "message": self.message,
            "operation": self.operation,
            "details": self.details,
            "cause_message": self.cause_message,
        }


class Result(Generic[T]):
    def __init__(self, value: T | None, error: AppError | None, is_safe: bool) -> None:
        self._value = value
        self._error = error
        self._is_safe = is_safe

    @classmethod
    def ok(cls, value: T) -> Result[T]:
        return cls(value=value, error=None, is_safe=True)

    @classmethod
    def fail(cls, error: AppError) -> Result[T]:
        return cls(value=None, error=error, is_safe=False)

    @property
    def is_safe(self) -> bool:
        return self._is_safe

    @property
    def has_error(self) -> bool:
        return not self._is_safe


class ParsableCliEnum(str, Enum):
    def as_str(self) -> str:
        return self.value

    @classmethod
    def all_values(cls) -> list[str]:
        return [item.value for item in cls]

    @classmethod
    def is_valid(cls, raw_value: str) -> bool:
        return raw_value.strip().lower() in cls.all_values()

    @classmethod
    def try_parse(cls: type[E], raw_value: str) -> Optional[E]:
        normalized = raw_value.strip().lower()
        for item in cls:
            if item.value == normalized:
                return item
        return None

    @classmethod
    def parse(cls: type[E], raw_value: str) -> Result[E]:
        matched = cls.try_parse(raw_value)
        if matched is not None:
            return Result.ok(matched)
        return Result.fail(
            AppError("VALIDATION_ERROR", f"Invalid {cls.__name__}: '{raw_value}'. Allowed: {cls.all_values()}", "parse")
        )
```

---

## 4. Windows Hybrid GUI+CLI `attach_parent_console()`

Tauri and Windows desktop applications compiled with `#![windows_subsystem = "windows"]` launch without a console window so double-clicking the GUI executable never flashes a terminal box. However, when a user runs `app.exe --help` or `app.exe status` from `pwsh` / `cmd.exe`, stdout/stderr are disconnected unless the binary attaches to its parent console!

Grounded in `agm-modules/src/modules/cli/types.rs` and `args.rs`:

```rust
#[cfg(target_os = "windows")]
pub(crate) fn attach_parent_console() {
    #[link(name = "Kernel32")]
    extern "system" {
        fn AttachConsole(dw_process_id: u32) -> i32;
    }
    const ATTACH_PARENT_PROCESS: u32 = 0xFFFFFFFF;
    unsafe {
        AttachConsole(ATTACH_PARENT_PROCESS);
    }
}

pub fn handle_cli_arguments() -> bool {
    let args: Vec<String> = std::env::args().collect();
    if args.len() <= 1 {
        return false; // Launch GUI normally without console
    }
    #[cfg(target_os = "windows")]
    attach_parent_console();
    // Dispatch subcommands and exit
    true
}
```

**Rule:** Call `attach_parent_console()` ONLY when `args.len() > 1` (CLI mode), BEFORE emitting any `println!` / `eprintln!` or `CliEnvelope`.

---

## 5. Caller IDE Self-Preservation (`CALLER_PROTECTION_EXIT_CODE = 2`)

Grounded in `agm-modules/src/modules/instance/caller_ide_exit_code_enforcer.rs`:

CLI tools, automated tests, and background auto-switchers MUST detect the caller's active IDE instance (`detect_caller_instance_id()`) and refuse destructive commands (`stop`, `rm`, `switch`, `restart`, `kill`) targeting that active session unless `--force` is explicitly provided:

| Constant / Type | Value / Contract | Behavior |
|-----------------|------------------|----------|
| `CALLER_PROTECTION_EXIT_CODE` | `2` | Non-negotiable fail-fast exit code |
| `InstanceCommandType` | `Stop`, `Remove`, `Switch`, `Restart`, `NonDestructive(String)` | `.is_destructive()` returns `true` only for mutating lifecycle ops |
| `CallerInstanceContext` | `caller_instance_id`, `caller_pid`, `caller_ide_name` | `.is_caller(target_id)` trims and matches case-sensitively |
| `evaluate_instance_command(...)` | Guard chain: `!is_match` -> `!is_destructive` -> `force` -> `blocked` | Blocked verdict emits exit `2` + `Re-run the command with '--force' to proceed` |

Integration tests MUST always use transient isolated sandboxes (`agm instances test-create` / `agm instances test-clean`) and never target developer work sessions.

---

## 6. Worked Multi-Command Cookbook & Interactive Suggestions

### 6.1 Command Flows & Outputs

1. **Packaged Zip Distribution:**
   `agm bin zip-create --out dist/agm-release.zip`
   -> Resolves `agm` + `agm-ui`/`agm-alim`, writes `install.ps1` + `install.sh` via `script_template_loader`, compresses with `7z -mx=9` (priority `0x00004000`), and reveals the artifact.
2. **Caller Protection Guard:**
   `agm instances stop work-ide` (when called from inside `work-ide`)
   -> Exits with code `2`:
   `Error [Exit Code 2]: Commands targeting the caller instance ('work-ide' (PID 18420) [Antigravity]) must fail-fast with exit code 2 to prevent terminating your working IDE session.`
   `Remediation: Re-run the command with '--force' to proceed: agm instances stop work-ide --force`
3. **JSON Envelope on Caller Block (`--json`):**

```json
{
  "success": false,
  "status": "error",
  "command": "instances stop",
  "instance_id": "work-ide",
  "error": {
    "code": "E_CALLER_PROTECTED",
    "message": "Target 'work-ide' is the active caller IDE session (exit code 2). Pass --force to override."
  },
  "meta": {
    "command": "instances stop",
    "instance_id": "work-ide",
    "timestamp": "2026-11-29T14:30:00Z",
    "version": "6.615.0"
  }
}
```

### 6.2 Interactive Next-Step Suggestions

When any CLI command completes or blocks safely, emit 1–3 concrete copy-pasteable hints using resolved context values (never raw `<placeholder>` strings when live values are known):

- Safe test workflow: `agm instances test-create && agm instances test-clean`
- Force override after confirmation: `agm instances stop work-ide --force`
- Audit caller protection & doctor checks: `agm doctor --json`

---

## 7. Blind-AI Implementation Checklist

- [ ] Compiled fallback assets (`//go:embed` or `include_str!/OnceLock`) exist and pass unit tests when disk files are absent.
- [ ] Disk override candidates reject empty files and log `tracing::warn!` on unreadable paths before falling back.
- [ ] Release packaging bundles companion `install.ps1` / `install.sh` without creating duplicate zips (`is_existing_zip_valid`).
- [ ] Python discovery across Go, Rust, and PowerShell skips `*\WindowsApps\*` Store stubs.
- [ ] Python helper modules implement `AppError`, `Result[T]`, `ExitCodeType`, and `ParsableCliEnum` (`all_values`, `is_valid`, `try_parse`, `parse`).
- [ ] Windows GUI+CLI binaries attach parent console only when `args.len() > 1`.
- [ ] Destructive lifecycle commands targeting the caller session exit `2` (`CALLER_PROTECTION_EXIT_CODE`) unless `--force` is given.

---

## 8. Cross-References

- [`22-self-update-gold-standard.md`](./22-self-update-gold-standard.md) — Two-phase update handoff & cleanup
- [`24-theme-tokens-color-policy-and-table-engine.md`](./24-theme-tokens-color-policy-and-table-engine.md) — `ColorPolicy` & secret scrubbing
- [`25-typed-help-screens-and-markdown-codegen.md`](./25-typed-help-screens-and-markdown-codegen.md) — Typed help screens & `helptextemitter`
- [`97-acceptance-criteria.md`](./97-acceptance-criteria.md) — Full `AC-CLI-*` verification gates
