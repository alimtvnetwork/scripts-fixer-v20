"""Centralized constants and LazyRegex cache for our Elementor visual parity pipeline."""
from __future__ import annotations

import re
from typing import ClassVar, Final, Pattern


class EncodingConstants:
    """Standard file encoding, byte-order, and file mode constants."""

    UTF8: Final[str] = "utf-8"
    ASCII: Final[str] = "ascii"
    MODE_READ: Final[str] = "r"
    MODE_APPEND: Final[str] = "a"
    BYTE_ORDER_BIG: Final[str] = "big"
    PRIVATE_KEY_MARKER: Final[bytes] = b"BEGIN PRIVATE KEY"


class WpApiConstants:
    """WordPress REST API & session authentication constants."""

    NAMESPACE: Final[str] = "wp-json/wp/v2"
    USERS_ME_PATH: Final[str] = "wp-json/wp/v2/users/me"
    WP_LOGIN_PATH: Final[str] = "wp-login.php"
    WP_ADMIN_PATH: Final[str] = "wp-admin/"
    NONCE_PATTERN: Final[str] = r'"nonce":"([a-f0-9]{10})"'
    HEADER_NONCE: Final[str] = "X-WP-Nonce"
    HEADER_ACCEPT: Final[str] = "Accept"
    HEADER_USER_AGENT: Final[str] = "User-Agent"
    ACCEPT_JSON: Final[str] = "application/json"
    USER_AGENT: Final[str] = "ElementorParityCLI/3.4"
    TIMEOUT_SECONDS: Final[int] = 30
    ELEMENTOR_DATA_KEY: Final[str] = "_elementor_data"
    ELEMENTOR_MODE_KEY: Final[str] = "_elementor_edit_mode"
    ELEMENTOR_MODE_BUILDER: Final[str] = "builder"
    EMPTY_AST_JSON: Final[str] = "[]"
    OLD_SLUG_SUFFIX: Final[str] = "-old"
    BACKUP_TITLE_OLD_SUFFIX: Final[str] = " - Old"


class EnvKeyConstants:
    """Environment variable naming suffixes for Base & Target websites."""

    SUFFIX_AUTH_METHOD: Final[str] = "_AUTH_METHOD"
    SUFFIX_APP_PASS: Final[str] = "_WP_APP_PASS"
    SUFFIX_USER_PASS: Final[str] = "_WP_USER_PASS"
    SUFFIX_URL: Final[str] = "_WP_URL"
    SUFFIX_USER: Final[str] = "_WP_USER"


class PathConstants:
    """Canonical project directories and configuration file names."""

    SCREENS_FILE: Final[str] = "screens.json"
    BACKUPS_LEDGER: Final[str] = "backups.json"
    PIPELINE_CONFIG: Final[str] = "pipeline.json"
    GITIGNORE_FILE: Final[str] = ".gitignore"
    GITIGNORE_DATA_DIR: Final[str] = "data/"
    GITIGNORE_PEM_GLOB: Final[str] = "*.pem"
    GITIGNORE_DATA_PEM_GLOB: Final[str] = "data/*.pem"
    VAULT_DB: Final[str] = "data/config.db"
    VAULT_KEY_PEM: Final[str] = "data/vault_rsa.pem"
    SECTIONS_DIR: Final[str] = "data/sections"
    BACKUPS_DIR: Final[str] = "backups"
    CSS_DIR: Final[str] = "css"
    CHECKS_DIR: Final[str] = "checks"
    CONVERSATIONS_DIR: Final[str] = "conversations"
    TEMPLATES_DIR: Final[str] = "templates"
    REPORT_TEMPLATE_NAME: Final[str] = "comparison-report.html"
    SNAPSHOT_POST_JSON: Final[str] = "post.json"
    SNAPSHOT_AST_JSON: Final[str] = "elementor_data.json"
    SNAPSHOT_RAW_HTML: Final[str] = "raw_rendered.html"
    DISCREPANCIES_FILE: Final[str] = "discrepancies.md"
    README_FILE: Final[str] = "README.md"
    TRACKING_CSV: Final[str] = "checks/tracking.csv"
    REPORT_HTML: Final[str] = "checks/report.html"
    DEFAULT_DIFF_PNG: Final[str] = "checks/diff.png"
    DEFAULT_PROFILE_SLUG: Final[str] = "default"
    DEFAULT_SITE_SLUG: Final[str] = "our-elementor-site"
    DEFAULT_HOME_SLUG: Final[str] = "home"
    DEFAULT_PIPELINE_NAME: Final[str] = "elementor_parity_pipeline"
    REPORT_SNAPSHOT_TOKEN: Final[str] = "__SNAPSHOT_JSON__"


