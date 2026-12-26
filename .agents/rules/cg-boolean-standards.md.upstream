# Boolean Naming and Truthiness Standard

## Core Principles

1. **Positive Logic Only:** Always use isDefined or positive checks. NEVER use inverted negative checks like !isEmpty or !is_empty.
2. **Boolean Prefixes:** Boolean variables and methods MUST be prefixed with `is` or `has` ONLY (e.g., `isReady`, `hasData`). NO `can`/`should`/`was`/`will` prefixes and NO negative booleans.
3. **Implicit Checks:** NEVER explicitly check against `true` or `false` (e.g., `if isReady == true` is a TOTAL BAN).
4. **Map Lookups:** Use positive existence checks: if val, isDefined := m[key]; isDefined { ... }.
