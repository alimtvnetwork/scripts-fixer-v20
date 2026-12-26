# AI Merge Hunk Packet: `error-codes.json`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   "$schema": "../03-error-code-registry/07-schemas/error-codes-index.schema.json",
+   "Title": "BUG — Bug Recording Subsystem Error Code Index",
+   "Description": "Canonical registered BUG error codes (18250-18260) within the 18250-18299 ecosystem allocation for DOM capture, Split-DB persistence, redaction, SVG rasterization, presentation export, and replay parity.",
+   "Version": "3.3.0",
+   "Generated": "2026-11-29",
+   "Source": "02-spec/03-error-manage/04-bug-recording/001-bug-record-schema-spec.md",
+   "Project": "BUG",
+   "Range": {
+     "Min": 18250,
+     "Max": 18299
+   },
+   "Format": "Integer ecosystem codes (18250-18260) paired with UPPER_SNAKE_CASE constants and hyphenated wire symbols (BUG-*).",
+   "Note": "All 11 registered BUG codes map 1:1 between wire symbols (e.g., BUG-CAPTURE-FAILED) and schema constants (e.g., BUG_CAPTURE_FAILED). Codes 18261-18299 are reserved for future expansion.",
+   "Categories": [
+       "Name": "Capture",
+       "Range": {
+         "Min": 18250,
+         "Max": 18260
+       },
+       "Source": "02-spec/03-error-manage/04-bug-recording/004-ui-hud-and-explorer-spec.md",
+       "Codes": [
+         {
+           "Code": 18250,
+           "Constant": "BUG_CAPTURE_FAILED",
+           "Description": "Failed to intercept DOM interaction or synthesize visual snapshot.",
+           "Retryable": false,
+           "Http": 500,
+           "Exit": 10
+         },
+         {
+           "Code": 18257,
+           "Constant": "BUG_TELEMETRY_STREAM_ABORTED",
+           "Description": "Real-time telemetry event stream aborted prematurely during recording session.",
+           "Retryable": true,
+           "Http": 502,
+           "Exit": 17
+         },
+         {
+           "Code": 18260,
+           "Constant": "BUG_SVG_RASTERIZATION_FAILED",
+           "Description": "In-memory SVG foreignObject rasterization failed due to tainted canvas or resource inlining failure.",
+           "Retryable": true,
+           "Http": 500,
+           "Exit": 20
+         }
+       ]
+       "Name": "Persist",
+       "Range": {
+         "Min": 18251,
+         "Max": 18256
+       },
+       "Source": "02-spec/03-error-manage/04-bug-recording/001-bug-record-schema-spec.md",
+       "Codes": [
+         {
+           "Code": 18251,
+           "Constant": "BUG_PERSIST_FAILED",
+           "Description": "Failed to persist bug record or telemetry events to SQLite Split-DB.",
+           "Retryable": true,
+           "Http": 500,
+           "Exit": 11
+         },
+         {
+           "Code": 18254,
+           "Constant": "BUG_STORAGE_QUOTA_EXCEEDED",
+           "Description": "Supabase or local offline storage exceeded the 450MB workspace quota threshold.",
+           "Retryable": false,
+           "Http": 507,
+           "Exit": 14
+         },
+         {
+           "Code": 18256,
+           "Constant": "BUG_OFFLINE_CACHE_CORRUPT",
+           "Description": "Corrupted serialization detected in local offline IndexedDB or localStorage cache.",
+           "Retryable": false,
+           "Http": 422,
+           "Exit": 16
+         }
+       ]
+       "Name": "Lifecycle",
+       "Range": {
+         "Min": 18255,
+         "Max": 18255
+       },
+       "Source": "02-spec/03-error-manage/04-bug-recording/001-bug-record-schema-spec.md",
+       "Codes": [
+         {
+           "Code": 18255,
+           "Constant": "BUG_INVALID_STATUS_TRANSITION",
+           "Description": "Requested bug status mutation violates the 7-state deterministic lifecycle machine.",
+           "Retryable": false,
+           "Http": 409,
+           "Exit": 15
+         }
+       ]
+       "Name": "Surface",
+       "Range": {
+         "Min": 18258,
+         "Max": 18259
+       },
+       "Source": "02-spec/03-error-manage/04-bug-recording/006-presentation-lightweight-mode-spec.md",
+       "Codes": [
+         {
+           "Code": 18258,
+           "Constant": "BUG_PROMPT_SYNTHESIS_FAILED",
+           "Description": "Failed to synthesize V6 Tree Swarm, V7 Adaptive, or Presentation Smart prompt from recorded telemetry.",
+           "Retryable": false,
+           "Http": 500,
+           "Exit": 18
+         },
+         {
+           "Code": 18259,
+           "Constant": "BUG_LIGHTBOX_FOCUS_LOST",
+           "Description": "Screenshot lightbox modal unmounted without restoring focus to active step row.",
+           "Retryable": false,
+           "Http": 500,
+           "Exit": 19
+         }
+       ]
+       "Name": "Export",
+       "Range": {
+         "Min": 18252,
+         "Max": 18253
+       },
+       "Source": "02-spec/03-error-manage/04-bug-recording/005-cli-and-cross-stack-adapters-spec.md",
+       "Codes": [
+         {
+           "Code": 18252,
+           "Constant": "BUG_EXPORT_ZIP_FAILED",
+           "Description": "Failed to bundle reproduction manifest, SQLite slice, scripts, HTML report, and screenshots.",
+           "Retryable": true,
+           "Http": 500,
+           "Exit": 12
+         },
+         {
+           "Code": 18253,
+           "Constant": "BUG_RERUN_FAILED",
+           "Description": "Automated rerun replay engine failed to execute reproduction steps.",
+           "Retryable": true,
+           "Http": 422,
+           "Exit": 13
+         }
+       ]
+   ],
+   "Stats": {
+     "TotalCodes": 11,
+     "TotalCategories": 5,
+     "RetryableCodes": 5,
+     "RangeUtilization": "11/50 (22.0%)",
+     "Note": "Conforms to error-codes-index.schema.json with all 11 canonical codes (18250-18260)."
+   }
```
