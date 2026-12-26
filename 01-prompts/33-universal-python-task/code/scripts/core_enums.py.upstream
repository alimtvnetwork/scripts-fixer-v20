"""Core strongly-typed enums for universal Python task automation."""

from __future__ import annotations

from enum import Enum, IntEnum
from typing import TypeVar
from app_errors import AppError, Result

E = TypeVar("E", bound="BaseParsableEnum")

class BaseParsableEnum(str, Enum):
    """Base parsable string enum with monadic parsing."""
    @classmethod
    def all_values(cls) -> list[str]:
        """Return list of all registered enum string values."""
        return [item.value for item in cls]

    @classmethod
    def is_valid(cls, raw_value: str) -> bool:
        """Return True if string matches a registered enum value."""
        return cls.parse(raw_value).is_safe

    @classmethod
    def parse(cls: type[E], raw_value: str) -> Result[E]:
        """Monadically parse string into enum member."""
        norm = raw_value.strip().lower()
        compact = norm.replace("_", "").replace("-", "")
        for item in cls:
            item_compact = item.value.replace("_", "").replace("-", "")
            is_match = item.value == norm or item_compact == compact
            if is_match:
                return Result.ok(item)

        err_msg = f"Invalid {cls.__name__}: '{raw_value}'. Allowed: {cls.all_values()}"

        return Result.fail(AppError("VALIDATION_ERROR", err_msg, "parse", {"raw": raw_value}))

class AppErrorCodeType(str, Enum):
    """Domain-specific error code classifications."""
    SYSTEM_ERROR = "SYSTEM_ERROR"
    IO_ERROR = "IO_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    PERMISSION_ERROR = "PERMISSION_ERROR"
    TIMEOUT_ERROR = "TIMEOUT_ERROR"
    NOT_FOUND_ERROR = "NOT_FOUND_ERROR"
    COMMAND_ERROR = "COMMAND_ERROR"
    DATABASE_ERROR = "DATABASE_ERROR"
    BROWSER_ERROR = "BROWSER_ERROR"
    ELEMENT_NOT_FOUND_ERROR = "ELEMENT_NOT_FOUND_ERROR"
    OVERLAY_BLOCKED_ERROR = "OVERLAY_BLOCKED_ERROR"
    VERIFICATION_ERROR = "VERIFICATION_ERROR"
    UNKNOWN_ERROR = "UNKNOWN_ERROR"

class ActionType(BaseParsableEnum):
    """Universal CLI execution actions."""
    STATUS = "status"
    SCAN = "scan"
    PURGE = "purge"
    RESTART = "restart"
    REPORT = "report"
    HISTORY = "history"
    TEST = "test"
    CLEAN_TEMP = "clean-temp"
    RESET_NET = "reset-net"
    GIT_SYNC = "git-sync"
    PIPELINE = "pipeline"
    RUN_FLOW = "run-flow"

    def label(self) -> str:
        """Human-readable display label."""
        labels = {ActionType.STATUS: "Check Status", ActionType.SCAN: "Scan Targets", ActionType.PURGE: "Purge Cleanable Files", ActionType.RESTART: "Restart Service", ActionType.REPORT: "Generate Report", ActionType.HISTORY: "View Task History", ActionType.TEST: "Run Test Suite", ActionType.CLEAN_TEMP: "Clean Temp Caches", ActionType.RESET_NET: "Reset Network Routing", ActionType.GIT_SYNC: "Sync Git Repositories", ActionType.PIPELINE: "Execute Pipeline", ActionType.RUN_FLOW: "Run XPath Flow"}

        return labels.get(self, self.value)

class TaskCategoryType(BaseParsableEnum):
    """Task category classifications."""
    OS_OPTIMIZATION = "os-optimization"
    WINDOWS_TROUBLESHOOTING = "windows-troubleshooting"
    VMWARE_MANAGEMENT = "vmware-management"
    APP_CACHE = "app-cache"
    SYSTEM_CLEANUP = "system-cleanup"
    TEMP_FILES = "temp-files"
    BROWSER_AUTOMATION = "browser-automation"

    def label(self) -> str:
        """Human-readable display label."""
        overrides = {TaskCategoryType.OS_OPTIMIZATION: "OS Optimization", TaskCategoryType.VMWARE_MANAGEMENT: "VMware Management", TaskCategoryType.APP_CACHE: "Application Cache", TaskCategoryType.TEMP_FILES: "Temporary Files"}
        fallback = self.value.replace("-", " ").title()

        return overrides.get(self, fallback)

