"""Structured error codes, AppError, and monadic Result[T] container."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Generic, TypeVar

T = TypeVar("T")


class ErrorCodeType(StrEnum):
    """Structured domain error identifiers wrapped inside AppError."""

    AUTH_FAILED = "AUTH_FAILED"
    ADMIN_ROLE_MISSING = "ADMIN_ROLE_MISSING"
    READ_ONLY_VIOLATION = "READ_ONLY_VIOLATION"
    GITIGNORE_MISSING = "GITIGNORE_MISSING"
    AST_INVALID = "AST_INVALID"
    CSS_IMPORTANT_FORBIDDEN = "CSS_IMPORTANT_FORBIDDEN"
    FILE_NOT_FOUND = "FILE_NOT_FOUND"
    FILE_READ_ERROR = "FILE_READ_ERROR"
    JSON_DECODE_ERROR = "JSON_DECODE_ERROR"
    HTTP_ERROR = "HTTP_ERROR"
    STEP_IMPORT_ERROR = "STEP_IMPORT_ERROR"
    STEP_INVALID_CONFIG = "STEP_INVALID_CONFIG"
    ROLLBACK_FAILED = "ROLLBACK_FAILED"
    NOT_FOUND = "NOT_FOUND"
    INVALID_ENUM = "INVALID_ENUM"
    INVALID_ACTION = "INVALID_ACTION"


@dataclass(frozen=True)
class AppError:
    """Strongly-typed error envelope using ErrorCodeType."""

    code: ErrorCodeType
    message: str
    details: dict[str, Any] | None = None

    def __str__(self) -> str:
        if self.details:
            return f"[{self.code.value}] {self.message} (details: {self.details})"
        return f"[{self.code.value}] {self.message}"


class Result(Generic[T]):
    """Monadic container holding either a success value or an AppError."""

    def __init__(self, is_success: bool, value: T | None, error: AppError | None) -> None:
        self._is_success = is_success
        self._value = value
        self._error = error

    @property
    def is_success(self) -> bool:
        """Return True when operation succeeded."""
        return self._is_success

    @property
    def is_failure(self) -> bool:
        """Return True when operation failed."""
        return not self._is_success

    @property
    def value(self) -> T:
        """Unwrap value on success or raise diagnostic error."""
        if not self._is_success or self._value is None:
            raise ValueError(f"Cannot unwrap failed Result: {self._error}")
        return self._value

    @property
    def error(self) -> AppError:
        """Unwrap AppError on failure."""
        if self._is_success or self._error is None:
            raise ValueError("Cannot access error on successful Result")
        return self._error

    @classmethod
    def ok(cls, value: T) -> Result[T]:
        """Construct successful Result wrapper."""
        return cls(is_success=True, value=value, error=None)

    @classmethod
    def fail(cls, error: AppError) -> Result[T]:
        """Construct failed Result wrapper."""
        return cls(is_success=False, value=None, error=error)
