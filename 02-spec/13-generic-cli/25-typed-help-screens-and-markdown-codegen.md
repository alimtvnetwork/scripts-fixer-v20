# Typed Help Screens, Theme Inheritance, Dual Dispatch & Markdown Codegen

> **/goal** Eliminate hand-edited, drift-prone CLI help strings by standardizing typed help screen models (`HelpScreenSpec` / `HelpMenu`), hierarchical `helpdisplay.Theme` inheritance, partitioned `rich_help_dispatcher` routing, and automated Markdown code generation with CI drift gates (`helptextemitter --check`).
> **/learn** Define help metadata once as typed structs, resolve colors through parent-chain themes, route topics through partitioned rich-help switchers before Markdown fallback, and enforce zero doc drift via `51-helptext-generator.py --check`.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Express every command help screen using typed structs (`HelpScreenSpec` in Rust, `termout.HelpMenu` or `helpdisplay.HelpDisplay` in Go, dataclass `HelpScreenSpec` in Python).
- [ ] `/learn` Inherit help color roles through `helpdisplay.Theme` parent chains (`HeaderColor`, `CommandColor`, `DescriptionColor`, `HintColor`) rather than passing inline SGR literals.
- [ ] `/goal` Partition help dispatchers (`rich_help_dispatcher`) into domain sub-routers (Core, Infra, Tool, Workflow) keeping every function `<= 15` lines (or bounded per-suite match).
- [ ] `/learn` Register migrated `HelpDisplay` topics in `helptextemitter` and run `51-helptext-generator.py --check` in CI so committed `.md` docs never drift from structs.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active
> **Reference Implementations:** `cli/termout/{render.go,termhelp_types.go,termhelp_theme.go,markdown_help.go}`, `cli/helpdisplay/`, `cli/helpdoc/{emitter.go,print.go}`, `cli/cmd/rich_help_dispatcher.go`, `03-ai-scripts/51-helptext-generator.py`, `agm-modules/src/modules/cli/term_ui/box_render.rs`

---

## 1. Typed Help Screen Contracts

### 1.1 Rust `HelpScreenSpec` (`term_ui/box_render.rs`)

```rust
pub struct HelpScreenSpec<'a> {
    pub title: &'a str,
    pub subtitle: &'a str,
    pub usage: &'a [&'a str],
    pub commands: &'a [(&'a str, &'a str)],
    pub options: &'a [(&'a str, &'a str)],
    pub examples: &'a [(&'a str, &'a str)],
    pub tips: &'a [&'a str],
}
```

Rendering (`render_help_screen(&ctx, &spec)`):

1. Draws rounded box banner (`╭──...──╮`) containing `title` (bold white) and optional `subtitle`.
2. Emits `━━ USAGE ━━` section with bulleted `Run` KV rows.
3. Emits `COMMANDS`, `OPTIONS`, and `EXAMPLES` sections using aligned `[28, 48]` `NAME` / `DESCRIPTION` tables (left column colored via `RolePrimary` / cyan when `ctx.is_color` is `true`).
4. Appends `💡` tip lines dimmed in muted gray (`ANSI_DIM_GRAY`).

### 1.2 Go `termout.HelpMenu` (`cli/termout/termhelp_types.go`)

```go
type CommandEntry struct {
	Command        string
	Description    string
	HasSubcommands bool
	SubcommandHint string // defaults to "➔"
}

type HelpSection struct {
	Title      string
	Color      string // resolved via termout.RoleSGRBold(...)
	BadgeText  string // e.g. "CORE", "AI"
	BadgeColor string
	Entries    []CommandEntry
}

type HelpMenu struct {
	Title       string
	BannerColor string
	UsageLines  []string
	Sections    []HelpSection
	FooterFlags []CommandEntry
	Tips        []string
}
```

### 1.3 Python Typed Counterpart

