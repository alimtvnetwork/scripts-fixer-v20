---
name: go-byte-enum-codegen
description: >-
  Generate and maintain Go byte-backed enums (byteenum) with enum.spec.json,
  exhaustive switches, aliases, and unit tests via 82-go-byte-enum-generator.py.
---

# Go Byte-Enum Codegen

## Rules

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Generate new enums with `python 03-ai-scripts/82-go-byte-enum-generator.py` | Hand-write boilerplate string enums or codecs |
| Use `type Variant byte` with `Invalid = 0` and `*Type` naming | Use raw string comparisons or magic integers |
| Verify determinism via `--regen-all cli/enums` and `go test ./enums/...` | Edit generated `variant.go` / `vars.go` by hand |
| Register legacy wire synonyms via `enum.spec.json` aliases | Break persisted SQLite/JSON compatibility |
