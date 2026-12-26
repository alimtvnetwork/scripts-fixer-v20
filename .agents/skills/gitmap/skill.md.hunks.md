# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ # Parallel Multi-Query Batch AUM Search (Plan 573)
+ # Replaces chained `gitmap aum search ...; echo "---TRACK---"; gitmap aum search ...` calls.
+ # Runs concurrently in one process with single-flight directory walk caching and ---LABEL--- grouping.
+ gitmap aum batch "BE::caliper-pitch-t110@BE" "SCRIPTS_TRACK::caliper-pitch-t110@scripts" "SRC_TRACK::caliper-pitch-t110@src" "EXISTING_ENUMS::class VisionTool@BE" "EXISTING_ENUMS::ToolCodeType@BE" "EXISTING_ENUMS::ToolCodeType@src"
+ gitmap msearch --pattern "caliper-pitch-t110" --dirs "BE,scripts,src" --json
+ # MCP tool: gitmap_aum_batch (accepts queries JSON array or newline/semicolon-separated specs, or pattern + dirs)
+ # Standalone Multi-Instance Orchestration & Loop Runtime (Plan 582)
+ # Pure-Go direct CDP + SQLite + transcript harvester (zero AGM runtime dependency).
+ gitmap orchestrate ls --project gitmap --json
+ gitmap orchestrate instances --json
+ gitmap orchestrate send --instance exec-i --new-chat --wait --prompt "Audit cli/cmdloop"
+ gitmap orchestrate relay --from-instance plan-i --to-instance exec-i --stage-role execute --new-chat --wait
+ gitmap orchestrate chain --prompt "Audit" --stage "scan:p1:Scan repo" --stage "fix:e1:{{prev_output}}"
+ gitmap orchestrate run --plan-instance p1 --execute-instance e1 --verify-instance v1 --blueprint --replan-on-fail --prompt "Ship feature"
+ gitmap orchestrate pause|stop|cancel|resume|watch --session <id>
+ gitmap loop ls --json
+ gitmap loop instances --json
+ gitmap loop run|step|resume|watch <workflowId> [--detach] [--auto-launch] [--from-start]
+ gitmap loop start <workflowId> --wait|--detach
+ gitmap loop retry <workflowId> --from-start
+ # MCP tools: 41 gitmap_loop_* + 16 gitmap_orch_* (57 total); see gitmap-loop-and-orchestration skill.
```