```python
from dataclasses import dataclass, field


@dataclass(frozen=True)
class CommandEntrySpec:
    command: str
    description: str
    has_subcommands: bool = False


@dataclass(frozen=True)
class HelpSectionSpec:
    title: str
    badge_text: str = ""
    entries: tuple[CommandEntrySpec, ...] = ()


@dataclass(frozen=True)
class HelpScreenSpec:
    title: str
    subtitle: str = ""
    usage: tuple[str, ...] = ()
    sections: tuple[HelpSectionSpec, ...] = ()
    options: tuple[CommandEntrySpec, ...] = ()
    tips: tuple[str, ...] = ()
```

---

## 2. Hierarchical `helpdisplay.Theme` Inheritance & Dynamic Suggestions

Grounded in `cli/helpdisplay/` (`displayer.go`, `help_display.go`, `theme.go`, `command_help_group.go`, `command_helper.go`, `suggestion.go`):

```text
  Global Root Theme (parent = nil)
     │  HeaderColor = BoldPrimary, CommandColor = OK, DescriptionColor = FG, HintColor = FGMuted
     ▼
  Subsystem Theme (parent = GlobalRoot, overrides HeaderColor only)
     │  resolveThemeColor(t, field): returns t.field if IsSet(), else walks t.parent
     ▼
  Per-Command HelpDisplay (implements Displayer { Render(ctx); Print(ctx) })
```

### Variable Suggestions (`RenderContext` + `Suggestion`)

Help output can inject cached runtime discoveries (machine IP, active workspace slug, latest tag) cleanly using `{{placeholder}}` tokens:

```go
ctx := helpdisplay.NewRenderContext(map[string]string{
	"primary-ip": "198.51.100.22",
	"repo":       "antigravity-manager",
})
sug := helpdisplay.NewSuggestion(
	"Deploy directly to your primary workstation: ssh dev@{{ip}} 'gitmap pull {{name}}'",
	map[string]string{"ip": "primary-ip", "name": "repo"},
)
// Unresolved keys leave {{placeholder}} intact without crashing.
```

---

## 3. Dual-Layer `rich_help_dispatcher` Architecture

Grounded in `cli/cmd/rich_help_dispatcher.go` and `cli/helpdoc/print.go`:

```text
  `tool help <topic>` or `tool <topic> --help`
     │
     ▼
  Layer 1: tryRenderRichTopic(topic)
     ├─ tryRenderInfraRichTopic(topic)      (ssh, cluster, sc, vhost)
     ├─ tryRenderToolRichTopic(topic)       (pdb, cg, install, update, deploy, storage, sync)
     ├─ tryRenderCoreRichTopic(topic)       (search, find, commit, merge, status, diff, aum)
     └─ tryRenderWorkflowRichTopic(topic)   (agy, clone, scan, macro, pipeline, rerun)
     │   (returns true -> exits 0 with rich HelpMenu)
     │
     ▼ (returns false -> fallback)
  Layer 2: helpdoc.PrintWithMode(topic, prettyMode)
     └─ Reads embedded `<topic>.md` (`//go:embed *.md`) -> `render.RenderANSI` (if TTY) or raw Markdown
```

Partitioning `rich_help_dispatcher` into four clean domain helpers prevents giant monolithic `switch` functions and allows new command groups to register without coupling.

---

## 4. Markdown <-> Struct Bidirectional Sync & `helptextemitter --check`

### 4.1 Markdown -> `HelpMenu` Runtime Parsing (`termout/markdown_help.go`)

`termout.FromMarkdown(mdBytes)` parses standard Markdown help files directly into `HelpMenu`:

- `# Title` -> `menu.Title`
- Blockquote / lead lines under H1 -> prepended `Description` section
- `## Usage` -> `menu.UsageLines` (strips leading `$ `)
- `## Flags` (Markdown pipe tables or `- flag — desc` bullets) -> `menu.FooterFlags`
- `## Tips` -> `menu.Tips` (strips leading `💡 `)
- Any other `## Section` -> appended `HelpSection` (detecting `➔` / `->` for `HasSubcommands`)

### 4.2 `HelpDisplay` Struct -> Markdown Generation (`helptextemitter`)

Grounded in `cli/helpdoc/emitter.go` and `03-ai-scripts/51-helptext-generator.py`:

