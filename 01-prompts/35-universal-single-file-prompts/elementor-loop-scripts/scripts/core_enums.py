"""Strongly-typed enums with full utility methods for our Elementor parity pipeline."""
from __future__ import annotations

from enum import IntEnum, StrEnum
from typing import Type, TypeVar
from scripts.app_errors import AppError, ErrorCodeType, Result

TEnum = TypeVar("TEnum", bound="EnumStrBase")


class EnumStrBase(StrEnum):
    """Base StrEnum shipping to_string, parse, try_parse, is_valid, and all_values."""

    def to_string(self) -> str:
        """Return canonical serialized string value."""
        return str(self.value)

    @classmethod
    def all_values(cls) -> tuple[str, ...]:
        """Return all valid string values in declaration order."""
        return tuple(member.value for member in cls)

    @classmethod
    def is_valid(cls, raw: str) -> bool:
        """Return True when raw string matches a valid enum member."""
        clean = raw.strip().lower()
        return any(member.value == clean for member in cls)

    @classmethod
    def parse(cls: Type[TEnum], raw: str) -> TEnum:
        """Parse string into enum member or raise ValueError on unknown input."""
        clean = raw.strip().lower()
        for member in cls:
            if member.value == clean:
                return member
        raise ValueError(f"Unknown {cls.__name__}: '{raw}'. Valid: {', '.join(cls.all_values())}")

    @classmethod
    def try_parse(cls: Type[TEnum], raw: str) -> Result[TEnum]:
        """Parse string safely returning Result[TEnum] with AppError on invalid value."""
        clean = raw.strip().lower()
        for member in cls:
            if member.value == clean:
                return Result.ok(member)
        err = AppError(ErrorCodeType.INVALID_ENUM, f"Unknown {cls.__name__}: '{raw}'", {"valid": cls.all_values()})
        return Result.fail(err)


class ExitCodeType(IntEnum):
    """Standardized CLI process exit codes."""

    SUCCESS = 0
    GENERAL_ERROR = 1
    INVALID_USAGE = 2
    AUTH_FAILED = 3
    VALIDATION_FAILED = 4


class AuthMethodType(EnumStrBase):
    """Concrete authentication mechanisms for our WordPress websites."""

    APPLICATION_PASSWORD = "application_password"
    USER_PASSWORD = "user_password"


class LoginPreferenceType(EnumStrBase):
    """Operator-selected login preference saved per website profile."""

    APPLICATION_PASSWORD = "application_password"
    USER_PASSWORD = "user_password"
    BOTH = "both"


class EnvPrefixType(EnumStrBase):
    """Environment variable prefixes distinguishing our Base vs Target websites."""

    BASE = "BASE"
    TARGET = "TARGET"


class VaultActionType(EnumStrBase):
    """Exhaustively dispatched repository commands for credential vault."""

    INIT = "init"
    SAVE_PROFILE = "save_profile"
    SAVE_CREDENTIAL = "save_credential"
    LOAD_CREDENTIAL = "load_credential"
    LIST_PROFILES = "list_profiles"


class CliCommandType(EnumStrBase):
    """Exhaustively dispatched CLI subcommands."""

    AUTH = "auth"
    VAULT = "vault"
    PIPELINE = "pipeline"
    DIFF = "diff"
    LOOP = "loop"
    REPORT = "report"


class SiteRoleType(EnumStrBase):
    """Roles assigned to our owned WordPress websites."""

    BASE = "base"
    ELEMENTOR = "elementor"


class PostKindType(EnumStrBase):
    """WordPress REST API collection resource types."""

    PAGES = "pages"
    POSTS = "posts"
    ELEMENTOR_LIBRARY = "elementor_library"


class PostStatusType(EnumStrBase):
    """WordPress publication visibility states."""

    PUBLISH = "publish"
    DRAFT = "draft"
    PENDING = "pending"
    PRIVATE = "private"
    ANY = "any"


class WpFieldType(EnumStrBase):
    """Canonical WordPress REST payload and query parameter keys."""

    ID = "id"
    SLUG = "slug"
    TITLE = "title"
    RAW = "raw"
    NAME = "name"
    CONTENT = "content"
    STATUS = "status"
    TEMPLATE = "template"
    META = "meta"
    ROLES = "roles"
    ROLE_ADMIN = "administrator"
    CONTEXT = "context"
    CONTEXT_EDIT = "edit"
    FORCE = "force"
    FORCE_TRUE = "true"
    PER_PAGE = "per_page"


