# 10: Polyglot Targets and Multi-Binary Bundling

**Spec ID:** `REL-10`
**Status:** Active (Normative)
**Scope:** Cross-platform release packaging across Go, Rust/Tauri multi-binary suites, TypeScript/npm frontends, Python automation bundling (`zipapp`/PyInstaller) and compile-time asset embedding (`//go:embed`, `include_str!`/`OnceLock`), Downloads companion ZIP staging, and Linux CI caching.
**Companion Specs:**

- [02-cross-compilation.md](./02-cross-compilation.md)
- [06-release-assets.md](./06-release-assets.md)
- [11-gitlab-raw-chunked-release-channel.md](./11-gitlab-raw-chunked-release-channel.md)
- [12-release-governance-hygiene-and-readme-sync.md](./12-release-governance-hygiene-and-readme-sync.md)

---

## 1. Language Target Packaging Contracts

### 1.1 Go Static Cross-Compilation & Asset Embedding

- Compile fully static binaries using `CGO_ENABLED=0`, `-trimpath`, and `-ldflags="-s -w -X <module>/version.Version=<ver>"` across `windows/amd64`, `linux/amd64`, `linux/arm64`, `darwin/amd64`, and `darwin/arm64`.
- Synchronize binary version source of truth (e.g. `version.txt` / `cmdversion`) before compiling so `--version` matches Git tag parity unconditionally.
- Embed companion installer templates, JSON schemas, and static HTML templates directly inside the compiled binary using `//go:embed` so standalone CLI binaries operate offline without external script dependencies (`E9000` prevention).

### 1.2 Rust / Tauri Multi-Binary Mirroring & Universal Darwin

Applications exposing both GUI (`agm-ui`) and headless/service CLI (`agm`, `agm-alim`) binaries MUST compile, bundle, and mirror all companion executables cleanly:

