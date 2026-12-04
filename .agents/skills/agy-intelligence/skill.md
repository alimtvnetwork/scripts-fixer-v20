---
name: agy-intelligence
description: >-
  Scan multi-instance Antigravity conversation stores, decode read-only SQLite step DB blobs and transcripts, generate secret-scrubbed 12,000-character AI context handoff digests, compute file hotspots, and export HeatmapActionLog records via 'gitmap intel' and 'gitmap_intel'.
---

# Antigravity Intelligence (`gitmap intel`)

This skill documents GitMap's native Antigravity Intelligence subsystem (`cli/store/agyinteldb`, `cli/cmdagyintel`, `gitmap intel`, and MCP `gitmap_intel`), porting `repo-cache/20-anti-gravity-intelligence` into zero-CGO pure Go with read-only SQLite isolation and Split-DB persistence (`.gitmap/data/agyintel/sql.db`).

## 1. Key Capabilities & Safety Invariants

- **Multi-Instance Locator (`instances`, `scan`):** Discovers default Antigravity home (`~/.gemini/antigravity`) and isolated instance sandboxes (`~/.antigravity_tools/instances/<id>/home/.gemini/antigravity`) across Windows, macOS, and Linux without cross-instance pollution.
- **Read-Only Step DB + Transcript Ingestion (`analyze`, `export`):** Opens `conversation_summaries.db` and per-conversation `.pb`/SQLite step stores using URI `?mode=ro`, decodes protobuf/BLOB ASCII segments and `transcript_full.jsonl` > `transcript.jsonl`, and recursively unwraps double-encoded JSON tool arguments.
- **Secret Scrubbing Before Disk/Feed Output:** Redacts `sk-*`, `ghp_*`, `glpat-*`, Bearer tokens, URL credentials, and password flags prior to SQLite persistence or Markdown/JSON export.
- **Secret-Scrubbed Context Digest (`feed`):** Emits a budget-enforced (~12,000-character default via `--max-chars`) 4-section Markdown briefing (Session Overview, Recent Turns & Decisions, Error & Failure Trail, File Hotspots & Compound Commands).
- **Heatmap Bridge (`heatmap-export`, `sync`):** Computes `HotspotScore` per touched relative file path and maps `DecisionStreams` / `FileAccessEvents` into `HeatmapActionLog`-compatible records without colliding with `repodb/heatmap.db`.

## 2. CLI & MCP Command Reference

```bash
# List discovered Antigravity instances and sandbox counts
gitmap intel instances [--json]

# Scan and ingest conversations into .gitmap/data/agyintel/sql.db (read-only source access)
gitmap intel scan [--instance <id> | --all-instances] [--dry-run] [--json]

# Inspect full turn metrics, tool calls, compound commands, and BLOB errors for one conversation
gitmap intel analyze --conversation <uuid> [--instance <id>] [--json]

# Emit compact ~12,000-char 4-section Markdown AI handoff feed
gitmap intel feed [--instance <id>] [--max-chars 12000] [--json]

# Inspect chronological reasoning decisions and hotspot scores
gitmap intel decisions --conversation <uuid> [--json]

# Export HeatmapActionLog-compatible records and sync Split-DB state
gitmap intel heatmap-export [--instance <id>] [--out heatmap.json] [--json]
```

- **MCP Tool:** `gitmap_intel` with `action` in `instances`, `scan`, `analyze`, `export`, `feed`, `decisions`, `heatmap-export`, `sync`.
