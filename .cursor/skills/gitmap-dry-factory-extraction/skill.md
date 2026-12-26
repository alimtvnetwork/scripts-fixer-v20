---
name: gitmap-dry-factory-extraction
description: >-
  Extract shared Go helpers (sqliteopen, childpath, strutil, flagutil,
  http_envelope) cleanly with intra-package splits and zero exported breakage.
---

# GitMap DRY Factory Extraction

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Keep shared factories cycle-free (leaf packages only) | Introduce circular imports between `cmd*` and `store` |
| Enforce `SetMaxOpenConns(1)`, WAL, `foreign_keys=ON`, `synchronous=NORMAL` | Copy-paste raw SQLite pragma boilerplate across packages |
| Decompose monoliths `<= 300L` / functions `<= 15L` | Rename exported public signatures silently during refactors |
| Verify every extracted helper with isolated `t.TempDir()` unit tests | Run destructive OS or live network calls in unit tests |