class WpLoginFormFieldType(EnumStrBase):
    """WordPress /wp-login.php standard HTML form field keys."""

    LOG = "log"
    PWD = "pwd"
    WP_SUBMIT = "wp-submit"
    WP_SUBMIT_VALUE = "Log In"
    REDIRECT_TO = "redirect_to"
    TEST_COOKIE = "testcookie"
    TEST_COOKIE_ON = "1"


class SnapshotStageType(EnumStrBase):
    """Lifecycle stages for local filesystem page snapshots."""

    BEFORE = "before"
    AFTER = "after"


class ViewportCategoryType(EnumStrBase):
    """Ordered viewport execution priority tiers (Desktop fixed first)."""

    DESKTOP = "desktop"
    TABLET = "tablet"
    MOBILE = "mobile"


class ViewportKeyType(EnumStrBase):
    """JSON field keys inside screens.json viewport entries."""

    VIEWPORTS = "viewports"
    CATEGORY = "category"
    WIDTH = "width"
    HEIGHT = "height"


class ElementorWidgetType(EnumStrBase):
    """Native Elementor container and widget element types."""

    CONTAINER = "container"
    HEADING = "heading"
    TEXT_EDITOR = "text-editor"
    BUTTON = "button"
    IMAGE = "image"
    ICON_BOX = "icon-box"
    FORM = "form"
    NAV_MENU = "nav-menu"


class ElementorKeyType(EnumStrBase):
    """Canonical Elementor _elementor_data JSON AST keys."""

    ID = "id"
    EL_TYPE = "elType"
    EL_TYPE_CONTAINER = "container"
    EL_TYPE_WIDGET = "widget"
    IS_INNER = "isInner"
    WIDGET_TYPE = "widgetType"
    SETTINGS = "settings"
    ELEMENTS = "elements"
    ELEMENT_ID = "_element_id"
    CSS_CLASSES = "_css_classes"
    CUSTOM_CSS = "custom_css"
    FLEX_DIRECTION = "flex_direction"
    FLEX_GAP = "flex_gap"
    TITLE = "title"
    HEADER_SIZE = "header_size"
    EDITOR = "editor"
    TEXT = "text"
    LINK = "link"
    URL = "url"
    BUTTON_TYPE = "button_type"
    IMAGE = "image"
    TITLE_TEXT = "title_text"
    DESCRIPTION_TEXT = "description_text"
    SELECTED_ICON = "selected_icon"
    VALUE = "value"
    LIBRARY = "library"
    SIZE = "size"


class DomAttrType(EnumStrBase):
    """DOM inspection attribute and JSON output field keys."""

    TAG = "tag"
    ID = "id"
    CLASS = "class"
    CSS_SOURCE_LAYER = "cssSourceLayer"


class DomTagType(EnumStrBase):
    """HTML semantic tags extracted from our Base reference website."""

    HEADER = "header"
    NAV = "nav"
    SECTION = "section"
    H1 = "h1"
    H2 = "h2"
    H3 = "h3"
    A = "a"
    BUTTON = "button"


class PipelineKeyType(EnumStrBase):
    """JSON & context parameter keys inside pipeline.json and PipelineWrapper."""

    DATA = "data"
    ATTRIBUTES = "attributes"
    PIPELINE_NAME = "pipelineName"
    STEPS = "steps"
    IS_ENABLED = "isEnabled"
    CLASS_NAME = "className"
    MODULE_PATH = "modulePath"
    AST = "ast"
    CSS = "css"
    STEP_COUNT = "stepCount"
    HERO_ELEMENT_ID = "heroElementId"
    HERO_PATCH = "heroPatch"
    TARGET_SELECTOR = "targetSelector"
    CSS_RULES = "cssRules"
    COLOR_TOKEN = "colorToken"


class CssSourceType(EnumStrBase):
    """Origin layers evaluated during CSS source allocation."""

    THEME_BUILDER = "elementor_library"
    GLOBAL_KIT = "elementor_active_kit"
    SECTION_CONTAINER = "section_container"
    WIDGET = "widget"


class TransformActionType(EnumStrBase):
    """Pluggable transformation step actions added to PipelineWrapper."""

    ALIGN_MENU = "align_menu"
    MODIFY_AST = "modify_ast"
    MODIFY_CSS = "modify_css"
    ADD_WIDGET = "add_widget"
    REPLACE_TOKENS = "replace_tokens"
    CUSTOM = "custom"


