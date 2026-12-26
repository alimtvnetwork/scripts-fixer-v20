# AI Merge Hunk Packet: `core_constants.py`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ from typing import Final
+     WINDOWS_TEMP = ""
+     USER_TEMP = ""
+     PREFETCH = ""
+     CRASH_DUMPS = ""
+         """Resolve OS system root dynamically without hardcoded drive paths."""
+         is_win = os.name == "nt"
+         if not is_win:
+             return Path("/")
+         drive = os.environ.get("SystemDrive") or "C:"
+         resolved = os.environ.get("SystemRoot") or os.environ.get("WINDIR") or f"{drive}{os.sep}Windows"
+         return Path(resolved)
+         return cls.get_system_root() / "Temp" if os.name == "nt" else Path("/tmp")
+         """Resolve user temporary directory via tempfile."""
+         return Path(tempfile.gettempdir())
+         return cls.get_system_root() / "Prefetch" if os.name == "nt" else cls.get_user_temp() / "prefetch"
+         """Resolve system crash dumps directory dynamically."""
+         is_win = os.name == "nt"
+         if is_win:
+             return cls.get_system_root() / "Minidump"
+         var_crash = Path("/var/crash")
+         has_var_crash = var_crash.exists()
+         return var_crash if has_var_crash else cls.get_user_temp()
+ OsPathConstants.WINDOWS_TEMP = str(OsPathConstants.get_windows_temp())
+ OsPathConstants.USER_TEMP = str(OsPathConstants.get_user_temp())
+ OsPathConstants.PREFETCH = str(OsPathConstants.get_prefetch())
+ OsPathConstants.CRASH_DUMPS = str(OsPathConstants.get_crash_dumps())
+     """Common OS-level cache directory relative and dynamic patterns."""
+     SYSTEM_TEMP = OsPathConstants.WINDOWS_TEMP
+     PIP_CACHE = os.path.join("pip", "cache")
+     NPM_CACHE = "npm-cache"
+     GRADLE_CACHE = os.path.join(".gradle", "caches")
+     """PascalCase SQLite database table names."""
+     TASK_EXECUTIONS: Final[str] = "TaskExecutions"
+     CREDENTIALS: Final[str] = "Credentials"
+     WP_CREDENTIALS: Final[str] = "WpCredentials"
+     PAGE_BACKUPS: Final[str] = "PageBackups"
+     AUDIT_LOGS: Final[str] = "AuditLogs"
+     ENV_WORK: Final[str] = "WORK"
+     ENV_GITMAP_WORK_DIR: Final[str] = "GITMAP_WORK_DIR"
+     SECTION_ENVIRONMENT: Final[str] = "environment"
+     DEFAULT_CONFIG_PATH: Final[str] = "config/env.ini"
+     UTF8: Final[str] = "utf-8"
+     ASCII: Final[str] = "ascii"
+     UTF16: Final[str] = "utf-16"
+     LATIN1: Final[str] = "latin-1"
+ class XPathFlowConstants:
+     """Config-driven XPath flow engine defaults and occlusion settings."""
+     DEFAULT_FLOW_CONFIG_PATH: Final[str] = "config/xpath-flows.json"
+     DEFAULT_SELECTOR_STRATEGY: Final[str] = "xpath_first"
+     DEFAULT_TIMEOUT_MS: Final[int] = 6000
+     DEFAULT_POLL_INTERVAL_MS: Final[int] = 250
+     DEFAULT_RETRY_COUNT: Final[int] = 2
+     MIN_OPACITY_THRESHOLD: Final[float] = 0.05
+     DEFAULT_AVOID_TEXTS: Final[tuple[str, ...]] = ("learn more", "privacy policy", "terms of service")
+ class CdpTimeoutConstants:
+     """ID-correlated CDP transport and URL validation constants."""
+     RECV_POLL_INTERVAL_SEC: Final[float] = 0.1
+     EVAL_TIMEOUT_MS: Final[int] = 6000
+     HYDRATION_TIMEOUT_MS: Final[int] = 12000
+     STEP_SETTLE_MAX_MS: Final[int] = 2000
+     ALLOWED_URL_SCHEMES: Final[tuple[str, ...]] = ("http://", "https://")
```
