# 12: Release Governance, Hygiene, and README Sync

**Spec ID:** `REL-12`
**Status:** Active (Normative)
**Scope:** Branch-locked release channel isolation (`main` stable vs `beta` preview), atomic version bumping, `@aukgit`-only attribution policy, mandatory `README.md` + `README_EN.md` synchronization for stable releases, and zero-absolute-path release artifact hygiene.
**Companion Specs:**

- [07-release-metadata.md](./07-release-metadata.md)
- [08-known-issues-and-fixes.md](./08-known-issues-and-fixes.md)
- [10-polyglot-targets-and-multi-binary-bundling.md](./10-polyglot-targets-and-multi-binary-bundling.md)

---

## 1. Strict Channel Separation: `main` vs `beta`

Production update feeds and preview pre-releases MUST NEVER cross branches or pollute each other's release channels:

| Attribute | Stable Channel (`main`) | Preview Channel (`beta`) |
|---|---|---|
| Git Branch | `main` ONLY | `beta` ONLY |
| Tag Format | Pure numeric SemVer: `vX.Y.Z` (MUST NOT contain `-`) | Hyphenated pre-release: `vX.Y.Z-beta.N` (MUST contain `-beta.`) |
| GitHub Release Flags | `prerelease: false`, promotes `latest` | `prerelease: true`, `makeLatest: false` (+ rolling `preview` pointer) |
| README Changelog Sync | **Mandatory** (`README.md` + `README_EN.md`) | **Omitted** from stable README files (recorded only in changelogs) |
| Auto-Updater Feed | Serviced to production desktop & CLI auto-updaters | Opt-in preview testers only |

### Release Workflow Pre-Gate

1. Reject any tag pushed from the wrong branch (for example `v4.36.0` on `beta`, or `v4.36.0-beta.1` on `main`).
2. Verify CI tests/checks passed on the exact tagged commit SHA (`github.sha`) and confirm formatting (`cargo fmt -- --check` / `gofmt`).
3. Keep `generateReleaseNotes: false` so GitHub does NOT auto-append unauthorized handles or noisy PR merge prose.

---

## 2. Atomic Version Sync & Exact Tag-to-Changelog Parity

1. **Single Atomic Bump Command (`npm run bump <patch|minor|beta|X.Y.Z>` / `bump-version.mjs`):**
   - Synchronize every project manifest together (`package.json`, `Cargo.toml`, `tauri.conf.json`, `version.txt`, changelog skeleton) in one commit BEFORE creating the release tag.
2. **Exact Heading Match:**
   - Changelog section headings inside `CHANGELOG.md` and `CHANGELOG_EN.md` MUST match the Git tag name character-for-character including the leading `v` and any `-beta.N` suffix (e.g. `## v4.36.0` or `## v4.36.0-beta.2`).

---

## 3. `@aukgit`-Only Attribution Policy

Audit Git commits strictly across `<last-tag>..HEAD` when authoring release summaries:

- Every attribution marker in `changelog.md`, `changelog_en.md`, and GitHub Release notes MUST credit strictly `@aukgit` (for example `(Thanks to @aukgit)`).
- Release notes and changelogs MUST NOT include any other `@username` handle so published GitHub Release contributor metadata lists `@aukgit` cleanly without spurious external mentions.

---

## 4. Mandatory `README.md` + `README_EN.md` Sync (Stable Releases)

Whenever publishing a stable release on `main`:

1. Update detailed entry in `CHANGELOG.md` and `CHANGELOG_EN.md`.
2. Update the concise release summary block under `## 📝 Changelog` in **BOTH** `README.md` AND `README_EN.md` BEFORE tagging.
3. Updating `CHANGELOG.md` while leaving `README.md` or `README_EN.md` stale is a release blocker (`AC-REL-12-03`).

---

## 5. Zero-Absolute-Path Release & Changelog Invariant

Changelogs, GitHub Release notes, commit messages, and specifications MUST NEVER expose workstation filesystem paths (`<drive>:/...`, `/home/...`, `/Users/...`, `file-scheme URI`).

- All file references MUST be repository-relative Git paths (e.g., `src/components/...`, `src-tauri/crates/...`, `02-spec/16-generic-release/...`).
- Release CI validators SHOULD scan extracted release notes and fail loudly if OS-absolute path patterns appear.

---

## 6. Thinking-Cache Invalidation Flag Control

Projects shipping desktop thinking/prompt caches expose controlled upgrade migration flags (`SuggestionDeleteThinkingModal`):

| Release Kind | Flag State | Behavior |
|---|---|---|
| Routine patch / feature release | `SUGGESTION_DELETE_THINKING_STORE = false` | Silent seamless upgrade without cache prompt |
| Breaking thinking-cache schema change | `SUGGESTION_DELETE_THINKING_STORE = true`, `SUGGESTION_TARGET_VERSION = '<X.Y.Z>'` | Shows one-time upgrade cleanup prompt persisted in `gui_config.json` |

---

## 7. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-REL-12-01` | Release workflow blocks pure SemVer tags on `beta` and `-beta.N` tags on `main` | Tag-branch validator dry test |
| `AC-REL-12-02` | `bump-version.mjs` syncs `package.json`, `Cargo.toml`, `tauri.conf.json`, and changelog headings identically | Run `npm run bump` in test branch or inspect synced versions |
| `AC-REL-12-03` | Stable release updates `CHANGELOG.md`, `CHANGELOG_EN.md`, `README.md`, and `README_EN.md` together | Diff check ensuring all 4 files contain target `vX.Y.Z` heading |
| `AC-REL-12-04` | Release notes use `generateReleaseNotes: false` and contain no `@` handle other than `@aukgit` | Regex audit on changelog and generated release body |
| `AC-REL-12-05` | Release bodies, commit messages, and changelogs contain zero absolute filesystem paths or `file:` URIs | Run `check-forbidden-spec-paths` / path regex scan |
| `AC-REL-12-06` | `prerelease: true` and `makeLatest: false` apply strictly on `beta` pre-releases | Inspect GitHub release API payload schema |
