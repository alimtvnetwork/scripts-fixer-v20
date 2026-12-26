# Theme Tokens, ColorPolicy & Secret-Safe Table Engine

> **/goal** Unify CLI color resolution, semantic palette tokens, secret scrubbing prior to width calculation, ANSI/OSC-aware rune width measurement, alternating table striping, and `termpad` boundary-rule deduplication across Go, Rust, and Python CLIs.
> **/learn** Implement `ColorPolicy` (`Auto`/`Always`/`Never`), semantic `RoleType`/`BadgeTone` tokens, `redactutil.ScrubString` before column sizing, CSI+OSC ANSI stripping, `VisualStringWidth`, and `termpad` rule deduplication.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Gate all terminal styling behind `ColorPolicy` (`--json` -> `--no-color` -> `--color=<policy>` -> `NO_COLOR`/`CLICOLOR=0`/`TERM=dumb` -> TTY).
- [ ] `/learn` Scrub secrets (`ghp_`, `github_pat_`, `Bearer`, PEM headers, URL userinfo) **before** computing table column widths so secrets never leak or distort alignment.
- [ ] `/goal` Strip both CSI (`ESC [ ... @..~`) and OSC (`ESC ] ... BEL|ST`) escape sequences and count East Asian / emoji double-width runes in `VisualStringWidth`.
- [ ] `/learn` Deduplicate consecutive horizontal separator rules via `termpad.IsBoundaryRule` / `FormatPadded` and enforce 2-space left margins.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active
> **Reference Implementations:** `cli/termout/`, `cli/termpad/`, `cli/termgeneric/`, `cli/redactutil/`, `agm-modules/src/modules/cli/term_ui/`

---

## 1. `ColorPolicy` Precedence & Context Resolution

Grounded in `term_ui/mod.rs`, `term_ui/palette.rs`, `cli/termout/install.go`, and `cli/termout/themes.go`, every CLI MUST resolve color enablement deterministically in exact priority order:

| Priority | Condition / Flag / Env | Resolved Color State | Notes |
|----------|------------------------|----------------------|-------|
| 1 | `--json` or `-j` | **Disabled (`false`)** | Machine-readable stdout MUST NEVER emit ANSI escapes |
| 2 | `--no-color` | **Disabled (`false`)** | Explicit user override beats `--color=always` |
| 3 | `--color=never` | **Disabled (`false`)** | `ColorPolicy::Never` |
| 4 | `--color=always` | **Enabled (`true`)** | `ColorPolicy::Always` (even when piped, unless `--json` or `--no-color` set) |
| 5 | `NO_COLOR` non-empty, `CLICOLOR=0`, or `TERM=dumb` | **Disabled (`false`)** | Under `ColorPolicy::Auto` (`CLICOLOR` trimmed `== "0"`, `TERM` case-insensitive `"dumb"`) |
| 6 | Stdout TTY probe | `is_terminal()` | Real TTY -> `true`; pipe/redirect -> `false` |

### Plain Degradation Contract

When `is_color == false`:

- `paint` / `RoleSGR` / `RoleSGRBold` / `Reset` return plain text with zero escape sequences.
- Pills and keycaps degrade from background-colored ANSI pills to bracketed text (`[OK]`, `[WARN]`, `[key]`, `[label: value]`).
- Progress bars remain intact using ASCII/Unicode blocks (`[████░░░░] 50%`) without color wrappers.

---

## 2. Semantic Roles (`RoleType`), `BadgeTone` & Multi-Palette Themes

Command handlers and UI renderers MUST reference semantic roles — NEVER hardcode raw hex or SGR literals in business logic.

### 2.1 Semantic Role Taxonomy

