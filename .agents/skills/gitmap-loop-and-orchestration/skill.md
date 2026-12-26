---
name: gitmap-loop-and-orchestration
description: >-
  Operate GitMap's standalone pure-Go Loop Engineering runtime (`gitmap loop` /
  `gitmap loop-studio` / `gitmap le`), multi-instance Orchestration engine
  (`gitmap orchestrate` / `gitmap orch`), direct CDP relay and single-query
  inventory (`ls`), 41 `gitmap_loop_*` and 16 `gitmap_orch_*` MCP tools (57
  total), and loopback `/api/loop/*` & `/api/orchestrate/*` REST/SSE endpoints
  backed by Split-DB SQLite with zero AGM runtime dependency.
---

# GitMap Standalone Loop Engineering & Multi-Instance Orchestration

Use this skill when discovering live Antigravity IDE instances, sending or
relaying turns directly across instances, running Plan->Execute->Verify
pipelines or custom N-stage chains, driving Loop Engineering graphs, or
automating workflows via CLI, MCP (`57` tools), or loopback REST/SSE.

## 1. CLI Commands

### Orchestration (`gitmap orchestrate` | `gitmap orch`)
Pure-Go standalone engine (`cli/agyruntime` + `cli/cmdorchestrate` + `cli/store/orchdb`):

- Inventory & probes: `ls [--project <slug>] [--instance <id>] [--running-only] [--json]`, `instances [--json]`, `verify-ide`, `diagnose`
- Direct dispatch & relay: `send --instance <id> [--conv <id>|--new-chat] --prompt <text> [--wait]`, `relay --from-instance <a> --to-instance <b> [--stage-role <r>] [--new-chat] [--wait]`, `chain --prompt <goal> --stage <name>:<inst>:<prompt> [--stages-file <json>]`
- Live PEV pipeline: `run --plan-instance <p> --execute-instance <e> --verify-instance <v> --prompt <text> [--blueprint] [--replan-on-fail] [--max-verify-retries N] [--execute-rounds N] [--notify] [--detach]`
- Session lifecycle & export: `list`, `start`, `show`, `status`, `trace`, `audit`, `handoff`, `queue`, `watch`, `pause`, `stop`, `cancel`, `resume`, `export --format md|sqlite --out <dir>`, `harvest`
- Loop controller: `loop-config`, `loop-status`, `loop-start [--run]`, `loop-pause`, `loop-stop`, `loop-advance`

### Loop Engineering (`gitmap loop` | `gitmap loop-studio` | `gitmap le`)
Legacy agent-loop commands (`keep-alive`, `watch-file`, `feed-ai`, `command`,
`status`) remain unchanged under `gitmap loop`. All studio subcommands route to
`cli/cmdloop` (`loop_engineering_root.db` + `loop_engineering_tasks/<id>.db`):

- Inventory & catalog: `ls [--project <slug>] [--instance <id>] [--running-only] [--json]`, `instances [--json]`, `patterns`, `gitmap-commands`, `mcp-help`, `help`
- Live execution: `run <wfId>`, `step <wfId>`, `resume <wfId>`, `watch <wfId>`, `start <wfId> [--wait|--detach]`, `retry <wfId> [--from-start]`
- Lifecycle & inspection: `list`, `create`, `pause`, `stop`, `cancel`, `queue`, `show`, `snapshot` / `viz` (`--ascii`), `history`, `report` / `diag`, `debug-logs`, `runs`, `comm-history`
- Graph edits (Undo/Redo): `add-node`, `update-node`, `delete-node`, `connect`, `group`, `clone`, `set-post-action`, `undo`, `redo`, `test` / `dry-run`
- Multi-terminal steps: `terminal list|add|update|rm|run` (`shell`, `powershell`, `nodejs`, `python`, `go`, `gitmap`; phases: `pre`, `post`, `end_of_workflow`)
- Customization: `customize-ui`, `custom-node-type`, `node-colors`, `prompt-category`, `prompt-template`, `ui-theme`

Always pass `--data-dir <temp-dir>` during isolated tests or dry runs, and
add `--json` for machine-readable output.

## 2. MCP Tools (`57` Total)

