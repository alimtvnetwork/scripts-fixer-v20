---
name: read-memory-latest
description: "Executes the Memory Retrieval, Git Commit History & Project Context Ingestion prompt. Load the project's identity, specifications, conventions, active plans, recent git commit history, and Root Cause Analysis. Use when the user asks to run read-memory-latest, or the task is about reading memory, writing memory, proofreading, or conversation logs."
---

# Memory Retrieval, Git Commit History & Project Context Ingestion

> **Invocation:** `@[read-memory-latest](directory;.agents/skills/read-memory-latest)`

Source prompt: `01-prompts/03-read-write/03-read-memory-latest.md`

## Instructions

1. Read `01-prompts/03-read-write/03-read-memory-latest.md` in full before doing the task.
2. Execute that prompt verbatim. It is the source of truth for this workflow.
3. A direct instruction in the current user message overrides the prompt when they conflict.
4. Do not shorten, paraphrase, or skip checklist items in the source prompt.

## Goal

Load the project's identity, specifications, coding-guideline mirrors (`.ai-memory/coding-guidelines.md`, `.cursorrules`, `02-spec/17-consolidated-guidelines/34-compiled-simple-coding-guidelines.md`), `.ai-memory/learned/` (including session `*chat-history*` ledgers with user prompts, short discussion/responses, and files read/modified per task), active plans, recent git commit history, and Root Cause Analysis.
