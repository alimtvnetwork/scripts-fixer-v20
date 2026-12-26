"""Per-visit discrepancy planner writing checks/<slug>/discrepancies.md."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EncodingConstants, PathConstants, TelemetryConstants


def _format_plan_markdown(slug: str, iteration: int, findings: list[str], fixes: list[str]) -> str:
    ts = datetime.now(timezone.utc).strftime(TelemetryConstants.UTC_ISO_FORMAT)
    gap_lines = "\n".join(f"- {item}" for item in findings)
    fix_lines = "\n".join(f"- {fix}" for fix in fixes)

    return f"# Discrepancy Plan: `{slug}` (Iteration {iteration})\n- **Timestamp UTC:** `{ts}`\n\n## Visual Differences Found\n{gap_lines}\n\n## Planned Python Script / AST / CSS Fixes\n{fix_lines}\n"


def write_discrepancy_plan(
    slug: str, iteration: int, findings: list[str], fixes: list[str], checks_dir: Path | None = None
) -> Result[Path]:
    """Document visual gaps and planned Python AST/CSS edits before modifying WordPress."""
    out = (checks_dir or Path(PathConstants.CHECKS_DIR)) / slug / PathConstants.DISCREPANCIES_FILE
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        out.write_bytes(_format_plan_markdown(slug, iteration, findings, fixes).encode(EncodingConstants.UTF8))
        return Result.ok(out)
    except OSError as err:
        return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, str(err)))
