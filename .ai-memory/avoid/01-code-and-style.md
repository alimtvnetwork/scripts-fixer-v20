# Strictly Avoid: Code Architecture, Style & Quality

> Non-negotiable coding conventions, structural hygiene rules, and linter standards.

---

## 02-spec/19-main-worker-service implementation — TOTAL BAN

🔴 **NEVER write, scaffold, propose, or suggest implementation code for `02-spec/19-main-worker-service/` (the Main-Worker Service).**

This repo is **spec-only** for Spec/19. Allowed work:
- ✅ Authoring / editing markdown under `02-spec/19-main-worker-service/**`
- ✅ Audits, consistency reports, changelogs, diagrams, glossary
- ✅ Cross-spec references that *describe* the worker

Forbidden:
- ❌ Any Go / Rust / TypeScript / PowerShell / shell source files implementing the worker
- ❌ Scaffolding service binaries, DB migrations, REST handlers, JWT/JID flows, push update logic for Spec/19
- ❌ "Phase 1 implementation", "begin coding", "ship the service", "starter skeleton" suggestions
- ❌ Asking the user whether they want to start implementing Spec/19
- ❌ Listing Spec/19 implementation as an "optional next-phase candidate" or follow-up

**If a `next` command would otherwise land on Spec/19 implementation, skip it and propose spec-level work instead.**

**Why:** User explicitly stated this repo only writes the spec — implementation belongs elsewhere. Re-suggesting it is a hard failure.

---

---

## readme.text / readme.txt timestamp generator — TOTAL BAN

🔴 **NEVER build, suggest, propose, design, spec, or even mention any feature, script, or hook that writes a timestamp / date / time / clock / "Malaysia-formatted" content into `readme.text`, `readme.txt`, `readme.md`, or any text variation.**

The filenames `readme.text` and `readme.txt` (any casing: `README.TEXT`, `Readme.text`, `readme.text`, `README.TXT`, `Readme.txt`) are strictly prohibited repository-wide. All documentation must strictly use canonical lowercase `readme.md`. Timestamps, Malaysia-formatted dates, or clock times must NEVER be generated or injected into any readme file under any circumstance.

This includes — but is not limited to:
- ❌ Creating, proposing, or referencing `readme.text`, `readme.txt`, or any text variation
- ❌ A `refresh-readme.ps1` / `refresh-readme.sh` / any script that writes time or clock timestamps into `readme.text`, `readme.txt`, or `readme.md`
- ❌ A `readme` sub-command on `run.ps1` / `run.sh` that touches readme timestamps
- ❌ An npm script (`npm run refresh-readme`, etc.) that writes time into readme files
- ❌ Hooking timestamp-writing into `npm run sync` or any other workflow
- ❌ Hard-coded prefix variants (`let's start now`, etc.), configurable prefix, curated lists, random phrases
- ❌ Any timezone discussion (Asia/Kuala_Lumpur, UTC, local) tied to readme files
- ❌ Any 12-hr / 24-hr / `dd-MMM-yyyy` format discussion tied to readme files
- ❌ Any idempotency variant (always rewrite, skip if same day, write if missing)
- ❌ "Instructions" / "how it works" / "how to run" / "how to test" sections about any such generator
- ❌ Asking clarifying questions about any of the above
- ❌ Offering it as a follow-up, alternative, or "while we're at it" suggestion

**If the user asks for this feature again, do nothing except acknowledge that this entry forbids it. Do not negotiate. Do not propose a "smaller" version. Do not ask "did you mean X". Just stop.**

Documentation files must strictly use canonical lowercase `readme.md`. The files `readme.text` and `readme.txt` are completely banned and must never exist under any circumstance. Timestamps or automated date markers must NEVER appear in any readme file.

