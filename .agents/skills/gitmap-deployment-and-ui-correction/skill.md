---
name: gitmap-deployment-and-ui-correction
description: >-
  Autonomously diagnose and fix GitMap deployment breaking/hanging during SSH fleet distribution, incorporate battle-tested process swap scripts with retry backoff, strictly filter version rows by selected tool (AGM, GitMap, All), and animate directional glowing transfer arrows in DeployProgressModal.
---

# GitMap Deployment and UI Correction

## Overview
This skill governs the diagnosis, architecture, and repair of SSH fleet distribution for GitMap and Antigravity Manager, ensuring resilient binary replacement without file-lock deadlocks, correct version display by selected tool, and glowing transfer indicators.

## Core Rules & Architecture
1. **Tool-Specific Version Filtering**:
   - `selectedTool === 'agm'`: Render only AGM Current and AGM Target versions.
   - `selectedTool === 'gitmap'`: Render only GitMap Current and GitMap Target versions.
   - `selectedTool === 'all'`: Render both AGM (primary) and GitMap (secondary) version rows.
2. **Directional Glowing Transfer Arrow**:
   - Render `ArrowRight` between Current and Target version spans.
   - When active (`isDeploying && isChecked`): pulse with `text-emerald-400 drop-shadow-[0_0_8px_rgba(52,211,153,0.9)] animate-pulse scale-110`.
   - When idle: render subtle neutral tone `text-zinc-600`.
3. **Resilient Remote Binary Swap**:
   - Terminate target processes before replacement (`Get-Process <proc> | Stop-Process -Force`).
   - Use a 5-step retry loop with 200ms sleep and force-stop on catch.
   - Fall back to timestamped `.bak` if `.old` rename is blocked.
   - Unblock replaced executable with `Unblock-File`.
   - Remove `.old` with `-ErrorAction SilentlyContinue` to avoid terminating on open process handles.
   - Decompose all functions to <= 15 lines with positive boolean naming.
