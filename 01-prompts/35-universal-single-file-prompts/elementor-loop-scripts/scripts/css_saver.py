"""Persist base, current, modified, and custom CSS artifacts locally under css/."""
from __future__ import annotations

from pathlib import Path
from scripts.app_errors import AppError, Result
from scripts.core_constants import EncodingConstants, PathConstants
from scripts.core_enums import ErrorCodeType


def save_css_artifact(filename: str, css_content: str, css_dir: Path | None = None) -> Result[Path]:
    """Write UTF-8 UNIX-LF stylesheet under css/ for offline diffing."""
    target_dir = css_dir or Path(PathConstants.CSS_DIR)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / filename
    try:
        target.write_bytes(css_content.encode(EncodingConstants.UTF8).replace(b"\r\n", b"\n"))
        return Result.ok(target)
    except OSError as err:
        return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, f"Failed writing CSS {target}: {err}"))