1. **Workspace Dependency Sequencing:** Build foundational crates (`agm-foundation`, `agm-modules`, `agm-proxy`, `agm-shell`) cleanly respecting `--lowmem` sequential mode when running on `< 16 GB` Linux hosts.
2. **Paired Mirror Staging:** Copy built release executables and Windows `.pdb` debug symbols together into both target output directories (`dist-release/`, `src-tauri/target/release/`) and local install roots (`%LOCALAPPDATA%\Programs\agm-alim\`, `%LOCALAPPDATA%\agm-cli\agm.exe`, `~/.local/bin/`).
3. **macOS Universal (`lipo`) Assembly (`before-bundle.js`):** Build both `aarch64-apple-darwin` and `x86_64-apple-darwin` targets and merge fat universal CLI/helper binaries via `lipo -create -output <universal_bin> <arm64_bin> <x86_64_bin>` prior to Tauri bundle signing.
4. **Compile-Time Prompt & Schema Embedding:** Embed static prompt templates, SQL DDLs, and default manifests using `include_str!` / `include_bytes!` initialized lazily with `std::sync::OnceLock` (zero runtime filesystem asset lookup failures).

### 1.3 TypeScript / npm Frontend & Code Generation Gate

- Execute generator pre-steps (such as `generate-prompt-templates.js`) BEFORE running `tsc` / `vite build`.
- Evaluate artifact freshness prior to packaging desktop installers: compare source tree mtimes against `dist/` outputs; trigger `npm run build` automatically whenever `dist/` is missing or stale.
- Use `npm ci` in CI and release verification to keep dependency graphs deterministic.

---

## 2. Python Automation Bundling & Compiled Asset Embedding

Automation repositories maintaining operational Python pipelines (`03-ai-scripts/`, `scripts/`) alongside Rust or Go host binaries MUST ensure automation tools execute seamlessly both from Git checkouts and inside frozen/packaged distributions:

| Distribution Pattern | Packaging Tooling | Path Resolution & Asset Fallback Contract |
|---|---|---|
| **Modular Shared Library** | Keep core CLI constants, error wrappers, and deploy engines in shared modules (`03-ai-scripts/deploy_lib/`, `scripts/deploy_common.py`) imported by thin entrypoints | Avoid duplicating logic across `54-`, `55-`, `58-`, `59-` orchestration scripts |
| **Standalone Python Archive (`.pyz`)** | `python -m zipapp <pkg_dir> -o dist/<tool>.pyz -p "/usr/bin/env python3"` | Read bundled data files via `importlib.resources.files(...)` with fallback to `Path(__file__).resolve().parent` |
| **Frozen Native Executable** | PyInstaller `--onefile` / Nuitka bundle for target OS lacking Python runtime | Guard asset resolution with `getattr(sys, "frozen", False)` checking `sys._MEIPASS` before falling back to relative repo paths |
| **Host Binary Resource Embed** | Embed companion scripts (`install-gitlab.ps1`, `install-gitlab.sh`) inside Rust (`include_str!`) or Go (`//go:embed`) host binaries | CLI extractors write embedded templates cleanly to temp staging when offline or when repo checkout scripts are absent |

---

## 3. Downloads Companion ZIP Staging & Duplicate Guard

When packaging human-facing release bundles into the user's Downloads folder (`Antigravity-Manager-v<ver>/`):

1. **Sandboxed Path Unwrap:** If running inside an isolated Antigravity instance home directory (`.antigravity_tools/instances/<id>/home`), unwrap to the primary user profile Downloads folder (`%USERPROFILE%\Downloads` / `~/Downloads`) rather than hiding release zips inside an instance sandbox.
2. **Staged Directory Contents:** Stage `<Project>-v<ver>/` containing:
   - Paired platform binaries (`agm-ui`, `agm-alim`, `agm` + optional `.pdb`)
   - Embedded per-release `install.ps1` and `install.sh` installers
   - Generated `.sha256` checksum manifest
3. **No-Duplicate Re-Compression Guard:** If `<Project>-v<ver>-<platform>.zip` already exists and `size > 0`, reuse the verified archive rather than re-compressing unconditionally (unless `--force` is passed).
4. **Compression & Integrity Waterfall:**
   - Primary: `7z a -tzip -mx=9 <out.zip> <staged_dir>/*`
   - Fallback when `7z` is missing: Python `zipfile.ZipFile(..., compression=zipfile.ZIP_DEFLATED, compresslevel=9)` followed by `ZipFile.testzip() == None` verification.
5. **Interactive OS Reveal:** After writing verified archive in interactive workstation mode (never in `--ci`), reveal and focus the artifact in native Explorer/Finder (`explorer.exe /select,"<zip>"`, `open -R`, or `xdg-open`).

---

## 4. Linux CI Build Caching (`release.yml`)

To avoid 30+ minute cold Linux builds on CI runners:

```yaml
- name: Setup Node with npm cache
  uses: actions/setup-node@v5
  with:
    node-version: "22"
    cache: "npm"

- name: Rust cache scoped to Tauri crate workspace
  uses: Swatinem/rust-cache@v2
  with:
    workspaces: "src-tauri"
```

- Install `clang` and `lld` / `mold` fast linkers on Ubuntu release runners (`RUSTFLAGS="-C link-arg=-fuse-ld=mold"` when `mold` is available) and cache system WebKit/GTK dependencies when supported to keep Linux release jobs balanced with Windows/macOS runners.

---

## 5. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-REL-10-01` | Go targets build cleanly with `CGO_ENABLED=0`, `-ldflags="-s -w"`, and embedded `//go:embed` templates | Cross-compile check across `linux/amd64` & `windows/amd64` |
| `AC-REL-10-02` | Paired Rust GUI+CLI targets mirror identical versions across `agm-ui`, `agm-alim`, and `agm`, plus universal Darwin `lipo` | Assert `--version` parity across mirrored binaries |
| `AC-REL-10-03` | Frontend `dist/` freshness check rebuilds automatically when `src/` changes | Touch `src/` file and assert `npm run build` executes before bundle |
| `AC-REL-10-04` | Python automation bundle resolves resources identically under source checkout, `zipapp .pyz`, and frozen `sys._MEIPASS` | Run packaged `.pyz` outside repository working directory |
| `AC-REL-10-05` | Downloads staging reuses existing non-empty zip without re-compressing unless `--force`, and passes `testzip()` | Repeat staging run checking zip mtime preservation & integrity |
| `AC-REL-10-06` | `release.yml` configures `Swatinem/rust-cache@v2` (`workspaces: src-tauri`) and `actions/setup-node@v5` (`cache: npm`) | Inspect CI workflow configuration |
