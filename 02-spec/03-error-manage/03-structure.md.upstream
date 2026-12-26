# 03-error-manage — Structure Summary

**Version:** 3.3.0
**Generated:** 2026-11-29
**Total Files:** 135 files (119 Markdown + 11 JSON + 4 MJS + 1 PNG across `01`–`05` + root)
**Health Score:** 100/100 (A+)

---

## Quick Navigation

```text
03-error-manage/
├── readme.md                                    <- START HERE
├── 02-improvements.md
├── 03-structure.md                              <- THIS FILE
├── 97-acceptance-criteria.md
│
├── 01-error-resolution/                         (19 files)
│   ├── readme.md
│   ├── 02-error-documentation-guideline.md
│   ├── 03-cross-reference-diagram.md
│   ├── 04-debugging-cheat-sheet.md
│   ├── 03-retrospectives/                       (7 files)
│   │   ├── readme.md
│   │   ├── 02-health-endpoint-mismatch.md
│   │   ├── 03-retry-debounce-dedup-fixes.md
│   │   ├── 04-zip-finalization-before-return.md
│   │   ├── 05-activation-endpoint-mismatch.md
│   │   ├── 06-appfault-package-migration.md
│   │   └── 07-golang-integer-enums-and-pascal-serialization.md
│   ├── 04-verification-patterns/                (2 files)
│   │   ├── readme.md
│   │   └── 02-frontend-backend-sync.md
│   ├── 05-debugging-guides/                     (4 files)
│   │   ├── readme.md
│   │   ├── 02-debugging-php.md
│   │   ├── 03-debugging-go.md
│   │   └── 04-debugging-typescript.md
│   └── app-issues/                              (3 files)
│       ├── readme.md
│       ├── 02-error-management-file-path-and-missing-file-code-red-rule.md
│       └── 03-04-02-url-error-casing-fix.md
│
├── 02-error-architecture/                       (76 files: 69 MD + 6 JSON + 1 PNG)
│   ├── readme.md
│   ├── 02-error-handling-reference.md           <- 3-tier error flow
│   ├── 03-go-delegation-fix.md                  <- DelegatedRequestServer
│   ├── 04-notification-colors.md                <- Toast color tokens & stacked deck
│   ├── 08-appfaults-collection.md
│   ├── 04-error-modal/                          (46 files across 4 subfolders)
│   │   ├── readme.md
│   │   ├── 02-copy-formats.md
│   │   ├── 03-react-components.md
│   │   ├── 04-error-modal-reference.md
│   │   ├── 05-color-themes.md
│   │   ├── 06-error-history-persistence.md
│   │   ├── 07-suppress-global-error.md
│   │   ├── 01-copy-formats/                     (readme + 02..10)
│   │   ├── 02-react-components/                 (readme + 02..09)
│   │   ├── 03-error-modal-reference/            (readme + 02..14 + assets/error-modal-overview-tab.png)
│   │   └── 04-color-themes/                     (readme + 02..04)
│   ├── 05-response-envelope/                    (4 MD + 6 JSON)
│   │   ├── readme.md
│   │   ├── 02-adr.md
│   │   ├── 04-configurability.md
│   │   ├── 05-response-envelope-reference.md
│   │   ├── envelope.schema.json
│   │   └── envelope-{minimal,single,multiple,error,debug}.json
│   ├── 06-apperror-package/                     (13 files)
│   │   ├── readme.md
│   │   ├── 02-apperror-reference.md
│   │   ├── 03-go-apperror-linter-spec.md
│   │   ├── 04-ai-action-plan-apperror-methods.md
│   │   └── 01-apperror-reference/               (readme + 02..08)
│   └── 07-logging-and-diagnostics/              (4 files)
│       ├── readme.md
│       ├── 02-react-execution-logger.md
│       ├── 03-session-based-logging.md
│       └── 04-pluggable-applogger-architecture.md
│
├── 03-error-code-registry/                      (18 files: 11 MD + 3 JSON + 4 MJS)
│   ├── readme.md
│   ├── 02-registry.md                           <- Master error code list
│   ├── 03-integration-guide.md
│   ├── 04-collision-resolution-summary.md
│   ├── 05-error-code-utilization-report.md
│   ├── 06-overlap-validator.md
│   ├── error-codes-master.json
│   ├── 07-schemas/                              (3 files)
│   │   ├── readme.md
│   │   ├── error-code.schema.json
│   │   └── error-codes-index.schema.json
│   ├── 08-linter-scripts/                       (5 files)
│   │   ├── readme.md
│   │   ├── check-utilization-threshold.mjs
│   │   ├── detect-collisions.mjs
│   │   ├── generate-utilization-report.mjs
│   │   └── validate-master-stats.mjs
│   └── 09-templates/                            (2 files)
│       ├── readme.md
│       └── 02-error-codes-template.md
│
├── 04-bug-recording/                            (10 files: 9 MD + 1 JSON)
│   ├── readme.md                                <- Bug Recording index
│   ├── 001-bug-record-schema-spec.md            <- Split-DB & steps.db DDL, 7-state FSM, 18250-18260
│   ├── 002-recording-pipeline-spec.md           <- 3-stage pipeline, 10-step foreignObject, ZIP layout
│   ├── 003-blind-readiness-audit-spec.md        <- 9D audit, G1-G9 gaps, 100-pt rubric
│   ├── 004-ui-hud-and-explorer-spec.md          <- HUD, DOM interceptor, interceptedSafeInvoke, 0.5x-4x replay
│   ├── 005-cli-and-cross-stack-adapters-spec.md <- Transport map, hydration, 18 CLI cmds, Go/Py/PHP adapters
│   ├── 006-presentation-lightweight-mode-spec.md<- HTML/Presentation 4/6/7-tier smart fix & report.html
│   ├── 007-blind-ai-400-step-bug-recording-roadmap.md <- Granular Step 001-400 roadmap (9 phases)
│   ├── 008-bug-recording-checklists-and-gates.md<- Master checklist, AC-BUG-001..012, automated gates
│   └── error-codes.json                         <- Registered BUG codes (18250-18260)
│
└── 05-notifications/                            (8 files: 7 MD + 1 JSON)
    ├── readme.md                                <- Notifications index
    ├── 001-notification-color-tokens-and-contrast.md      <- --ui-* tokens, 5 severities, 8 category pills
    ├── 002-stacked-toast-deck-and-hover-behavior.md       <- MAX_VISIBLE_TOASTS=3, hover pause, 72px swipe
    ├── 003-notification-tree-split-db-and-rules.md        <- 8 category-*.db & notification-rules.db DDL
    ├── 004-notification-center-and-error-modal-integration.md <- Navbar capsule, 3-tab modal, 5000ms escalation
    ├── 005-cross-stack-notification-adapters-and-cli.md   <- TS/Go/Python/PHP adapters & agm notifications CLI
    ├── 006-blind-ai-400-step-notification-roadmap.md      <- N001-N200 + B001-B200 roadmap & AC-NOTIF-001..010
    └── 007-notification-error-codes.json                  <- Registered NOTIF codes (18300-18310)
```