class ExitCodeType(IntEnum):
    """Standardized POSIX and Windows CLI exit codes."""
    SUCCESS = 0
    GENERAL_ERROR = 1
    USAGE_ERROR = 2
    CONFIG_ERROR = 3
    PERMISSION_ERROR = 4
    RUNTIME_ERROR = 5
    TIMEOUT_ERROR = 124

class TargetStatusType(BaseParsableEnum):
    """Target execution state outcomes."""
    ACTIVE = "active"
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    STOPPED = "stopped"
    CLEANED = "cleaned"
    ALREADY_CLEAN = "already-clean"
    UPDATED = "updated"
    ALREADY_CURRENT = "already-current"
    SKIPPED = "skipped"
    SKIPPED_PROTECTED = "skipped-protected"
    DRY_RUN = "dry-run"
    FAILED = "failed"

class CleanupRiskType(BaseParsableEnum):
    """Safety and risk levels for cleanup actions."""
    SAFE = "safe"
    CAUTION = "caution"
    DANGER = "danger"

class LogLevelType(BaseParsableEnum):
    """Logging severity levels."""
    INFO = "info"
    WARN = "warn"
    ERROR = "error"
    DEBUG = "debug"

class OsCacheType(BaseParsableEnum):
    """Operating system and application cache types."""
    USER_TEMP = "user-temp"
    SYSTEM_TEMP = "system-temp"
    PIP = "pip"
    NPM = "npm"
    GRADLE = "gradle"

class WindowsServiceType(BaseParsableEnum):
    """Managed Windows services."""
    AUDIO = "audio"
    SPOOLER = "spooler"
    WINDOWS_UPDATE = "windows-update"

class GitSyncFormatType(BaseParsableEnum):
    """Supported input file formats for repository synchronization."""
    TEXT = "text"
    JSON = "json"
    MARKDOWN = "markdown"

class TableType(BaseParsableEnum):
    """PascalCase SQLite database table names."""
    TASK_EXECUTIONS = "TaskExecutions"
    CREDENTIALS = "Credentials"
    WP_CREDENTIALS = "WpCredentials"
    PAGE_BACKUPS = "PageBackups"
    AUDIT_LOGS = "AuditLogs"

class FlowStepActionType(BaseParsableEnum):
    """Declarative XPath/CDP flow step actions."""
    NAVIGATE_URL = "navigate_url"
    WAIT_READY = "wait_ready"
    WAIT_ABSENT = "wait_absent"
    CLICK = "click"
    POINTER_CLICK = "pointer_click"
    TYPE_TEXT = "type_text"
    CLEAR_INPUT = "clear_input"
    PRESS_KEY = "press_key"
    SCROLL = "scroll"
    TOGGLE_ALL_SWITCHES = "toggle_all_switches"
    EXTRACT_TEXT = "extract_text"
    EXTRACT_LIST = "extract_list"
    VERIFY_CONDITION = "verify_condition"
    POLL_UNTIL = "poll_until"
    SLEEP = "sleep"

FlowActionType = FlowStepActionType

class VerificationModeType(BaseParsableEnum):
    """Post-action DOM/URL verification modes."""
    ANY_PRESENT = "any_present"
    ALL_PRESENT = "all_present"
    NONE_PRESENT = "none_present"
    ATTR_EQUALS = "attr_equals"
    TEXT_CONTAINS = "text_contains"
    URL_MATCHES = "url_matches"
    JS_EXPR = "js_expr"

class SelectorStrategyType(BaseParsableEnum):
    """Selector precedence strategies."""
    XPATH_FIRST = "xpath_first"
    CSS_FALLBACK = "css_fallback"
    BUTTON_CONFIG = "button_config"
    COORDS_RATIO = "coords_ratio"

class OverlayStrategyType(BaseParsableEnum):
    """Overlay occlusion avoidance modes."""
    ELEMENT_FROM_POINT = "element_from_point"
    SAFE_INTERIOR_PROBE = "safe_interior_probe"
    SCROLL_OFFSET_RETRY = "scroll_offset_retry"
