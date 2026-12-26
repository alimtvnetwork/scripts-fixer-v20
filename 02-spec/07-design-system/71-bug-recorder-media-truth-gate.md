# Card 71: 12-Point Bug Recorder Media Truth Gate

- **Tier:** Tier-2 Component Card (read [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) first)
- **Root Cause:** [`RCA-88`](../22-app-issues/88-bug-recorder-missing-screenshots-agm-vs-catmy-rca.md)
- **Source Spec:** [`04-notifications-and-bug-recorder-media-truth-gate-spec.md`](../21-app/569-zero-friction-lf-universal-design-system-and-bug-media/04-notifications-and-bug-recorder-media-truth-gate-spec.md)

## 1. The 12 Binary Invariants

1. **Single Capture Entry Point:** Route `start`/`click`/`after`/`dialog`/`manual`/`error`/`stop` through one async `captureStepMediaAsync` (ban synthetic dark-card shortcuts).
2. **Capture Fallback Order:** Native OS/Window capture -> Hardened DOM + Live Canvas Composite -> Honest Composite Fallback.
3. **Window-Scoped Native Math:** Map `(clientX * dpr + winOriginX - virtOriginX)` and preserve `variant` (`main|after|error`) + `isError`.
4. **Unified `CaptureBarrier`:** Track every promise, delayed `after`-shot timer (`180–200ms`), and disk IPC write (`3000ms` timeout); on `stop`, flush all before snapshotting.
5. **Custom-Element Safe Cloning (`cloneDomTreeSafe`):** Skip `SCRIPT`/`NOSCRIPT`/`VITE-ERROR-OVERLAY`; replace hyphenated custom elements with neutral `<div>`/`<g>`.
6. **Flex/Scroll Hydration & Pre-Prune Tagging:** Hydrate live rects before pruning overlays; tag `<canvas>`/`<input>` with `data-cap-id` first; serialize SVG via `Blob` URL.
7. **Deterministic Canvas Release:** Zero `canvas.width = 0; canvas.height = 0;` inside `finally` blocks.
8. **Pixel & IHDR Quality Gate:** Reject PNG unless magic `\x89PNG\r\n\x1a\n`, IHDR `w > 0 && h > 0`, size `> 1024`, and `>= 2%` non-background variance (`16x16` sample grid).
9. **Atomic Persist-First -> SHA-256 Dedup -> Strip Base64 AFTER:** Write PNGs to ALL roots (incl. `workspacePath/.logs/recorded-bugs/<id>/screenshots/`) and dedup before stripping base64. Unify key `fullScreenPath`.
10. **SQLite + Disk SSOT:** Never store media in `localStorage` or drop `screenshots: 0` on quota errors.
11. **Zero-Lie Media Truth Gate:** `manifest.json` MUST emit `{ expectedScreenshots, persistedScreenshots, missingScreenshots }` from real verified disk PNGs (ban `count.max(len)`); emit `images/index.json`; guard ZIPs with `ZipBombGuardService`; support 2 MB chunked upload diagnostics.
12. **Behavioral E2E Truth Gate:** Record real interactions -> stop -> inspect `session.json`, `manifest.json`, and `.zip` -> assert `persistedScreenshots >= expectedStepCount`, valid IHDR, zero inline base64.

## 2. `AGM-RC-01..08` Defect Mapping Table

| Defect ID | Failure Mode | Required Fix | Invariant |
| :--- | :--- | :--- | :---: |
| **`AGM-RC-01`** | Live capture bypassed via synthetic dark-card generator | Route all 7 events through `captureStepMediaAsync` | `#1` |
| **`AGM-RC-02`** | `stop` flipped `isRecording=false` before pending captures wrote | Track all jobs in `CaptureBarrier.flushAll()` | `#4` |
| **`AGM-RC-03`** | Missing blank-void pixel variance check let empty frames pass | Enforce `>= 2%` variance + IHDR + size `> 1024` | `#8` |
| **`AGM-RC-04`** | Custom elements threw inside DOM clone serialization | Replace custom elements via `cloneDomTreeSafe` | `#5` |
| **`AGM-RC-05`** | Base64 stripped before writing PNGs to `workspacePath` root | Persist-First -> SHA-256 Dedup -> Strip AFTER | `#9` |
| **`AGM-RC-06`** | `manifest.json` inflated counts via `count_png_files.max(len)` | Emit true `{ expectedScreenshots, persistedScreenshots, missingScreenshots }` | `#11` |
| **`AGM-RC-07`** | Native capture lost DPI/origin offset & `variant` flag | Apply window-origin DPI math & preserve `variant`/`isError` | `#3` |
| **`AGM-RC-08`** | `localStorage` quota overflow silently reset `screenshots: 0` | Store media metadata in SQLite + verified disk paths | `#10` |
