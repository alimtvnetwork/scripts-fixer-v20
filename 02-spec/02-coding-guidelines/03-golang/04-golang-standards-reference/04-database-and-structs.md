# Golang Coding Standards — Database naming, dbutil wrapper, struct design (AI Execution Prompt)

> **/goal** Standardize database interaction, schema mapping, and struct design across Go applications: enforce PascalCase database identifiers, mandatory dbutil generic wrappers, omission of redundant json tags, and a maximum of 2-3 function parameters.
> **/learn** Master the dbutil result wrappers (Result[T], ResultSet[T], ExecResult), .AppError() accessors, PascalCase schema alignment, and parameter struct refactoring.

## 🎯 Actionable CI/CD & Agent Checklist

- [ ] `/goal` Ensure all database table, column, and index names use PascalCase matching Go struct definitions and `db:"ColumnName"` tags.
- [ ] `/learn` Never use raw `database/sql` queries directly; execute queries through generic `dbutil` functions returning typed result wrappers.
- [ ] `/goal` Omit redundant `json:"FieldName"` tags that repeat field names verbatim, retaining only `json:",omitempty"` or `json:"-"`.
- [ ] `/learn` Restrict function parameters to a maximum of 2-3; refactor functions with 4+ arguments into dedicated parameter/options structs.
- [ ] `/goal` Prefer value semantics and minimize `*` pointers in Go structs, parameters, and returns (e.g., `User UserProfile` instead of `User *UserProfile`; use `json:",omitzero"` or explicit `Has* bool` when presence matters).

. **CRITICAL AI INSTRUCTION:** This specification is an active AI execution directive. All code generated or modified must strictly follow the rules below.

> **Parent:** [Golang Coding Standards](./readme.md)
> **Version:** 3.7.0
> **Updated:** 2026-03-31

---

## Database Naming Convention — PascalCase

> **Canonical source:** [Database Naming Convention](../../01-cross-language/07-database-naming.md)

All custom SQLite table names, column names, and index names MUST use **PascalCase**. Go struct `db` tags must match column names. JSON tags follow the redundancy rule below — omit when the field name already matches.

```go
// ✅ PascalCase table and column names — no redundant json tags
const queryList = `SELECT Id, ProjectId, DisplayName, CreatedAt FROM Project`

type Project struct {
    Id          int64  `db:"Id"`
    ProjectId   string `db:"ProjectId"`
    DisplayName string `db:"DisplayName"`
    CreatedAt   string `db:"CreatedAt"`
}
```

---

---

## Database Wrapper — `pkg/dbutil`

All database queries MUST use the generic `dbutil` package. Returns typed result envelopes with automatic `apperror` stack traces.

### Result Types

| Type | Purpose | Key Methods |
|------|---------|-------------|
| `Result[T]` | Single-row query | `IsDefined()`, `IsEmpty()`, `HasError()`, `IsSafe()`, `Value()`, `AppError()`, `StackTrace()` |
| `ResultSet[T]` | Multi-row query | `HasAny()`, `IsEmpty()`, `Count()`, `HasError()`, `IsSafe()`, `Items()`, `First()`, `AppError()`, `StackTrace()` |
| `ExecResult` | INSERT/UPDATE/DELETE | `IsEmpty()`, `HasError()`, `IsSafe()`, `AffectedRows`, `LastInsertId`, `AppError()`, `StackTrace()` |

> **Naming: `.AppError()` vs `.Error()`**
> Both `dbutil` result types and `apperror` result types use `.AppError()` (not `.Error()`) to return the underlying `*apperror.AppError`. This avoids collision with Go's built-in `error` interface method `.Error() string`. The `apperror.AppError` struct itself still implements the standard `error` interface via `.Error() string` (returns `"[code] message"`), but all result wrappers — whether in `dbutil` (`Result[T]`, `ResultSet[T]`, `ExecResult`) or `apperror` (`Result[T]`, `ResultSlice[T]`, `ResultMap[K,V]`) — expose `.AppError()` for the structured error accessor.

### Generic Query Functions

```go
// Single row — returns Result[T]
result := dbutil.QueryOne[Plugin](ctx, db, query, scanPlugin, pluginId)

// Multiple rows — returns ResultSet[T]
set := dbutil.QueryMany[Site](ctx, db, query, scanSite)

// Exec — returns ExecResult
res := dbutil.Exec(ctx, db, query, args...)
```

---

---

## Struct Design

### JSON Tags — Omit Redundant Tags

Go's `encoding/json` marshaler uses the **field name** by default. Since all our fields are PascalCase and JSON output is PascalCase, explicit `json:"FieldName"` tags are **redundant** and MUST be omitted. Only add a `json` tag when using `omitempty`:

```go
// ❌ WRONG — redundant json tags that repeat the field name
type PluginDetails struct {
    Id        int    `json:"Id"`
    Name      string `json:"Name"`
    Slug      string `json:"Slug"`
    Version   string `json:"Version"`
    IsActive  bool   `json:"IsActive"`
    UpdatedAt string `json:"UpdatedAt,omitempty"`
}

// ✅ CORRECT — no tags unless omitempty is needed
type PluginDetails struct {
    Id        int
    Name      string
    Slug      string
    Version   string
    IsActive  bool
    UpdatedAt string `json:",omitempty"`
}
```

**Rules:**

- **No tag:** Field marshals as its Go name (PascalCase) — this is the default
- **`json:",omitempty"`:** Only when zero-value fields should be excluded from output
- **`json:"-"`:** Only when a field must be excluded from JSON entirely
- **`db:"ColumnName"`:** Always required for database-mapped structs (db tags don't auto-derive)

### Prefer Value Semantics — Minimize `*` Pointers

Default to **value types** (`T`) instead of pointers (`*T`) across Go structs, parameters, and return values. Unnecessary `*` pointers add heap allocations, GC pressure, indirection, and nil-dereference panic risks.

```go
// ❌ AVOID — unnecessary * pointer on a small/value struct field
type BugAPISession struct {
    AccessToken  string       `json:"accessToken"`
    RefreshToken string       `json:"refreshToken"`
    ExpiresAt    string       `json:"expiresAt,omitempty"`
    AuthTier     string       `json:"authTier,omitempty"`
    User         *UserProfile `json:"user,omitempty"`
}

// ✅ PREFERRED — value struct (zero nil-panic risk; use `omitzero` on Go 1.24+ or `HasUser bool` if presence matters)
type BugAPISession struct {
    AccessToken  string      `json:"accessToken"`
    RefreshToken string      `json:"refreshToken"`
    ExpiresAt    string      `json:"expiresAt,omitempty"`
    AuthTier     string      `json:"authTier,omitempty"`
    User         UserProfile `json:"user,omitzero"`
}
```

**Rules:**
- **Struct fields:** Embed small/medium DTOs and value objects as `T`, never `*T` (for Go `encoding/json`, `omitempty` does **not** omit zero structs — use `omitzero` on Go 1.24+ or an explicit `HasX bool` flag instead of reaching for `*T`).
- **Primitives, strings, slices, maps, interfaces:** Never pass `*string`, `*int`, `*bool`, `*[]T`, or `*map[K]V` unless the function must mutate the caller's variable or an external API explicitly requires it.
- **Function returns:** Return `T` (or `Result[T]`) rather than `*T` for value structs.
- **When `*T` IS justified (explicit exceptions):**
  1. In-place mutation methods (`func (s *Store) Add(...)`) or caller-visible out-parameters.
  2. Non-copyable types (`sync.Mutex`, `sync.WaitGroup`, `atomic.*`, open resource handles like `*sql.DB`, `*os.File`, `*http.Client`).
  3. Structured error types (`*appfault.AppError`, `*apperror.AppError`) and required stdlib/framework signatures.
  4. Large structs where profiling proves copy overhead matters, or recursive self-referential nodes (`Next *Node`).

### Function Parameters — Max 2-3

Functions should have **2-3 parameters maximum**. Use config/options structs for more:

```go
// ❌ Bad: Too many parameters
func StartSession(sessionType SessionType, pluginId, siteId int64, pluginName, siteName string) (string, error)

// ✅ Good: Use a struct
type StartSessionInput struct {
    Type       SessionType
    PluginId   int64
    SiteId     int64
    PluginName string
    SiteName   string
}
func StartSession(input StartSessionInput) apperror.Result[string]

// ✅ Acceptable: 2-3 essential parameters (context doesn't count)
func GetById(ctx context.Context, id int64) apperror.Result[Model]
```

---

## Verification & Acceptance Criteria

_Auto-generated section — see `02-spec/02-coding-guidelines/03-golang/97-acceptance-criteria.md` for the full criteria index._

### AC-CG-GO-REF-004: Go Database Schema Mapping and Parameter Struct Conventions

**Given** Go source code under review or development.
**When** Codebases are audited against Go coding standards.
**Then** Database entities use PascalCase and `dbutil` wrappers, redundant json tags are omitted, and functions adhere to the 2-3 parameter limit with exit code 0.

**Verification command:**
```bash
python 03-ai-scripts/05-guideline-autofixer.py 02-spec/02-coding-guidelines/03-golang/04-golang-standards-reference --check-only
```
**Expected:** exit 0. Zero violations.
