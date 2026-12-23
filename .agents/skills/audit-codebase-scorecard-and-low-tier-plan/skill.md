---
name: audit-codebase-scorecard-and-low-tier-plan
description: "Executes the Audit Codebase, Scorecard & Low-Tier Remediation Plan prompt. Acts as an independent external audit expert, discovers repo coding guidelines, scores 10 parameters in a table (including a lightweight CSS-unit & font spot-check referencing the separate design system spec), flags conflicts, index impact, generic types, swallowed errors, and unsafe logging, and—only when issues are found—outputs a detailed plan plus a 100% self-contained execution instruction for Gemini Hydrogen (Low) and a Final Inspection."
---

# Audit Codebase, Scorecard & Low-Tier Remediation Plan

> **Invocation:** `@[audit-codebase-scorecard-and-low-tier-plan](directory;.agents/skills/audit-codebase-scorecard-and-low-tier-plan)`

Source prompt: `01-prompts/30-improvements/11-audit-codebase-scorecard-and-low-tier-plan.md`

## Instructions

1. Read `01-prompts/30-improvements/11-audit-codebase-scorecard-and-low-tier-plan.md` in full before doing the task.
2. Execute that prompt verbatim. It is the source of truth for this workflow.
3. A direct instruction in the current user message overrides the prompt when they conflict.
4. Keep full design-system audits separate (link to `02-spec/07-design-system/75-css-units-typography-search-ux-and-f-pattern-layout.md` rather than expanding the code audit), never emit dangling references in Section E, and output **strictly ONE single unbroken copyable code block** (outer 4-backtick fence `` ````text ``, zero split batches or nested triple-backtick breakage) for Section E.

## Goal

Deliver a guidelines-aligned external codebase audit with a 10-parameter scorecard table, conflict review, conditional remediation plan, fully self-contained low-tier execution prompt (for Gemini Hydrogen Low), and formal Final Inspection—skipping planning when the codebase is genuinely 10/10 clean.
