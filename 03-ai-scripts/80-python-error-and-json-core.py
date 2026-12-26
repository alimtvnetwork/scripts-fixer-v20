"""Core monadic errors, parsable enums, constants, and non-swallowing JSON/text I/O utilities."""

from __future__ import annotations

import importlib
import json
import sys
import traceback
from dataclasses import dataclass, field, replace
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Generic, TypeVar

T = TypeVar("T")
E = TypeVar("E", bound="BaseParsableEnum")


def capture_call_stack(skip_modules: tuple[str, ...] = ("app_errors.py", "80-python-error-and-json-core.py", "70-python-task-standards-engine.py")) -> str:
    """Capture formatted call stack excluding internal error container frames."""
    frames = traceback.extract_stack()
    filtered = [fr for fr in frames if not any(fr.filename.endswith(mod) for mod in skip_modules)]
    if not filtered:
        return ""

    return "Call Stack (most recent call last):\n" + "".join(traceback.format_list(filtered)).rstrip()


def format_exception_trace(exc: BaseException) -> str:
    """Format full exception traceback, falling back cleanly to current call stack."""
    formatted = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__)).strip()
    if "Traceback (most recent call last):" in formatted:
        return formatted

    stack = capture_call_stack()

    return f"{stack}\n{type(exc).__name__}: {exc}".strip() if stack else f"{type(exc).__name__}: {exc}"


@dataclass(frozen=True)
class AppError:
    """Structured enterprise application error container with non-swallowed stack trace."""

    code: str
    message: str
    operation: str = ""
    details: dict[str, Any] = field(default_factory=dict, compare=False)
    cause_message: str | None = None
    stack_trace: str = field(default="", compare=False)

    @classmethod
    def from_exception(
        cls, code: str, exc: BaseException, operation: str = "", message: str = "", details: dict[str, Any] | None = None
    ) -> AppError:
        """Build AppError preserving exception class, message, and full stack trace."""
        merged = dict(details or {})
        merged.setdefault("exceptionType", type(exc).__name__)
        summary = message or str(exc) or type(exc).__name__

        return cls(code=code, message=summary, operation=operation, details=merged, cause_message=str(exc), stack_trace=format_exception_trace(exc))


def capture_and_stack(
    exc: BaseException, *, code: str = "UNEXPECTED_ERROR", operation: str = "operation", layer: str = "core", is_stderr_warned: bool = True, **ctx: Any
) -> AppError:
    """Build stacked AppError preserving traceback and optional stderr warning."""
    err = AppError.from_exception(code, exc, operation=operation, details={"layer": layer, **ctx})
    if is_stderr_warned:
        print(f"[WARN] {layer}::{operation}: {err.message}", file=sys.stderr)

    return err

    def to_dict(self) -> dict[str, Any]:
        """Convert error to dictionary representation including stack trace."""
        return {"code": self.code, "message": self.message, "operation": self.operation, "details": dict(self.details), "cause_message": self.cause_message, "stackTrace": self.stack_trace}

    def __str__(self) -> str:
        """Format error as a readable string."""
        if self.operation:
            return f"[{self.code}] {self.operation}: {self.message}"

        return f"[{self.code}] {self.message}"


class Result(Generic[T]):
    """Monadic container holding either a successful value or an AppError."""

    def __init__(self, value: T | None, error: AppError | None, is_safe: bool) -> None:
        self._value = value
        self._error = error
        self._is_safe = is_safe

    @classmethod
    def ok(cls, value: T) -> Result[T]:
        """Create a successful result container."""
        return cls(value=value, error=None, is_safe=True)

    @classmethod
    def fail(cls, error: AppError) -> Result[T]:
        """Create a failed result container, auto-attaching stack trace if absent."""
        enriched = error if error.stack_trace else replace(error, stack_trace=capture_call_stack())

        return cls(value=None, error=enriched, is_safe=False)

    @property
    def is_safe(self) -> bool:
        """Return True if operation succeeded with no errors."""
        return self._is_safe

    @property
    def has_error(self) -> bool:
        """Return True if operation resulted in an error."""
        return not self._is_safe

    @property
    def value(self) -> T:
        """Unwrap value or raise RuntimeError if in failed state."""
        if self.has_error:
            raise RuntimeError(f"Attempted to unwrap failed result: {self._error}")

        return self._value  # type: ignore[return-value]

    @property
    def error(self) -> AppError:
        """Access AppError or raise RuntimeError if in safe state."""
        if self.is_safe:
            raise RuntimeError("Attempted to access error on successful result")

        return self._error  # type: ignore[return-value]


class BaseParsableEnum(str, Enum):
    """Base parsable string enum with monadic parsing."""

    @classmethod
    def all_values(cls) -> list[str]:
        """Return list of all registered enum string values."""
        return [item.value for item in cls]

    @classmethod
    def is_valid(cls, raw_value: str) -> bool:
        """Return True if string matches a registered enum value."""
        return raw_value.strip().lower() in cls.all_values()

    @classmethod
    def parse(cls: type[E], raw_value: str) -> Result[E]:
        """Monadically parse string into enum member."""
        normalized = raw_value.strip().lower()
        for item in cls:
            if item.value == normalized:
                return Result.ok(item)

        return Result.fail(AppError("VALIDATION_ERROR", f"Invalid {cls.__name__}: '{raw_value}'. Allowed: {cls.all_values()}", "parse"))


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
    CONFIG_ERROR = "CONFIG_ERROR"
    BROWSER_ERROR = "BROWSER_ERROR"
    ELEMENT_NOT_FOUND_ERROR = "ELEMENT_NOT_FOUND_ERROR"
    OVERLAY_BLOCKED_ERROR = "OVERLAY_BLOCKED_ERROR"
    AUTH_REQUIRED_ERROR = "AUTH_REQUIRED_ERROR"
    VERIFICATION_ERROR = "VERIFICATION_ERROR"
    NETWORK_ERROR = "NETWORK_ERROR"


_enum_mod = importlib.import_module("85-python-core-enums")
ActionType = _enum_mod.ActionType
TaskCategoryType = _enum_mod.TaskCategoryType
ExitCodeType = _enum_mod.ExitCodeType
LogBadgeConstants = _enum_mod.LogBadgeConstants
_io_mod = importlib.import_module("84-python-json-io")
EncodingConstants = _io_mod.EncodingConstants
ProtectedNameConstants = _io_mod.ProtectedNameConstants
unwrap_data_envelope = _io_mod.unwrap_data_envelope
load_json_dict = _io_mod.load_json_dict
write_text_file = _io_mod.write_text_file
write_json_file = _io_mod.write_json_file
flatten_json_scalars = _io_mod.flatten_json_scalars
_cat_mod = importlib.import_module("83-python-string-catalog")
resolve_ui_text = _cat_mod.resolve_ui_text
resolve_error_text = _cat_mod.resolve_error_text
resolve_help_text = _cat_mod.resolve_help_text
