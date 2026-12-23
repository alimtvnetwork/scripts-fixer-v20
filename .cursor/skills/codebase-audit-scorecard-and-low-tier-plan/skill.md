---
name: codebase-audit-scorecard-and-low-tier-plan
description: "Executes the Codebase Audit, Scorecard & Low-Tier Remediation Plan prompt. Acts as an independent external audit expert, discovers repo coding guidelines, scores 9 parameters in a table, flags conflicts, index impact, generic types, swallowed errors, and unsafe logging, and—only when issues are found—outputs a detailed plan plus a 100% self-contained execution instruction for Gemini Hydrogen (Low) and a Final Inspection."
---

# Codebase Audit, Scorecard & Low-Tier Remediation Plan

> **Invocation:** `@[codebase-audit-scorecard-and-low-tier-plan](directory;.agents/skills/codebase-audit-scorecard-and-low-tier-plan)`

Source prompt: `01-prompts/30-improvements/11-codebase-audit-scorecard-and-low-tier-plan.md`

## Instructions

1. Read `01-prompts/30-improvements/11-codebase-audit-scorecard-and-low-tier-plan.md` in full before doing the task.
2. Execute that prompt verbatim. It is the source of truth for this workflow.
3. A direct instruction in the current user message overrides the prompt when they conflict.
4. Do not shorten, paraphrase, omit checklist items, or emit dangling references in Section E of the generated execution instruction.

## Goal

Deliver a guidelines-aligned external codebase audit with a 9-parameter scorecard table, conflict review, conditional remediation plan, fully self-contained low-tier execution prompt (for Gemini Hydrogen Low), and formal Final Inspection—skipping planning when the codebase is genuinely 10/10 clean.