1. **Single Registry (`topics[]`):** Maps `<topic>` -> builder symbol (`cmdscan.ScanHelpDisplay`, `cmdspace.SpaceHelpDisplay`, `cmdpull.PullAllHelpDisplay`).
2. **ANSI-Stripped Emission:** `RenderTopic(name)` invokes `t.build().Render(ctx)`, strips `\x1b\[[0-9;]*m`, wraps in a `> **Generated — do not hand-edit.**` banner, and appends `## Examples` from `LookupHelpExample(topic)`.
3. **Ephemeral Runner (`51-helptext-generator.py`):** Drives `helpdoc.Generate` via a temporary `go run` file (avoiding stray `main` packages in the repo).
4. **CI Drift Gate (`--check`):** Renders all registered topics to a temp directory and compares byte-for-byte with committed `<topic>.md` files; exits `1` listing drifted topics if any struct changed without regenerating Markdown.

---

## 5. Worked `--help` Sample Outputs

### 5.1 Rust `HelpScreenSpec` Output (`agm instance --help`)

```text
  ╭──────────────────────────────────────────────────────────────────────────╮
  │ Antigravity-Manager: Multi-Instance & Profile CLI                        │
  │ Aliases: instance, instances, intrance, intrances, profile, profiles     │
  ╰──────────────────────────────────────────────────────────────────────────╯

  ━━ USAGE ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ● Run    antigravity-manager instance <subcommand> [options]
  ● Run    agm instances <subcommand> [options]

  ━━ COMMANDS ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  NAME                          DESCRIPTION
  ──────────────────────────────────────────────────────────────────────────────
  create, add <name>            Create a new isolated sandbox profile
  list, ls                      List all registered profiles and running PIDs
  switch, use <inst> <acc>      Switch credentials for a specific profile

  ━━ OPTIONS ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  NAME                          DESCRIPTION
  ──────────────────────────────────────────────────────────────────────────────
  --account, -a <email|id>      Bind specific account (default: next available)
  --json, -j                    Output structured JSON format
  --no-color                    Disable ANSI terminal colors

  💡 Use `agm instances test-create` and `test-clean` for transient test sandboxes.
```

### 5.2 Go `HelpMenu` Output (`gitmap pdb --help`)

```text
  ╔════════════════════════════════════════════════════════════════╗
  ║   GitMap Prompt Database & Conversation Sharing (gitmap pdb)   ║
  ╚════════════════════════════════════════════════════════════════╝

  Usage:
    gitmap pdb list [--db <path>] [--project <slug>] [--search <kw>] [--json]
    gitmap pdb show <prompt-id> [--db <path>] [--copy] [--extract] [--json]

  Prompt Inspection & Management [CORE]:
    list, ls            Tabulate stored prompts with sequence, category, project
    show, cat, view     Display full prompt instructions and attachment summaries
    extract             Unpack attachments to temp cache and generate links

  Flags:
    --db <path>         Path to custom prompt.db database file
    --json, -j          Emit results formatted as JSON for AI agent automation

  💡 Tip: Run 'gitmap pdb ui' to launch the interactive Tokyo Night visualizer.
```

---

## 6. Blind-AI Help Implementation Checklist

- [ ] Every subcommand handles `--help`, `-h`, and `help <subcommand>` returning exit `0`.
- [ ] Rich help structs populate `BannerColor` / section colors solely from semantic roles (`RolePrimary`, `RoleOK`, `RoleAccent`, `RoleFGSubtle`).
- [ ] Dynamic suggestions interpolate runtime values safely via `{{key}}` without panicking on missing context keys.
- [ ] `rich_help_dispatcher` checks partitioned topic groups first and falls back cleanly to embedded Markdown.
- [ ] Running `python 03-ai-scripts/51-helptext-generator.py --check` (or equivalent codegen verifier) exits `0` with zero drifted topics.

---

## 7. Cross-References

- [`09-help-system.md`](./09-help-system.md) — Base embedded `.md` help format and `--help` interception
- [`24-theme-tokens-color-policy-and-table-engine.md`](./24-theme-tokens-color-policy-and-table-engine.md) — Underlying `TermContext`, `ColorPolicy`, and `RoleType` tokens
- [`26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md`](./26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md) — Embedded assets (`//go:embed`, `include_str!/OnceLock`) and Python helpers