| Go `RoleType` (`cli/termout/enums/role_enum.go`) | Rust `BadgeTone` (`term_ui/palette.rs`) | Purpose |
|-------------------------------------------------|-----------------------------------------|---------|
| `RoleFG` (`"fg"`) | — | Primary body foreground text |
| `RoleFGMuted` (`"fg-muted"`) | `BadgeTone::Muted` (`"muted"`) | Secondary cues, subcommand hints, bullets |
| `RoleFGSubtle` (`"fg-subtle"`) | — | Borders, dividers, hairline rules |
| `RolePrimary` (`"primary"`) | `BadgeTone::Info` (`"info"`) | Section headers, usage banners, primary identifiers |
| `RoleAccent` (`"accent"`) | `BadgeTone::Accent` (`"accent"`) | Von Restorff highlights, tips, callouts |
| `RoleOK` (`"ok"`) | `BadgeTone::Ok` (`"ok"`) | Success icons (`✓`), runnable commands |
| `RoleWarn` (`"warn"`) | `BadgeTone::Warn` (`"warn"`) | Non-fatal warnings (`⚠`), caution metrics |
| `RoleError` (`"error"`) | `BadgeTone::Error` (`"error"`) | Fatal errors (`✗`), failing gates |

### 2.2 Multi-Palette Theme Registry & SGR Rewrite Filter

Grounded in `cli/termout/themes.go`, `cli/termout/theme_theme.go`, and `cli/termout/filter.go`:

| Theme Slug (`--theme` / `GITMAP_THEME`) | Legacy Alias | `RolePrimary` (Hex -> SGR) | `RoleAccent` (Hex -> SGR) | `RoleFGMuted` (Hex -> SGR) | Filter Mode |
|-----------------------------------------|--------------|----------------------------|---------------------------|----------------------------|-------------|
| `navy-purple` (default) | `bright` | `#A855F7` -> `38;5;135` | `#38BDF8` -> `38;5;75` | `#94A3B8` -> `38;5;109` | `ModeBright` (passthrough) |
| `tokyo-night` | — | `#7AA2F7` -> `38;5;111` | `#BB9AF7` -> `38;5;147` | `#787C99` -> `38;5;103` (AA 4.5:1) | `ModeBright` (passthrough) |
| `vscode-dark-plus` | `standard` | `#007ACC` -> `38;5;32` | `#4EC9B0` -> `38;5;79` | `#858585` -> `38;5;245` | `ModeStandard` (3X downgrade) |
| `monokai-pro` | — | `#FF6188` -> `38;5;204` | `#FFD866` -> `38;5;221` | `#939293` -> `38;5;246` | `ModeBright` (passthrough) |
| `monochrome` / `mono` | `mono` | SGR stripped | SGR stripped | SGR stripped | `ModeMono` (strip all SGR) |

- **WCAG Contrast Rule (Tokyo Night):** Muted running text MUST use `TokyoFGMuted` (`#787C99`, clearing 4.5:1 against `TokyoBase` `#1A1B26`), never `TokyoMuted` (`#565F89`, ~2.9:1, reserved strictly for borders). Cursor highlight uses `TokyoCursorBG` (`#1F2335`) + `TokyoCursorFG` (`#73DACA`, 5.2:1).
- **Zero-Allocation Hot-Path Filter (`filter.go`):** Byte scanner rewrites `ESC [ ... m` SGR parameters without regex overhead (`ModeStandard` downgrades `1;92m` -> `32m`, `ModeMono` strips SGR while leaving non-SGR CSI cursor sequences untouched).
- **Data Visualization Scales:** `PlasmaScale` (7-stop sequential `#0D0887`..`#F0F921`), `RAGScale` (`critical`, `high`, `warn`, `neutral`, `acceptable`, `optimal`), and `DensityScale` (`#161B22`..`#39D353`).

---

## 3. Secret Redaction Before Column Sizing (`SEC-IMP-020`)

Every table renderer MUST clone and sanitize cell strings **before** calculating column widths, padding, or truncation (`termout/table.go:29-60` -> `sanitizeTableConfig` -> `redactutil.ScrubString`):

