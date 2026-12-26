# AI Merge Hunk Packet: `readme.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ | [03-release-pipeline.md](./03-release-pipeline.md) | CI/CD workflow structure, triggers, and stages (companion: [../12-cicd-pipeline-workflows/05-release-pipeline.md](../12-cicd-pipeline-workflows/05-release-pipeline.md)) |
+ | [10-polyglot-targets-and-multi-binary-bundling.md](./10-polyglot-targets-and-multi-binary-bundling.md) | Go, Rust/Tauri, npm/Vite, Python `zipapp`/asset embedding, Downloads ZIP & Linux CI caching |
+ | [11-gitlab-raw-chunked-release-channel.md](./11-gitlab-raw-chunked-release-channel.md) | End-to-end GitLab raw chunked distribution workflow + runnable dual-end Python scripts |
+ | [12-release-governance-hygiene-and-readme-sync.md](./12-release-governance-hygiene-and-readme-sync.md) | `main` vs `beta` release governance, `@aukgit` attribution & `README.{md,_EN.md}` sync |
+ | [13-smart-build-concurrency-and-host-execution.md](./13-smart-build-concurrency-and-host-execution.md) | Host-native vs. Docker Rust build trade-offs, cross-process build lock, CPU/RAM worker scaling & Python builder API |
+ - **Strict Relative Git Paths Only** — all file paths, markdown links, release notes, changelog entries, manifests, and release documentation MUST strictly use relative Git paths (e.g. `02-spec/...`, `cmd/...`). There is a TOTAL BAN on absolute filesystem paths (`/absolute/...`, `<drive>:/...`) and `file:` URIs across all release pages, changelogs, and release assets.
```
