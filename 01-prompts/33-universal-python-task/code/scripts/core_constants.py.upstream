"""Core immutable constants for universal Python task automation."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Final


class AnsiColorConstants:
    """ANSI terminal styling and color escape sequences."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    GRAY = "\033[90m"

class LogBadgeConstants:
    """Standardized ANSI badges for console telemetry."""
    OK = "[  OK  ]"
    FAIL = "[ FAIL ]"
    WARN = "[ WARN ]"
    INFO = "[ INFO ]"
    SKIP = "[ SKIP ]"
    AUDIT = "[ AUDT ]"

class SoftwarePackageConstants:
    """Software package identifiers and package manager commands."""
    CHOCOLATEY = "choco"
    WINGET = "winget"
    VSCODE = "code"
    CURSOR = "cursor"
    GIT = "git"
    PYTHON = "python"
    VMWARE = "vmware"
    WHATSAPP = "WhatsApp"
    CLAUDE_DESKTOP = "Claude"

class OsPathConstants:
    """Standard operating system and directory cache paths resolved dynamically."""
    DEFAULT_LOGS_DIR = "logs"
    DEFAULT_LOG_FILE = "logs/task.log"
    DEFAULT_SUMMARY_FILE = "logs/taskSummary.json"
    WINDOWS_TEMP = ""
    USER_TEMP = ""
    PREFETCH = ""
    CRASH_DUMPS = ""

    @classmethod
    def get_system_root(cls) -> Path:
        """Resolve OS system root dynamically without hardcoded drive paths."""
        is_win = os.name == "nt"
        if not is_win:
            return Path("/")

        drive = os.environ.get("SystemDrive") or "C:"
        resolved = os.environ.get("SystemRoot") or os.environ.get("WINDIR") or f"{drive}{os.sep}Windows"

        return Path(resolved)

    @classmethod
    def get_windows_temp(cls) -> Path:
        """Resolve system temporary directory dynamically."""
        return cls.get_system_root() / "Temp" if os.name == "nt" else Path("/tmp")

    @classmethod
    def get_user_temp(cls) -> Path:
        """Resolve user temporary directory via tempfile."""
        return Path(tempfile.gettempdir())

    @classmethod
    def get_prefetch(cls) -> Path:
        """Resolve Windows prefetch directory dynamically."""
        return cls.get_system_root() / "Prefetch" if os.name == "nt" else cls.get_user_temp() / "prefetch"

    @classmethod
    def get_crash_dumps(cls) -> Path:
        """Resolve system crash dumps directory dynamically."""
        is_win = os.name == "nt"
        if is_win:
            return cls.get_system_root() / "Minidump"

        var_crash = Path("/var/crash")
        has_var_crash = var_crash.exists()

        return var_crash if has_var_crash else cls.get_user_temp()

OsPathConstants.WINDOWS_TEMP = str(OsPathConstants.get_windows_temp())
OsPathConstants.USER_TEMP = str(OsPathConstants.get_user_temp())
OsPathConstants.PREFETCH = str(OsPathConstants.get_prefetch())
OsPathConstants.CRASH_DUMPS = str(OsPathConstants.get_crash_dumps())

class ProtectedNameConstants:
    """Files and patterns strictly protected from deletion or modification."""
    GITKEEP = ".gitkeep"
    CONFIG_JSON = "config.json"
    SETTINGS_JSON = "settings.json"
    ENV_FILE = ".env"
    PROTECTED_EXTENSIONS = (".git", ".svn", ".hg")

class StepTargetConstants:
    """Canonical step target identifiers borrowed from OS optimization."""
    DISM_CLEANUP = "DISM Component Store"
    WINDOWS_UPDATES = "Windows Updates"
    STALE_BUILD_TARGETS = "Stale Build Targets"
    DEVTOOLS_CACHES = "Dev Tools Caches"
    GITMAP_SCAN = "GitMap Work Scan"
    ANTIGRAVITY_CLEANUP = "Antigravity Chats"
    CURSOR_CHAT_SYNC = "Cursor Chat Sync"
    WORKDIR_FLEET = "Work Directory Fleet"

class ProjectNameConstants:
    """Canonical repository and project identifiers across fleet."""
    GITMAP = "gitmap"
    ANTIGRAVITY_MANAGER = "Antigravity-Manager"
    REPO_CACHE = "repo-cache"
    CAT_MY = "cat-my"
    LARA_PUBLISHING = "lara-publishing"
    WP_EXAM = "wp-exam"

class CursorSyncConstants:
    """SQLite tables and keys used during Cursor chat state sync."""
    TABLE_ITEM_TABLE = "ItemTable"
    TABLE_CURSOR_DISK_KV = "cursorDiskKV"
    TABLE_COMPOSER_HEADERS = "composerHeaders"
    KEY_CURSOR_AUTH_PREFIX = "cursorAuth/"
    KEY_COMPOSER_DATA_PREFIX = "composerData:"

class WindowsServiceConstants:
    """Canonical Windows service identifiers."""
    AUDIO_SRV = "AudioSrv"
    PRINT_SPOOLER = "Spooler"
    WINDOWS_UPDATE = "wuauserv"
    VMWARE_NAT = "VMnetDHCP"

class OsCachePathConstants:
    """Common OS-level cache directory relative and dynamic patterns."""
    SYSTEM_TEMP = OsPathConstants.WINDOWS_TEMP
    USER_TEMP = "TEMP"
    PIP_CACHE = os.path.join("pip", "cache")
    NPM_CACHE = "npm-cache"
    GRADLE_CACHE = os.path.join(".gradle", "caches")

class TimeoutConstants:
    """Execution timeout thresholds in seconds."""
    DEFAULT_TIMEOUT_SEC = 15
    LONG_TIMEOUT_SEC = 60

class GitSyncConstants:
    """Git repository synchronization defaults and SSH prefixes."""
    DEFAULT_WORKERS = 4
    SSH_PREFIX = "git@github.com:"
    HTTPS_PREFIX = "https://github.com/"
    CONFIG_FILENAME = "config.json"

class TableConstants:
    """PascalCase SQLite database table names."""
    TASK_EXECUTIONS: Final[str] = "TaskExecutions"
    CREDENTIALS: Final[str] = "Credentials"
    WP_CREDENTIALS: Final[str] = "WpCredentials"
    PAGE_BACKUPS: Final[str] = "PageBackups"
    AUDIT_LOGS: Final[str] = "AuditLogs"

class EnvConstants:
    """Canonical environment configuration keys and defaults."""
    ENV_WORK: Final[str] = "WORK"
    ENV_GITMAP_WORK_DIR: Final[str] = "GITMAP_WORK_DIR"
    SECTION_ENVIRONMENT: Final[str] = "environment"
    DEFAULT_CONFIG_PATH: Final[str] = "config/env.ini"

class EncodingConstants:
    """Standard character encoding format constants."""
    UTF8: Final[str] = "utf-8"
    ASCII: Final[str] = "ascii"
    UTF16: Final[str] = "utf-16"
    LATIN1: Final[str] = "latin-1"

class XPathFlowConstants:
    """Config-driven XPath flow engine defaults and occlusion settings."""
    DEFAULT_FLOW_CONFIG_PATH: Final[str] = "config/xpath-flows.json"
    DEFAULT_SELECTOR_STRATEGY: Final[str] = "xpath_first"
    DEFAULT_TIMEOUT_MS: Final[int] = 6000
    DEFAULT_POLL_INTERVAL_MS: Final[int] = 250
    DEFAULT_RETRY_COUNT: Final[int] = 2
    MIN_OPACITY_THRESHOLD: Final[float] = 0.05
    DEFAULT_AVOID_TEXTS: Final[tuple[str, ...]] = ("learn more", "privacy policy", "terms of service")

class CdpTimeoutConstants:
    """ID-correlated CDP transport and URL validation constants."""
    RECV_POLL_INTERVAL_SEC: Final[float] = 0.1
    EVAL_TIMEOUT_MS: Final[int] = 6000
    HYDRATION_TIMEOUT_MS: Final[int] = 12000
    STEP_SETTLE_MAX_MS: Final[int] = 2000
    ALLOWED_URL_SCHEMES: Final[tuple[str, ...]] = ("http://", "https://")
