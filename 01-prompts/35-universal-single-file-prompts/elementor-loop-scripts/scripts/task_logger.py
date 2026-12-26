"""Structured dual-channel console logger for pipeline & CLI operations."""
from __future__ import annotations

from datetime import datetime, timezone


class TaskLogger:
    """Consistent structured stdout status logger."""

    def _stamp(self) -> str:
        return datetime.now(timezone.utc).strftime("%H:%M:%S UTC")

    def info(self, msg: str) -> None:
        """Print informational step status."""
        print(f"[{self._stamp()}] INFO: {msg}")

    def success(self, msg: str) -> None:
        """Print verified success status."""
        print(f"[{self._stamp()}] ✅ {msg}")

    def error(self, msg: str) -> None:
        """Print structured error status."""
        print(f"[{self._stamp()}] ❌ ERROR: {msg}")