---

## Category Summary

| # | Category | Purpose | Files | Assets |
| --- | ---------- | --------- | ------ | -------- |
| 01 | **Error Resolution** | Debugging guides, retrospectives, verification patterns, cheat sheet | 19 MD | — |
| 02 | **Error Architecture** | 3-tier error flow, error modal, response envelope, apperror, logging, notification colors | 69 MD | 6 JSON, 1 PNG |
| 03 | **Error Code Registry** | Master registry, schemas, scripts, templates, collision resolution | 11 MD | 3 JSON, 4 MJS |
| 04 | **Bug Recording** | Schema, 10-step SVG pipeline, HUD/Explorer/Replay, Presentation Mode, 400-step roadmap, gates | 9 MD | 1 JSON |
| 05 | **Notifications** | Toast deck, `--ui-*` tokens, 8-category Split-DB tree, `ErrorModal` escalation, `NOTIF-18300..18310` | 7 MD | 1 JSON |

---

## Three-Tier Architecture (Core Concept)

```text
Tier 1: Delegated Server (PHP/other) -> structured error responses, stack traces
Tier 2: Go Backend                   -> apperror / appfault package, DelegatedRequestServer, session logging
Tier 3: Frontend (React)             -> Error store, Global Error Modal, toast deck, Bug Recorder HUD
```

---

## Key Entry Points by Role

| I need to… | Start at |
| ------------ | ---------- |
| Debug an error | [`01-error-resolution/04-debugging-cheat-sheet.md`](./01-error-resolution/04-debugging-cheat-sheet.md) |
| Understand the error flow | [`02-error-architecture/02-error-handling-reference.md`](./02-error-architecture/02-error-handling-reference.md) |
| Build/modify the error modal | [`02-error-architecture/04-error-modal/04-error-modal-reference.md`](./02-error-architecture/04-error-modal/04-error-modal-reference.md) |
| Format API responses | [`02-error-architecture/05-response-envelope/05-response-envelope-reference.md`](./02-error-architecture/05-response-envelope/05-response-envelope-reference.md) |
| Add a new error code | [`03-error-code-registry/02-registry.md`](./03-error-code-registry/02-registry.md) + [`09-templates/02-error-codes-template.md`](./03-error-code-registry/09-templates/02-error-codes-template.md) |
| Review a past incident | [`01-error-resolution/03-retrospectives/readme.md`](./01-error-resolution/03-retrospectives/readme.md) |
| Validate error code ranges | [`03-error-code-registry/06-overlap-validator.md`](./03-error-code-registry/06-overlap-validator.md) |
| Implement Bug Recording (Full) | [`04-bug-recording/001-bug-record-schema-spec.md`](./04-bug-recording/001-bug-record-schema-spec.md) + [`007-blind-ai-400-step-bug-recording-roadmap.md`](./04-bug-recording/007-blind-ai-400-step-bug-recording-roadmap.md) |
| Implement Presentation Smart Fix | [`04-bug-recording/006-presentation-lightweight-mode-spec.md`](./04-bug-recording/006-presentation-lightweight-mode-spec.md) |
| Implement Notifications & Escalation | [`05-notifications/readme.md`](./05-notifications/readme.md) + [`02-error-architecture/04-notification-colors.md`](./02-error-architecture/04-notification-colors.md) |

---

## Consolidation Source

This spec supersedes three archived folders:

| Archived Source | Content Merged Into |
| ---------------- | ------------------- |
| Legacy error resolution notes | `01-error-resolution/` |
| Legacy error architecture & modal docs | `02-error-architecture/` |
| Legacy registry & bug recording drafts | `03-error-code-registry/`, `04-bug-recording/`, `05-notifications/` |