```text
  Raw TableConfig ──► sanitizeTableConfig (redactutil.ScrubString on every cell)
                           │
                           ▼
                      calculateColumnWidths (VisualStringWidth on scrubbed cells!)
                           │
                           ▼
                      renderFramedTable / appendRowBlocks (RowStripe + BorderStyle)
```

### Mandatory Secret Patterns (`redactutil.ScrubString`)

| Pattern | Replacement | Example Input -> Output |
|---------|-------------|-------------------------|
| Classic GitHub PAT (`ghp_[A-Za-z0-9]{36}`) | `[REDACTED]` | `ghp_abc...` -> `[REDACTED]` |
| Fine-grained PAT (`github_pat_[A-Za-z0-9_]{82}`) | `[REDACTED]` | `github_pat_...` -> `[REDACTED]` |
| Auth headers (`(?i)(Bearer\|token)\s+[A-Za-z0-9_.\-~+/=]{8,}`) | `$1 [REDACTED]` | `Bearer xyz12345` -> `Bearer [REDACTED]` |
| PEM headers (`-----BEGIN [A-Z ]+PRIVATE KEY-----`) | `[REDACTED]` | `-----BEGIN RSA PRIVATE KEY-----` -> `[REDACTED]` |
| URL userinfo (`(https?://)[^/\s:@]+(?::[^/\s@]*)?@`) | `${1}***@` | `https://user:pass@host/repo` -> `https://***@host/repo` |

**Why Before Sizing?** Scrubbing a 40-char token down to `[REDACTED]` (10 chars) before width measurement prevents giant ghost padding on unaffected rows AND guarantees an exception or truncation edge case never leaks partial token prefixes.

---

## 4. `VisualStringWidth`, CSI+OSC Stripping & `termpad` Deduplication

### 4.1 CSI + OSC Escape Stripping (`StripAnsi`)

Grounded in `cli/termgeneric/color.go` and `term_ui/palette.rs`:

