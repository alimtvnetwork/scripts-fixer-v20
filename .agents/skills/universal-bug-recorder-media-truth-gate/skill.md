---
name: universal-bug-recorder-media-truth-gate
description: >-
  Enforce the 12-point bug recorder media truth gate (CaptureBarrier, cloneDomTreeSafe,
  IHDR and pixel-variance gate, Persist-First SHA-256 dedup before stripping base64,
  and honest expected/persisted manifest counts) when building or auditing bug recorders.
---

# Universal Bug Recorder Media Truth Gate

Read `02-spec/07-design-system/71-bug-recorder-media-truth-gate.md` before modifying any recorder or packager.

## Binary DO / DO NOT Contract

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Route all 7 capture events through one `captureStepMediaAsync` entrypoint | Call synthetic dark-card generators directly (`AGM-RC-01`) |
| Track every capture job/timer in `CaptureBarrier.flushAll()` before `stop` | Flip `isRecording = false` before disk writes settle (`AGM-RC-02`) |
| Validate PNG magic bytes, IHDR `w/h > 0`, size `> 1024`, and `>= 2%` variance | Accept blank/corrupt frames (`AGM-RC-03`) |
| Replace custom elements via `cloneDomTreeSafe` and zero canvases in `finally` | Let hyphenated elements throw during DOM cloning (`AGM-RC-04`) |
| Persist PNGs to ALL roots (incl. `workspacePath`), SHA-256 dedup, strip base64 AFTER | Strip base64 before writing verified disk files (`AGM-RC-05`) |
| Emit true `{ expectedScreenshots, persistedScreenshots, missingScreenshots }` | Inflate manifest counts with `count.max(len)` (`AGM-RC-06`) |
| Use SQLite + verified disk paths and unified `fullScreenPath` key | Store media in `localStorage` (`AGM-RC-08`) |
| Assert real PNG IHDR + zero inline base64 in behavioral E2E tests | Ship text-only mock E2E tests |
