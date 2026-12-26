"""Self-contained checks/report.html builder using Result[Path] and PathConstants."""
from __future__ import annotations

import csv
import html
import json
from pathlib import Path
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EncodingConstants, PathConstants
from scripts.core_enums import CsvRowKeyType
from scripts.pipeline_engine import FileSystemCache

TEMPLATE_DEFAULT = Path(__file__).resolve().parent.parent / PathConstants.TEMPLATES_DIR / PathConstants.REPORT_TEMPLATE_NAME


def build_snapshot_from_csv(csv_path: Path) -> list[dict[str, str]]:
    """Read latest non-clone rows per (page_slug, viewport) from checks/tracking.csv."""
    if not csv_path.is_file():
        return []

    latest: dict[tuple[str, str], dict[str, str]] = {}
    with open(csv_path, EncodingConstants.MODE_READ, encoding=EncodingConstants.UTF8, newline="") as handle:
        for row in csv.DictReader(handle):
            vp = row.get(CsvRowKeyType.VIEWPORT.value, "")
            if vp != CsvRowKeyType.CLONE_MARKER.value:
                latest[(row.get(CsvRowKeyType.PAGE_SLUG.value, ""), vp)] = row

    return list(latest.values())


def _write_rendered_html(report_path: Path, rendered: str) -> Result[Path]:
    report_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        report_path.write_bytes(rendered.encode(EncodingConstants.UTF8).replace(b"\r\n", b"\n"))
        return Result.ok(report_path)
    except OSError as err:
        return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, str(err)))


def render_report(
    csv_path: Path, report_path: Path, cache: FileSystemCache | None = None, template_path: Path = TEMPLATE_DEFAULT
) -> Result[Path]:
    """Build checks/report.html cleanly by adding snapshot JSON into the report template."""
    fs_cache = cache or FileSystemCache()
    tmpl_res = fs_cache.get_or_load(template_path)
    if tmpl_res.is_failure:
        return Result.fail(tmpl_res.error)

    payload = html.escape(json.dumps(build_snapshot_from_csv(csv_path), ensure_ascii=False), quote=False)

    return _write_rendered_html(report_path, tmpl_res.value.replace(PathConstants.REPORT_SNAPSHOT_TOKEN, payload))