- **CSI sequences:** `0x1B` followed by `[` up through terminating byte `0x40..0x7E` (`@` through `~`, covering SGR `m`, cursor movement, erase).
- **OSC sequences:** `0x1B` followed by `]` (hyperlinks `OSC 8`, terminal titles) terminated by `0x07` (`BEL`) or `0x1B \` (`ST`).
- **Printable column width (`VisualStringWidth`):** Strips escapes first, then sums `2` columns per East Asian Wide / Emoji rune (`0x1100..0x115F`, `0x2E80..0xA4CF`, `0xAC00..0xD7A3`, `0xF900..0xFAFF`, `0xFF00..0xFF60`, `0x1F300..0x1F6FF`) and `1` column for standard runes.
- **Middle/Left/Right Truncation:** `TruncateMiddleWithEllipsis` splits rune budgets `(avail + 1) / 2` prefix + `"..."` + suffix without tearing multi-byte UTF-8 characters.

### 4.2 Alternating Row Stripes & Border Styles

- `BorderStyleType`: `BorderNone`, `BorderRounded` (`╭─╮│╰─╯`), `BorderSharp` (`┌─┐│└─┘`), `BorderMinimal`.
- **Alternating Row Stripes (`RowStripe`):** When `RowStripe == true && colorAllowed() && rowIdx % 2 != 0`, apply `StripeColor` (default Tokyo Surface `\033[48;2;36;40;59m`) behind row cells.

### 4.3 `termpad` Margin & Boundary-Rule Deduplication

Grounded in `cli/termpad.go` (`cli/termout/termpad.go`) and `SmartPaddingWriter`:

- **`SpacePool(n)`:** Zero-heap-allocation padding slice up to 256 spaces.
- **`IsBoundaryRule(line)`:** Strips ANSI and spaces; returns `true` when `len >= 3` and every rune is in `{'─', '-', '=', '_', '~', '━', '═', '—'}`.
- **Deduplication (`FormatPadded`, `PrintSeparator`, `PrintBlueRule`):** Tracks `prevWasRule` / `lastWasRule` under a mutex; two adjacent divider lines collapse to one, preventing ugly double-divider artifacts when sections stack dynamically.
- **2-Space Margin (`HasExistingMargin`):** Prepends `"  "` only when stripped text does not already start with `"  "` or `"\t"`.

---

## 5. Complete Copyable Implementations

### 5.1 Rust (`agm-modules/src/modules/cli/term_ui` Pattern)

```rust
use std::io::IsTerminal;

#[derive(Debug, Clone, Copy, PartialEq, Eq, Default)]
pub enum ColorPolicy {
    #[default]
    Auto,
    Always,
    Never,
}

impl ColorPolicy {
    pub const fn as_str(&self) -> &'static str {
        match self {
            Self::Auto => "auto",
            Self::Always => "always",
            Self::Never => "never",
        }
    }

    pub fn parse(raw: &str) -> Result<Self, String> {
        match raw.trim().to_ascii_lowercase().as_str() {
            "auto" => Ok(Self::Auto),
            "always" => Ok(Self::Always),
            "never" => Ok(Self::Never),
            _ => Err(format!("Invalid ColorPolicy: '{raw}'")),
        }
    }

    pub fn is_valid(raw: &str) -> bool {
        Self::parse(raw).is_ok()
    }

    pub const fn all() -> &'static [Self] {
        &[Self::Auto, Self::Always, Self::Never]
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum BadgeTone {
    Ok,
    Info,
    Warn,
    Error,
    Muted,
    Accent,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct TermContext {
    pub is_color: bool,
    pub is_json: bool,
    pub has_no_color_flag: bool,
    pub color_policy: ColorPolicy,
    pub width: usize,
}

impl TermContext {
    pub fn resolve(is_json: bool, has_no_color_flag: bool, policy: ColorPolicy) -> Self {
        let env_disabled = std::env::var_os("NO_COLOR").is_some_and(|v| !v.is_empty())
            || std::env::var("CLICOLOR").is_ok_and(|v| v.trim() == "0")
            || std::env::var("TERM").is_ok_and(|v| v.trim().eq_ignore_ascii_case("dumb"));

        let is_color = if is_json || has_no_color_flag {
            false
        } else {
            match policy {
                ColorPolicy::Never => false,
                ColorPolicy::Always => true,
                ColorPolicy::Auto => !env_disabled && std::io::stdout().is_terminal(),
            }
        };

        Self { is_color, is_json, has_no_color_flag, color_policy: policy, width: 78 }
    }
}
```

### 5.2 Go (`cli/termout` + `cli/redactutil` Secret-First Table Pattern)

```go
package termtable

import (
	"strings"
)

type BorderStyleType string

const (
	BorderNone    BorderStyleType = "none"
	BorderRounded BorderStyleType = "rounded"
	BorderSharp   BorderStyleType = "sharp"
)

type TableConfig struct {
	Columns     []ColumnConfig
	Rows        []Row
	BorderStyle BorderStyleType
	RowStripe   bool
	StripeColor string
}

type ColumnConfig struct {
	Title    string
	MinWidth int
	MaxWidth int
}

type Row struct {
	Cells []string
	Color string
}

func RenderSafeTable(cfg TableConfig, scrub func(string) string) string {
	if len(cfg.Columns) == 0 {
		return ""
	}
	sanitized := make([]Row, len(cfg.Rows))
	for i, row := range cfg.Rows {
		cells := make([]string, len(row.Cells))
		for j, cell := range row.Cells {
			cells[j] = scrub(cell)
		}
		sanitized[i] = Row{Cells: cells, Color: row.Color}
	}
	cfg.Rows = sanitized
	widths := make([]int, len(cfg.Columns))
	for i, col := range cfg.Columns {
		w := VisualStringWidth(col.Title)
		if col.MinWidth > w {
			w = col.MinWidth
		}
		for _, r := range cfg.Rows {
			if i < len(r.Cells) && VisualStringWidth(r.Cells[i]) > w {
				w = VisualStringWidth(r.Cells[i])
			}
		}
		if col.MaxWidth > 0 && w > col.MaxWidth {
			w = col.MaxWidth
		}
		widths[i] = w
	}
	var out strings.Builder
	for i, col := range cfg.Columns {
		if i > 0 {
			out.WriteString("  ")
		}
		out.WriteString(padRight(col.Title, widths[i]))
	}
	out.WriteByte('\n')
	return out.String()
}
```

### 5.3 Python (`ColorPolicy` & CSI+OSC Width Calculator)

```python
from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass
from enum import Enum

_ANSI_CSI_OSC_RE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)")


class ColorPolicyType(str, Enum):
    AUTO = "auto"
    ALWAYS = "always"
    NEVER = "never"

    @classmethod
    def values(cls) -> list[str]:
        return [m.value for m in cls]

    @classmethod
    def is_valid(cls, raw: str) -> bool:
        return raw.strip().lower() in cls.values()


@dataclass(frozen=True)
class TermRenderContext:
    is_color: bool
    is_json: bool
    color_policy: ColorPolicyType = ColorPolicyType.AUTO

    @classmethod
    def detect(cls, is_json: bool = False, has_no_color: bool = False, policy: ColorPolicyType = ColorPolicyType.AUTO) -> TermRenderContext:
        if is_json or has_no_color or policy == ColorPolicyType.NEVER:
            return cls(is_color=False, is_json=is_json, color_policy=policy)
        if policy == ColorPolicyType.ALWAYS:
            return cls(is_color=True, is_json=False, color_policy=policy)
        env_off = bool(os.environ.get("NO_COLOR")) or os.environ.get("CLICOLOR", "").strip() == "0" or os.environ.get("TERM", "").strip().lower() == "dumb"
        return cls(is_color=(not env_off and sys.stdout.isatty()), is_json=False, color_policy=policy)


def strip_ansi(text: str) -> str:
    return _ANSI_CSI_OSC_RE.sub("", text)


def visual_string_width(text: str) -> int:
    return len(strip_ansi(text))
```

---

## 6. Worked Sample Outputs

### 6.1 Styled Terminal Table (TTY / `--color=always`, Secret Redacted Before Sizing)

```text
  ╭──────────────────┬─────────┬────────────────────────────────────╮
  │ REPOSITORY       │ STATUS  │ REMOTE URL                         │
  ├──────────────────┼─────────┼────────────────────────────────────┤
  │ antigravity-mgr  │ [OK]    │ https://***@github.com/org/agm.git │
  │ gitmap-v28       │ [OK]    │ https://github.com/org/gitmap.git  │
  ╰──────────────────┴─────────┴────────────────────────────────────╯
```

### 6.2 Machine-Readable `--json` `CliEnvelope` Output (Zero ANSI Escapes)

```json
{
  "success": true,
  "status": "success",
  "command": "instances list",
  "timestamp": 1764422400,
  "data": [
    {
      "id": "default",
      "status": "ok",
      "remote_url": "https://***@github.com/org/agm.git"
    }
  ],
  "meta": {
    "command": "instances list",
    "timestamp": "2026-11-29T14:30:00Z",
    "version": "6.615.0"
  }
}
```

---

## 7. Cross-References

- [`20-terminal-output-design.md`](./20-terminal-output-design.md) — Report section anatomy & tree views
- [`25-typed-help-screens-and-markdown-codegen.md`](./25-typed-help-screens-and-markdown-codegen.md) — Help screens built on top of `TermContext` & `RoleType`
- [`97-acceptance-criteria.md`](./97-acceptance-criteria.md) — Testable `AC-CLI-*` verification gates
