# What to Read

## Shared Global Contract

1. **GitMap Search & Command Primacy**: Always search via `gitmap aum search`, `gitmap find`, `gitmap cat`, and `gitmap lines`. Never use `rg`, `grep`, `Select-String`, or inline Python search loops.
2. **Relative Git Paths Only**: Never embed machine-specific drive letters (`<drive>:/`, e.g. Windows drive roots) or `file:` URI schemes inside code, configs, specs, docs, or AI memory.
3. **UNIX LF Line Endings (Automatic)**: Always use `\n` line endings; `\r\n` (CRLF) is banned. Git (`core.autocrlf=false`, `core.eol=lf`), `.gitattributes`, `.editorconfig`, IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` enforce LF automatically — **DO NOT** run `04-newline-fixer.py` after routine edits.
4. **Error Return Sovereignty**: Return typed errors (`*appfault.AppError` / `Result[T]`); never swallow errors or exit from leaf functions.
5. **Code Discipline**: Keep functions `<= 15` lines, files `<= 300` lines, zero nested `if` blocks, and positive booleans (`is*`/`has*`) only.
6. **Contrast & Design Restrained UI**: Follow `02-spec/07-design-system/` (`51`–`59`); dark fields use light ink, light fields use dark ink, hover changes color/border/opacity over `300ms` with `transform: none`.
7. **Push = Done**: Every committed change must be pushed to upstream before marking work complete.
8. **Trailing Consolidated E2E & Deploy Orchestration**: When operating inside AGM-managed queues (`agm test` / `agm deploy`), place tests in separate files, enqueue manifests via `agm test enqueue --stdin`, defer mid-queue so E2E/testing/deploy runs once at the end (`[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` -> `agm test run --consolidated --force --parallel`), and never run standalone LF-check verification loops.
