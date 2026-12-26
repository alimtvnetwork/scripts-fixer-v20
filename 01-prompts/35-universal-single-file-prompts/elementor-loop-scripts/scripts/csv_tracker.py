"""Append-only checks/tracking.csv ledger using CsvConstants, CsvRowKeyType, and TrackingStatusType."""
from __future__ import annotations

import csv
from datetime import datetime, timezone
from pathlib import Path
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import CsvConstants, EncodingConstants, TelemetryConstants
from scripts.core_enums import CsvRowKeyType, TrackingStatusType


def _write_csv_line(csv_path: Path, payload: dict[str, object], is_new: bool) -> None:
    with open(csv_path, EncodingConstants.MODE_APPEND, newline="", encoding=EncodingConstants.UTF8) as handle:
        writer = csv.DictWriter(handle, fieldnames=list(CsvConstants.COLUMNS))
        if is_new:
            writer.writeheader()
        writer.writerow({col: payload.get(col, "") for col in CsvConstants.COLUMNS})


def append_tracking_row(
    csv_path: Path, row: dict[str, object], status: TrackingStatusType = TrackingStatusType.NEEDS_FIX
) -> Result[Path]:
    """Append one audit row to checks/tracking.csv without rewriting existing history."""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    payload = dict(row)
    payload.setdefault(CsvRowKeyType.TIMESTAMP.value, datetime.now(timezone.utc).strftime(TelemetryConstants.UTC_ISO_FORMAT))
    payload.setdefault(CsvRowKeyType.STATUS.value, status.value)
    try:
        _write_csv_line(csv_path, payload, not csv_path.is_file())
        return Result.ok(csv_path)
    except OSError as err:
        return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, str(err)))
