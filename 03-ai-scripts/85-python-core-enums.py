"""Shared enum and log badge definitions for 03-ai-scripts."""
from __future__ import annotations

import importlib
from enum import IntEnum

_core = importlib.import_module("80-python-error-and-json-core")
BaseParsableEnum = _core.BaseParsableEnum


class ActionType(BaseParsableEnum):
    """Universal CLI execution actions."""

    STATUS = "status"
    SCAN = "scan"
    PURGE = "purge"
    RESTART = "restart"
    REPORT = "report"
    HISTORY = "history"


class TaskCategoryType(BaseParsableEnum):
    """Task category classifications."""

    OS_OPTIMIZATION = "os-optimization"
    WINDOWS_TROUBLESHOOTING = "windows-troubleshooting"
    VMWARE_MANAGEMENT = "vmware-management"
    APP_CACHE = "app-cache"
    SYSTEM_CLEANUP = "system-cleanup"


class ExitCodeType(IntEnum):
    """Standardized POSIX and Windows CLI exit codes."""

    SUCCESS = 0
    GENERAL_ERROR = 1
    USAGE_ERROR = 2
    CONFIG_ERROR = 3
    PERMISSION_ERROR = 4
    RUNTIME_ERROR = 5


class LogBadgeConstants:
    """Standardized ANSI badges for console telemetry."""

    OK = "[  OK  ]"
    FAIL = "[ FAIL ]"
    WARN = "[ WARN ]"
    INFO = "[ INFO ]"
    SKIP = "[ SKIP ]"
