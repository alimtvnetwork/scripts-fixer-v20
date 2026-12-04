# Strictly Avoid Rules Catalog

> Modular repository of grounded, non-negotiable engineering bans and operational invariants.

## Modular Avoid Domains

| Domain File | Description | Rules Count |
| :--- | :--- | :--- |
| [00-default.md](00-default.md) | **Root Invariants** (LF line endings, Anti-Gravity IDE protection, generic email privacy, git push mandate) | 8 rules |
| [01-code-and-style.md](01-code-and-style.md) | **Code Architecture & Style** (Boolean prefixes, enum conventions, zero nested ifs, error sovereignty) | 13 rules |
| [02-git-and-commits.md](02-git-and-commits.md) | **Git & Commits** (Push-to-remote invariants, URL rewriting hygiene, release commit formatting) | 12 rules |
| [03-shell-and-execution.md](03-shell-and-execution.md) | **Shell & Execution** (Native GitMap vs subshell wrapping, temp directory isolation, test bounds) | 14 rules |
| [04-privacy-and-credentials.md](04-privacy-and-credentials.md) | **Privacy & Credentials** (Zero plaintext credentials, 3-slot email security, public repository visibility) | 14 rules |
| [05-form-hover-avoid.md](05-form-hover-avoid.md) | **Form hover** (no button lift, no light-on-light, input radius ceiling, darker green hover) | 9 checks |
| [06-design-system-avoid.md](06-design-system-avoid.md) | **Design system** (dark on dark, light on light, card count, neuromarketing, hover, CSS3, fact panel, call pair, slider) | 17 checks |

## Invariant Rule Architecture
1. **Root Precedence:** Rules in `00-default.md` apply unconditionally to every agent, turn, and repository.
2. **Project Modular Extensions:** Project-specific or subsystem-specific avoid rules reside in modular topic files.
3. **Zero Blind Regexing:** Never blindly regex-replace forbidden patterns without context validation.