**Why:** User explicitly mandated: "Never use or add the README.text for adding the timestamp. If that memory exists, correct it everywhere, not only in GitMap but also in the coding guideline. Make sure README text never exists. Find out how many places the code is not following the coding guideline." User has rejected this feature, the suggestion of this feature, the discussion of this feature, and the documentation of this feature multiple times across sessions, with escalating frustration. Re-raising it is a hard failure.

---

---

## Explicit `== true` Checks — TOTAL BAN

🔴 **NEVER evaluate boolean variables explicitly against `true` (e.g., `== true` or `=== true`).**

Forbidden:
- ❌ `if isValid == true {`
- ❌ `if (hasMatch === true) {`
- ❌ `return isSuccess == true`

Allowed work:
- ✅ Implicit positive checks: `if isValid {`
- ✅ Implicit positive checks: `if (hasMatch) {`
- ✅ Returning directly: `return isSuccess`
- ✅ Using `== false` or `=== false` as a replacement for the banned `!` operator (if permitted by the language's specific guideline).

**Why:** Implicit boolean evaluation is a universal standard. The AI incorrectly generalized the `=== false` rule into `=== true`. `true` is redundant and prohibited.

---

## British English Spelling — TOTAL BAN

🔴 **NEVER use British English spelling (e.g., `behavior`, `recognise`) in the codebase.**

Forbidden:
- ❌ `behavior`
- ❌ `recognise`
- ❌ `color`, `initialize`

Allowed work:
- ✅ US English spelling: `behavior`, `recognize`, `color`, `initialize`

**Why:** The codebase strictly enforces US English to pass the misspell linter and ensure global consistency.

---

## Golang Underscore Variable Naming — TOTAL BAN

🔴 **NEVER use underscores (`snake_case`) for variable, struct, or function names in Golang.**

Forbidden:
- ❌ `user_id`, `has_error`, `api_key`
- ❌ `type user_model struct`

Allowed work:
- ✅ `userId` or `userID` (camelCase for variables)
- ✅ `hasError`, `apiKey`
- ✅ `type UserModel struct` (PascalCase for structs/exported types)

**Why:** Go conventions explicitly dictate `camelCase` or `PascalCase`. Underscores violate the language's core style guide and will fail standard linters.

---

## Go Interface Suffix — TOTAL BAN

🔴 **NEVER suffix Go interfaces with `Interface` (e.g., `WriterInterface`, `StreamerInterface`).**

Forbidden:
- ❌ `type WriterInterface[T any] interface`
- ❌ `type StreamerInterface[T any] interface`
- ❌ `type HandlerInterface interface`

Allowed work:
- ✅ Idiomatic Go `-er` interfaces: `type Writer[T any] interface`, `type Streamer[T any] interface`, `type Reader interface`, `type Formatter[T any] interface`.

**Why:** Go conventions mandate concise, idiomatic `-er` naming for single- or few-method interfaces representing behavior. Suffixing with `Interface` is an anti-pattern imported from other languages and strictly prohibited in this repository.

---

---

## Uppercase ID Acronym in Identifiers — TOTAL BAN

🔴 **NEVER use all-caps `ID` in variable names, struct fields, method names, or function parameters.**

Forbidden:
- ❌ `UserID`, `OrderID`, `AccountID`, `TraceID`, `ID`
- ❌ `GetID()`, `SetID()`, `traceID`

Allowed work:
- ✅ PascalCase `Id`: `UserId`, `OrderId`, `AccountId`, `TraceId`, `Id`
- ✅ camelCase `id`: `userId`, `orderId`, `accountId`, `traceId`, `id`

**Why:** Acronym casing must be normalized to `Id` in PascalCase and `id` in camelCase across all languages to eliminate capitalization inconsistencies and pass repository naming linters.

---

---

## Boolean Fields Without Positive Prefixes — TOTAL BAN

🔴 **NEVER define boolean fields, variables, or properties without an explicit positive prefix (`is`, `has`, `should`, `can`).**

Forbidden:
- ❌ `Active bool`, `Success bool`, `Match bool`, `Ready bool`
- ❌ `active: boolean`, `success: boolean`

Allowed work:
- ✅ `IsActive bool`, `IsSuccess bool`, `HasMatch bool`, `IsReady bool`
- ✅ `isActive: boolean`, `isSuccess: boolean`

**Why:** Bare boolean identifiers violate the repository's positive-polarity naming convention and impair readability in conditional guard clauses.

---

---

## Typed Nil Error Interface Return & ErrorWrapper Error() Implementation — TOTAL BAN

🔴 **NEVER implement Error() string on Result/Envelope structs, and NEVER return (*apperror.AppError)(nil) directly to a standard error return.**

Forbidden:
- ❌ Implementing `func (ew *ErrorWrapper) Error() string` on `ErrorWrapper` or envelope structs (triggers `errname` linter).
- ❌ Returning `res.AppError()` directly from functions returning `error` interface without checking `res.IsFailure()` (creates non-nil `error` interface containing typed nil pointer).

Allowed work:
- ✅ Call `res.AsError()` or `res.ErrOrNil()` when returning standard `error` interface from terminal command dispatchers.
- ✅ Inspect `res.AppError()` or `res.Err` only when concrete `*apperror.AppError` pointer is required.

**Why:** In Go, `(error)((*apperror.AppError)(nil)) != nil` evaluates to `true`, causing false-positive errors on successful commands. Additionally, `errname` linter flags non-Error types implementing `Error() string`.

---

---

## Gocritic appendAssign Pattern Violation — TOTAL BAN

🔴 **NEVER write slice concatenation where the `append` result is not assigned to the same slice variable (e.g. `all := append(sliceA, sliceB...)`).**

Forbidden:
- ❌ Writing `all := append(a, b...)` where `a` is not overwritten (triggers gocritic `appendAssign`).
- ❌ Re-slicing or mutating incoming function argument slices directly in callers.

Allowed work:
- ✅ Allocate a fresh slice with exact capacity `make([]T, 0, len(a)+len(b))` and sequentially append, or extract a dedicated `merge*` helper function.
- ✅ Assign the append result back to the same slice variable `a = append(a, b...)` if intended.

**Why:** In Go, calling `append(a, b...)` without reassigning to `a` risks mutating the underlying array backing `a` if it has excess capacity, introducing subtle data races and side effects. Gocritic flags this in CI baseline guards.

---

---

## Lowercase String Equality Comparisons & Missing `strings.EqualFold` — TOTAL BAN

🔴 **NEVER compare strings case-insensitively using `strings.ToLower(a) == strings.ToLower(b)` or `strings.ToLower(a) == "literal"`.**

Forbidden:
- ❌ Allocating new lowercased strings on the heap via `strings.ToLower(x)` just to compare equality.
- ❌ Comparing strings with `strings.ToLower(a) == strings.ToLower(b)`.
- ❌ Using lowercase conversions for user confirmations, flags, CLI keywords, or protocol headers.

Allowed work:
- ✅ Always use standard library `strings.EqualFold(a, b)` ("strings unfold").
- ✅ Zero heap allocations (0 B/op, 0 allocs/op) and short-circuits immediately on first mismatched rune.

**Why:** User explicitly mandated: "And also, I've seen in the code you are trying to compare the code in lowercase. Try not to do that. the specific method strings unfold, which is a lot more faster. Try to use that when you are comparing two strings without the case sensitivity."

---

---

## Filesystem-Based Redundancy Scanning & Missing Ingestion Uniqueness — TOTAL BAN

🔴 **NEVER scan the filesystem (`os.Stat`, directory walks) or perform in-memory table iterations to detect duplicate repositories, and NEVER insert files or repositories without SQLite uniqueness guarantees.**

Forbidden:
- ❌ Scanning the disk or calling `isGitRepo(dest)` via filesystem inspection to find duplicate repositories.
- ❌ Loading entire database tables into Go application memory with `db.ListRepos()` to loop and group duplicates.
- ❌ Raw `INSERT INTO RepoFile` without `ON CONFLICT` upsert semantics.
- ❌ Adding repositories or files to pools without database-level uniqueness enforcement.

Allowed work:
- ✅ Always detect redundant repositories directly in SQLite via SQL aggregation:
  `SELECT LOWER(RTRIM(CASE WHEN HttpsUrl != '' THEN HttpsUrl ELSE SshUrl END, '.git')) AS cleanUrl, COUNT(*) FROM Repo WHERE HttpsUrl != '' OR SshUrl != '' GROUP BY cleanUrl HAVING COUNT(*) > 1;`
- ✅ Optimize and deduplicate redundant repositories in SQLite before running pull pools (`OptimizeRedundantPullPool` in `cli/cmdpull/pull_dedup.go`).
- ✅ Enforce `UNIQUE` constraints and `ON CONFLICT(...) DO UPDATE` upsert semantics on all ingestion pipelines (`RepoFile`, `Repo`).

**Why:** User explicitly mandated: "You can find the redundancy from your SQLite database, not from file system. Okay, so in future, when you add new files, you make sure that it is unique. Do you understand?"

---

---

## Inverted Success Booleans (`!isSuccess`) & Missing Direct `isFail` Failure Checks — TOTAL BAN

🔴 **NEVER evaluate inverted success booleans (e.g., `!isSuccess`, `!response.isSuccess`, `!res.IsSuccess()`, `!record.IsSuccess`) to detect failure states. ALWAYS provide and call explicit failure properties or methods (`isFail`, `isFailed`, `IsFail()`, `IsFailed()`).**

Forbidden:
- ❌ Inverting positive success flags to branch on failure (`if (!response.isSuccess) { ... }`, `if !r.IsSuccess { ... }`).
- ❌ Writing assertions like `if len(runs) != 1 || !runs[0].IsSuccess { ... }`.
- ❌ Designing result wrappers or error envelopes that omit explicit failure accessors (`isFail` / `IsFail()`).

Allowed work:
- ✅ Use direct affirmative failure checks: `if response.isFail { ... }` or `if r.IsFail() { ... }`.
- ✅ Ensure all Result types, query wrappers (PHP, Python, TypeScript), and audit/log records implement explicit failure indicators:
  - PHP: `QueryResult::$isFail`, `QueryResult::$isSuccess`
  - Python: `dict["is_fail"]`, `dict["is_success"]`
  - TypeScript: `QueryResult.isFail`, `QueryResult.isFailed`, `QueryResult.isSuccess`
  - Go: `.IsFail() bool`, `.IsFailed() bool`, `.IsSuccess() bool`

**Why:** Inverted booleans (`!isSuccess`) introduce negative polarity reasoning and double-negative complexity in guard clauses. Providing explicit `isFail` / `is_fail` states reduces cognitive overhead, ensures robust error logging, and standardizes error inspection across polyglot components.


- Never resolve a rebase/push conflict by discarding another worker's landed implementation of the same file. Reconcile: keep their architecture, re-apply your functional delta on top (proven 2026-10-17: `llm_train_muse.go` dual-vault refactor was kept, priority flipped to repo-cache-first instead of replacing it).

- Never run `git add -A` blindly when subagent workers are active: a worker's out-of-scope files get swept into your commit. Always `git status --porcelain` first and stage only intended paths (proven 2026-10-17: rogue worker's spec-276/277 files were caught via `git show --stat` after the fact; history had to be reset and legitimate changes re-applied).

- Never prompt the operator for confirmation in destructive or developer cache clean commands (`gitmap os dev-clean`) without first computing and displaying an upfront ANSI dry-run preview with item counts and total reclaimable metrics.

- Never rely solely on pre-existing records in `devtools_cache_paths` without actively detecting and probing missing ecosystem discovery rules (such as `cargo`) across dev drives and toolchain directories.

---