class TrackingStatusType(EnumStrBase):
    """Status flags recorded in checks/tracking.csv."""

    CLONE_CREATED = "clone_created"
    PASSED = "passed"
    NEEDS_FIX = "needs_fix"
    QUICK_MATCH = "quick_match"
    REVERTED = "reverted"


class CsvRowKeyType(EnumStrBase):
    """Special CSV row markers & field identifiers."""

    TIMESTAMP = "timestamp"
    PAGE_SLUG = "page_slug"
    VIEWPORT = "viewport"
    STATUS = "status"
    CLONE_MARKER = "clone"


class TelemetryStatusType(EnumStrBase):
    """Standardized emoji prefixes for 5-minute progress heartbeats."""

    DONE = "✅ Done"
    IN_PROGRESS = "⏳ In Progress"
    BLOCKER = "🛑 Blocker / Ambiguity"


class VaultPayloadKeyType(EnumStrBase):
    """Strongly-typed keys for dispatch_vault_action payload dictionaries."""

    PROFILE = "profile"
    PROFILE_SLUG = "profile_slug"
    ROLE = "role"
    AUTH_METHOD = "auth_method"
    USERNAME = "username"
    SECRET = "secret"


class VaultColumnType(EnumStrBase):
    """Schema column names inside SiteProfiles and Credentials tables."""

    PREFERRED_AUTH_METHOD = "PreferredAuthMethod"
    AUTH_METHOD = "AuthMethod"


class VaultTableType(EnumStrBase):
    """PascalCase table identifiers in gitignored SQLite data/config.db."""

    SITE_PROFILES = "SiteProfiles"
    CREDENTIALS = "Credentials"


class VaultSqlType(EnumStrBase):
    """Encapsulated SQL statements isolated inside SqliteCredentialRepository."""

    PRAGMA_TABLE_CREDENTIALS = "PRAGMA table_info(Credentials)"
    PRAGMA_TABLE_PROFILES = "PRAGMA table_info(SiteProfiles)"
    DROP_LEGACY_CREDENTIALS = "DROP TABLE IF EXISTS Credentials"
    CREATE_PROFILES = (
        "CREATE TABLE IF NOT EXISTS SiteProfiles ("
        "ProfileSlug TEXT PRIMARY KEY, BaseUrl TEXT NOT NULL, ElementorUrl TEXT NOT NULL, "
        "PreferredAuthMethod TEXT NOT NULL DEFAULT 'application_password')"
    )
    CREATE_CREDENTIALS = (
        "CREATE TABLE IF NOT EXISTS Credentials ("
        "ProfileSlug TEXT NOT NULL, SiteRole TEXT NOT NULL, AuthMethod TEXT NOT NULL, "
        "Username TEXT NOT NULL, CipherTextB64 TEXT NOT NULL, UpdatedAtUtc TEXT NOT NULL, "
        "PRIMARY KEY (ProfileSlug, SiteRole, AuthMethod))"
    )
    ADD_COL_PREFERRED_AUTH = (
        "ALTER TABLE SiteProfiles ADD COLUMN PreferredAuthMethod TEXT NOT NULL DEFAULT 'application_password'"
    )
    UPSERT_PROFILE = (
        "INSERT OR REPLACE INTO SiteProfiles (ProfileSlug, BaseUrl, ElementorUrl, PreferredAuthMethod) "
        "VALUES (?, ?, ?, ?)"
    )
    SELECT_PROFILE = (
        "SELECT ProfileSlug, BaseUrl, ElementorUrl, PreferredAuthMethod FROM SiteProfiles WHERE ProfileSlug = ?"
    )
    SELECT_ALL_PROFILES = (
        "SELECT ProfileSlug, BaseUrl, ElementorUrl, PreferredAuthMethod FROM SiteProfiles ORDER BY ProfileSlug ASC"
    )
    UPSERT_CREDENTIAL = (
        "INSERT OR REPLACE INTO Credentials "
        "(ProfileSlug, SiteRole, AuthMethod, Username, CipherTextB64, UpdatedAtUtc) "
        "VALUES (?, ?, ?, ?, ?, ?)"
    )
    SELECT_CREDENTIAL = (
        "SELECT Username, CipherTextB64 FROM Credentials WHERE ProfileSlug = ? AND SiteRole = ? AND AuthMethod = ?"
    )