class DiffConstants:
    """Visual comparison thresholds and color delta constants."""

    CHANNEL_DELTA_THRESHOLD: Final[int] = 15
    PASS_TOLERANCE_PERCENT: Final[float] = 0.5
    DESKTOP_PARITY_GATE_PERCENT: Final[float] = 98.0
    QUICK_MATCH_THRESHOLD_PERCENT: Final[float] = 99.5
    MAX_ITERATIONS: Final[int] = 300
    DEFAULT_VIEWPORT_ID: Final[str] = "desktopFhd"
    ITERATION_GLOB: Final[str] = "*/iteration-*"
    PNG_GLOB: Final[str] = "*.png"
    DARK_BG_RGB: Final[tuple[int, int, int]] = (20, 20, 20)
    HIGHLIGHT_RED_RGB: Final[tuple[int, int, int]] = (239, 68, 68)
    WHITE_RGBA: Final[tuple[int, int, int, int]] = (255, 255, 255, 255)


class CssConstants:
    """WordPress body-class prefixes, CSS safety tokens, and step defaults."""

    FORBIDDEN_IMPORTANT: Final[str] = "!important"
    BODY_HOME_SELECTOR: Final[str] = "body.home"
    BODY_PAGE_ID_PREFIX: Final[str] = "body.page-id-"
    CSS_BASE_FILE: Final[str] = "base-site.css"
    CSS_CURRENT_FILE: Final[str] = "target-current.css"
    CSS_MODIFIED_FILE: Final[str] = "target-modified.css"
    CSS_CUSTOM_FILE: Final[str] = "elementor-custom.css"
    SELECTOR_NAV_SUBMENU: Final[str] = ".elementor-nav-menu .sub-menu"
    SELECTOR_ELEMENTOR_BTN: Final[str] = ".elementor-button"
    TOKEN_HEADER_MENU: Final[str] = "header-mega-menu"
    TOKEN_CTA_BUTTON: Final[str] = "cta-button"
    DEFAULT_FLEX_DIRECTION: Final[str] = "column"
    PROP_WIDTH: Final[str] = "width"
    PROP_LEFT: Final[str] = "left"
    PROP_TRANSFORM: Final[str] = "transform"
    PROP_TEXT_TRANSFORM: Final[str] = "text-transform"
    VAL_MENU_WIDTH: Final[str] = "1150px"
    VAL_HALF_WIDTH: Final[str] = "50%"
    VAL_CENTER_X: Final[str] = "translateX(-50%)"
    VAL_NONE: Final[str] = "none"


class TelemetryConstants:
    """Telemetry interval and UTC format constants."""

    DEFAULT_INTERVAL_SECONDS: Final[int] = 300
    UTC_TIME_FORMAT: Final[str] = "%H:%M:%S UTC"
    UTC_ISO_FORMAT: Final[str] = "%Y-%m-%dT%H:%M:%SZ"
    BACKUP_STAMP_FORMAT: Final[str] = "%Y%m%d-%H%M%SZ"
    DEFAULT_AMBIGUITY_NOTE: Final[str] = "None (All systems green; Python-only loop active)"


class CsvConstants:
    """Ordered column schema for checks/tracking.csv."""

    COLUMNS: Final[tuple[str, ...]] = (
        "timestamp", "page_slug", "elementor_slug", "old_slug", "base_url", "elementor_url",
        "page_type", "viewport", "iteration", "diff_percent", "status", "backup_old_id",
        "backup_draft_title", "before_path", "after_path", "screenshot_base",
        "screenshot_elementor", "screenshot_diff", "notes",
    )


class LazyRegex:
    """Thread-safe lazy regular expression compiler cached on first use."""

    _cache: ClassVar[dict[str, Pattern[str]]] = {}

    @classmethod
    def get(cls, pattern: str, flags: int = 0) -> Pattern[str]:
        """Retrieve a compiled pattern from cache or compile and store it."""
        key = f"{pattern}::{flags}"
        if key not in cls._cache:
            cls._cache[key] = re.compile(pattern, flags)
        return cls._cache[key]

    @classmethod
    def clear(cls) -> None:
        """Clear all cached regex objects."""
        cls._cache.clear()
