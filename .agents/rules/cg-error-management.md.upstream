# Error Management Standard

## Core Principles

1. **Never Swallow Errors:** All errors must be handled, wrapped, and propagated.
2. **Universal Response Envelope:** All HTTP responses must use the structured Status, Attributes, Results envelope.
3. **appfault / apperror Package:** Go backends must return structured `*apperror.AppError` (or `*appfault.AppError` in reference packages). Use `apperror.Wrap(...)` / `appfault.Wrap(...)` or `New(...)`. Never use raw `errors.New(...)`.
4. **Three-Tier Architecture:** Errors are handled via Delegated Server -> Go Backend -> Frontend Error Modal.
