"""5-minute emoji status telemetry and morning review ambiguity formatter."""
from __future__ import annotations

import time
from scripts.core_constants import TelemetryConstants
from scripts.core_enums import TelemetryStatusType


class TelemetryEmitter:
    """Emit standardized 3-line emoji updates using TelemetryStatusType enums."""

    def __init__(self, interval_seconds: int = TelemetryConstants.DEFAULT_INTERVAL_SECONDS) -> None:
        self.interval_seconds = interval_seconds
        self.last_emit_ts = 0.0

    def is_due(self, now_ts: float | None = None) -> bool:
        """Return True when the configured telemetry interval has elapsed."""
        current = now_ts if now_ts is not None else time.time()

        return (current - self.last_emit_ts) >= self.interval_seconds

    def emit_heartbeat(
        self, completed_summary: str, similarity_pct: float, active_task: str, current_iter: int, max_iter: int,
        ambiguity_note: str = TelemetryConstants.DEFAULT_AMBIGUITY_NOTE,
    ) -> str:
        """Render standardized 3-line emoji telemetry update."""
        ts = time.strftime(TelemetryConstants.UTC_TIME_FORMAT, time.gmtime())
        self.last_emit_ts = time.time()
        lines = (
            f"[{ts}] Progress Update — Our Website",
            f"{TelemetryStatusType.DONE.value}: {completed_summary} (Match: {similarity_pct:.1f}%)",
            f"{TelemetryStatusType.IN_PROGRESS.value}: {active_task} (Iteration {current_iter}/{max_iter})",
            f"{TelemetryStatusType.BLOCKER.value}: {ambiguity_note}",
        )

        return "\n".join(lines)