### Loop Engineering (`41` `gitmap_loop_*` tools)
- Live & inventory (`4` new): `gitmap_loop_run`, `gitmap_loop_step`, `gitmap_loop_ls`, `gitmap_loop_instances` (`gitmap_loop_start` also accepts `is_wait`, `is_detach`, `is_auto_launch`, `max_steps`)
- Catalog/read: `gitmap_loop_list_patterns`, `gitmap_loop_list_workflows`, `gitmap_loop_get_workflow`, `gitmap_loop_dry_run_test`, `gitmap_loop_status`, `gitmap_loop_debug_logs`, `gitmap_loop_gitmap_commands_list`, `gitmap_loop_workbench_snapshot`, `gitmap_loop_history_list`, `gitmap_loop_bug_report`, `gitmap_loop_help`, `gitmap_loop_comm_history`, `gitmap_loop_queue_list`
- Lifecycle/graph: `gitmap_loop_create_workflow`, `gitmap_loop_add_node`, `gitmap_loop_update_node`, `gitmap_loop_delete_node`, `gitmap_loop_connect_nodes`, `gitmap_loop_group_nodes`, `gitmap_loop_clone_nodes`, `gitmap_loop_set_post_action`, `gitmap_loop_start`, `gitmap_loop_pause`, `gitmap_loop_stop`, `gitmap_loop_undo`, `gitmap_loop_redo`
- Terminals: `gitmap_loop_terminal_list`, `gitmap_loop_terminal_add`, `gitmap_loop_terminal_update`, `gitmap_loop_terminal_delete`, `gitmap_loop_terminal_run`
- Customization: `gitmap_loop_customize_ui`, `gitmap_loop_custom_node_type`, `gitmap_loop_node_colors`, `gitmap_loop_prompt_category`, `gitmap_loop_prompt_template`, `gitmap_loop_ui_theme`

### Orchestration (`16` `gitmap_orch_*` tools)
- Live & inventory (`8` new): `gitmap_orch_run`, `gitmap_orch_relay`, `gitmap_orch_chain`, `gitmap_orch_send`, `gitmap_orch_ls`, `gitmap_orch_instances`, `gitmap_orch_control`, `gitmap_orch_help`
- Core & persistence: `gitmap_orch_list`, `gitmap_orch_start`, `gitmap_orch_show`, `gitmap_orch_trace`, `gitmap_orch_queue`, `gitmap_orch_diagnose`, `gitmap_orch_loop_control`, `gitmap_orch_export`

All MCP calls reject forbidden secret keys (`token`, `password`, `api_key`,
etc.) via `validateNoForbiddenMCPSecrets` and scrub outputs through
`cli/redactutil.ScrubString`.

## 3. Loopback REST & SSE Endpoints
Mounted inside `cli/cmdmcp/http_server.go` behind `wrapMcpHostGuard` (`403` on untrusted `Host`/`Origin`):

- `/api/orchestrate/`: `GET ls|instances|status|queue|diagnose`, `POST send|relay|chain`, `GET|POST sessions`, `GET sessions/{id}/show|trace|audit|stream`, `POST sessions/{id}/run|pause|stop|cancel|resume|export`
- `/api/loop/`: `GET ls|instances|help|patterns|gitmap-commands`, `GET|POST workflows`, `GET workflows/{id}/snapshot|history|report|stream`, `POST workflows/{id}/run|step|resume|retry|start|pause|stop|dry-run|undo|redo`, terminal CRUD/run routes

## 4. Architecture & Reference Specs
- Zero AGM runtime dependency: never calls `127.0.0.1:8045`, `127.0.0.1:19527`, or `agm` CLI.
- Acyclic standalone package: `cli/agyruntime/` (reuses `cli/cmdcdp` and `cli/osutil` only).
- Detached workers: hidden `CREATE_NO_WINDOW` subprocesses with PID lockfiles and clean SIGINT/SIGTERM pause handling.
- Spec packets: `02-spec/21-app/581-agm-loop-and-orchestration-cli-mcp/readme.md`, `02-spec/21-app/582-standalone-cli-multi-instance-orchestration-and-loop-runtime/readme.md`
- Byte enums: `cli/enums/agy*`, `cli/enums/loop*`, `cli/enums/orch*`
