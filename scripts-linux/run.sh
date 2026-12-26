#!/usr/bin/env bash
# Root dispatcher for Linux installer toolkit.
# Verbs:
#   install | check | repair | uninstall      (per-script or all)
#   health           system-wide doctor: ok/drift/broken/uninstalled per id + summary
#   repair-all       run install for every id whose health is drift|broken|uninstalled
#                    (skip ok). Honors --only-drift to limit to broken installs.
#   --list           list all registered scripts
#   -I <id>          restrict to a single script id
#   --parallel N     run N installs in parallel (install verb only)
#   --json           (health only) emit machine-readable JSON to stdout
#   --only-drift     (repair-all only) only repair ids with state=drift
set -u

ROOT="$(cd "$(dirname "$0")" && pwd)"
export DOCTOR_ROOT="$ROOT"
export SCRIPT_ID="root"
. "$ROOT/_shared/logger.sh"
. "$ROOT/_shared/pkg-detect.sh"
. "$ROOT/_shared/parallel.sh"
. "$ROOT/_shared/file-error.sh"
. "$ROOT/_shared/registry.sh"
. "$ROOT/_shared/doctor.sh"

VERB=""; ONLY_ID=""; PARALLEL=1; JSON_OUT=0; ONLY_DRIFT=0
DB_REST=(); SERVICES_REST=(); STARTUP_MGR_REST=(); SCHEDULE_MGR_REST=(); MACRO_MGR_REST=(); STORAGE_MGR_REST=(); CLUSTER_MGR_REST=()
RUN_ONE_ID=""; RUN_ONE_VERB=""; RUN_ONE_REST=()
PYTHON_BIN=""
if python3 -V >/dev/null 2>&1; then
  PYTHON_BIN="python3"
elif python -V >/dev/null 2>&1; then
  PYTHON_BIN="python"
fi

if [ "${1:-}" = "/run" ] || [ "${1:-}" = "run" ] || [ "${1:-}" = "\run" ]; then
  shift
fi

while [ $# -gt 0 ]; do
  case "$1" in
    install|update|check|repair|uninstall|health|repair-all) VERB="$1"; shift ;;
    --list)        VERB="list"; shift ;;
    -I)            ONLY_ID="$2"; shift 2 ;;
    --parallel)    PARALLEL="$2"; shift 2 ;;
    --json)        JSON_OUT=1; shift ;;
    --only-drift)  ONLY_DRIFT=1; shift ;;
    -h|--help)     VERB="help"; shift ;;
    -V|-Version|--version|-version|version)
        # Print toolkit version (from scripts/version.json or version.json) and exit.
        ver="unknown"
        for vf in "$ROOT/../scripts/version.json" "$ROOT/../version.json"; do
          if [ -f "$vf" ]; then
            v=$(sed -n 's/.*"version"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' "$vf" | head -n1)
            if [ -n "$v" ]; then ver="$v"; break; fi
          fi
        done
        sha="no-git"
        if command -v git >/dev/null 2>&1; then
          sha=$(cd "$ROOT/.." 2>/dev/null && git rev-parse --short HEAD 2>/dev/null || echo "no-git")
          [ -z "$sha" ] && sha="no-git"
        fi
        printf '\n  scripts-fixer v%s  (%s)\n  https://github.com/karim-california/scripts-fixer-v20\n\n' "$ver" "$sha"
        exit 0
        ;;
    # ---- top-level shortcuts for machine identity & IP inspection ----
    # ./run.sh machine [ls|show|set|revert|ip] [--json]
    # ./run.sh alias [args...]
    # ./run.sh ip [--json]
    os)
        if [ -z "${2:-}" ] || [ "${2:-}" = "help" ] || [ "${2:-}" = "--help" ] || [ "${2:-}" = "-h" ]; then
            VERB="os-help"; shift; break
        fi
        if [ "${2:-}" = "clear-terminal" ] || [ "${2:-}" = "terminal-clear" ]; then
            VERB="clear-terminal-passthrough"; shift 2; CLRTERM_REST=("$@"); break
        fi
        if [ "${2:-}" = "terminal" ] && { [ "${3:-}" = "clear" ] || [ "${3:-}" = "clean" ]; }; then
            VERB="clear-terminal-passthrough"; shift 3; CLRTERM_REST=("$@"); break
        fi
        if [ "${2:-}" = "clear" ] && { [ "${3:-}" = "terminal" ] || [ "${3:-}" = "term" ]; }; then
            VERB="clear-terminal-passthrough"; shift 3; CLRTERM_REST=("$@"); break
        fi
        if [ "${2:-}" = "machine" ] || [ "${2:-}" = "alias" ] || [ "${2:-}" = "info" ]; then
            VERB="machine-passthrough"; shift 2; MACHINE_REST=("$@"); break
        fi
        if [ "${2:-}" = "ip" ]; then
            VERB="machine-passthrough"; shift 2; MACHINE_REST=("ip" "$@"); break
        fi
        if [ "${2:-}" = "clean" ] || [ "${2:-}" = "clear" ]; then
            VERB="osclean-passthrough"; OSCLEAN_SUB="run"; shift 2; OSCLEAN_REST=("$@"); break
        fi
        VERB="machine-passthrough"; shift; MACHINE_REST=("$@"); break ;;
    clear-terminal|clean-terminal|terminal-clear|terminal-clean|clearterminal|cleanterminal)
        VERB="clear-terminal-passthrough"; shift; CLRTERM_REST=("$@"); break ;;
    terminal|term)
        if [ "${2:-}" = "clear" ] || [ "${2:-}" = "clean" ] || [ "${2:-}" = "reset" ] || [ "${2:-}" = "wipe" ]; then
            VERB="clear-terminal-passthrough"; shift 2; CLRTERM_REST=("$@"); break
        fi
        ;;
    machine|machine-info|machine-alias|alias)
        VERB="machine-passthrough"; shift; MACHINE_REST=("$@"); break ;;
    ip|my-ip|myip|ip-info|ipinfo)
        VERB="machine-passthrough"; shift; MACHINE_REST=("ip" "$@"); break ;;
    gitmap)
        VERB="gitmap-passthrough"; shift; GITMAP_REST=("$@"); break ;;
    db|database|databases)
        VERB="db-passthrough"; shift; DB_REST=("$@"); break ;;
    services|service)
        VERB="services-passthrough"; shift; SERVICES_REST=("$@"); break ;;
    startup)
        VERB="startup-manager-passthrough"; shift; STARTUP_MGR_REST=("$@"); break ;;
    schedule|cron|crontab)
        VERB="schedule-manager-passthrough"; shift; SCHEDULE_MGR_REST=("$@"); break ;;
    macro)
        VERB="macro-manager-passthrough"; shift; MACRO_MGR_REST=("$@"); break ;;
    storage)
        VERB="storage-manager-passthrough"; shift; STORAGE_MGR_REST=("$@"); break ;;
    cluster|k8s-cluster|node-cmd)
        VERB="cluster-manager-passthrough"; shift; CLUSTER_MGR_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 64 (cross-OS startup-add) ----
    startup-list|startup-ls)
        VERB="startup-passthrough"; STARTUP_SUB="list"; shift ;;
    startup-remove|startup-rm|startup-del)
        VERB="startup-passthrough"; STARTUP_SUB="remove"; shift; STARTUP_REST=("$@"); break ;;
    startup-add|startup-app)
        VERB="startup-passthrough"; STARTUP_SUB="app";    shift; STARTUP_REST=("$@"); break ;;
    startup-env)
        VERB="startup-passthrough"; STARTUP_SUB="env";    shift; STARTUP_REST=("$@"); break ;;
    startup-prune|startup-purge)
        VERB="startup-passthrough"; STARTUP_SUB="prune";  shift; STARTUP_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 65 (cross-OS os-clean) ----
    dev-cleanup|clean-dev|devcleanup|cleandev|dev-clean|devtool|devtools|dev-tool|dev-tools|devtools-cache|dev-tools-cache|devtool-cache|dev-tool-cache|clear-dev|clear-devtools|clear-dev-tools|clear-dev-tools-cache|clear-devtools-cache|clear-devtool|clear-dev-tool|clean-devtools|clean-dev-tools|clean-dev-tools-cache|clean-devtools-cache|devtools-cache-clear|dev-tools-cache-clear)
        if [[ "${2:-}" =~ ^(clear|clean|cleanup|reset|purge)$ ]]; then
            shift
        fi
        VERB="osclean-passthrough"; OSCLEAN_SUB="run"; shift; OSCLEAN_REST=("--only" "pkg-npm,pkg-pnpm,pkg-bun,pkg-yarn,pkg-pip,pkg-go,pkg-cargo" "$@"); break ;;
    os-clean|clean|clear)
        if [[ "${2:-}" =~ ^(help|-h|--help)$ ]]; then
            cleaner_script="$ROOT/../03-ai-scripts/44-work-and-system-cache-cleaner.py"
            if [ -n "$PYTHON_BIN" ] && [ -f "$cleaner_script" ]; then
                "$PYTHON_BIN" "$cleaner_script" --help
                exit 0
            else
                cat << 'EOF'

  Multi-Layer Cleaner Usage:
    ./run.sh clean                         Run interactive cache cleaner
    ./run.sh clean --dry-run               Preview files to be removed
    ./run.sh clean -y                      Auto-confirm cache cleanup
    ./run.sh clean --only <categories>     Clean specific categories (e.g. go-cache, temp-dirs)

EOF
                exit 0
            fi
        fi
        if [[ "${2:-}" =~ ^(dev|devs|developer|devtool|devtools|dev-tool|dev-tools|devtools-cache|dev-tools-cache|devtool-cache|dev-tool-cache|dev-clean|clean-dev)$ ]]; then
            shift 2
            if [[ "${1:-}" =~ ^(clear|clean|cleanup|reset|purge)$ ]]; then
                shift
            fi
            VERB="osclean-passthrough"; OSCLEAN_SUB="run"; OSCLEAN_REST=("--only" "pkg-npm,pkg-pnpm,pkg-bun,pkg-yarn,pkg-pip,pkg-go,pkg-cargo" "$@"); break
        fi
        if [[ "$2" =~ ^(terminal|term|console|history)$ ]]; then
            VERB="clear-terminal-passthrough"; shift 2; CLRTERM_REST=("$@"); break
        fi
        VERB="osclean-passthrough"; OSCLEAN_SUB="run";              shift; OSCLEAN_REST=("$@"); break ;;
    os-clean-list|clean-list|clean-categories)
        VERB="osclean-passthrough"; OSCLEAN_SUB="list-categories";  shift; OSCLEAN_REST=("$@"); break ;;
    os-clean-help|clean-help)
        VERB="osclean-passthrough"; OSCLEAN_SUB="help";             shift; OSCLEAN_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 66 (macOS VS Code menu cleanup) ----
    vscode-mac-clean|vscode-clean-mac|menu-clean-mac)
        VERB="vscmac-passthrough"; VSCMAC_SUB="run";  shift; VSCMAC_REST=("$@"); break ;;
    vscode-mac-clean-list|menu-clean-mac-list)
        VERB="vscmac-passthrough"; VSCMAC_SUB="list"; shift; VSCMAC_REST=("$@"); break ;;
    vscode-mac-clean-help|menu-clean-mac-help)
        VERB="vscmac-passthrough"; VSCMAC_SUB="help"; shift; VSCMAC_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 67 (Linux VS Code cleanup) ----
    vscode-clean-linux|vscode-linux-clean|vscode-uninstall-linux)
        VERB="vsclin-passthrough"; VSCLIN_SUB="run";    shift; VSCLIN_REST=("$@"); break ;;
    vscode-clean-linux-detect|vscode-linux-clean-detect)
        VERB="vsclin-passthrough"; VSCLIN_SUB="detect"; shift; VSCLIN_REST=("$@"); break ;;
    vscode-clean-linux-resolve|vscode-linux-clean-resolve|vscode-resolve-linux|vscode-linux-resolve)
        VERB="vsclin-passthrough"; VSCLIN_SUB="resolve"; shift; VSCLIN_REST=("$@"); break ;;
    vscode-clean-linux-list|vscode-linux-clean-list)
        VERB="vsclin-passthrough"; VSCLIN_SUB="list";   shift; VSCLIN_REST=("$@"); break ;;
    vscode-clean-linux-help|vscode-linux-clean-help)
        VERB="vsclin-passthrough"; VSCLIN_SUB="help";   shift; VSCLIN_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 70 (Ubuntu WordPress installer) ----
    # `./run.sh install wordpress [args...]`  -> full stack install
    # `./run.sh install wp [args...]`         -> alias of 'wordpress'
    # `./run.sh install wp-only [args...]`    -> only the WordPress component
    # `./run.sh wp [args...]` / `./run.sh wordpress [args...]` -> shortcut without 'install'
    wp|wordpress)
        VERB="wp-passthrough"; WP_SUB="install"; WP_COMP=""; shift; WP_REST=("$@"); break ;;
    wp-only)
        VERB="wp-passthrough"; WP_SUB="install"; WP_COMP="wp-only"; shift; WP_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 76 (Nginx & Virtual Host Domain Manager) ----
    # ./run.sh nginx install
    # ./run.sh nginx help
    # ./run.sh nginx add <domain> [--type static|php|proxy] [--port 80] [--root path]
    # ./run.sh nginx rm <domain> [--purge]
    # ./run.sh nginx list
    # ./run.sh nginx ini [--sync]
    # ./run.sh nginx showcase
    nginx|nginx-manager|vhost|vhosts)
        VERB="nginx-passthrough"; shift; NGINX_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 68 (group creation) ----
    # Two separate shell scripts in 68-user-mgmt/ that the root orchestrator
    # exposes directly so users don't need to remember the folder path:
    #   ./run.sh add-group <name> [--gid N] [--system] [--dry-run]
    #   ./run.sh add-groups-from-json <file.json> [--dry-run]
    # Aliases provided for natural ordering:  group-add / groups-from-json.
    add-group|group-add)
        VERB="grp-passthrough"; GRP_SUB="cli";  shift; GRP_REST=("$@"); break ;;
    add-groups-from-json|groups-from-json|add-group-from-json|group-from-json)
        VERB="grp-passthrough"; GRP_SUB="json"; shift; GRP_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 68 (user creation) ----
    # Mirrors the add-group shortcuts above. The CLI form takes the same
    # flags as 68-user-mgmt/add-user.sh (incl. --ssh-key / --ssh-key-file
    # which can be repeated). The JSON form auto-detects single object,
    # array, or { "users": [...] } shapes and supports per-record
    # sshKeys (array of inline pubkeys) + sshKeyFiles (array of paths).
    add-user|user-add)
        VERB="usr-passthrough"; USR_SUB="cli";  shift; USR_REST=("$@"); break ;;
    add-users-from-json|users-from-json|add-user-from-json|user-from-json)
        VERB="usr-passthrough"; USR_SUB="json"; shift; USR_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 68 (edit / remove user) ----
    # Mirrors add-user shortcuts above. CLI form forwards to edit-user.sh
    # / remove-user.sh; JSON form forwards to the *-from-json.sh loaders
    # which now share helpers/_schema.sh for strict validation.
    edit-user|user-edit|modify-user|edituser)
        VERB="usr-passthrough"; USR_SUB="edit-cli";   shift; USR_REST=("$@"); break ;;
    edit-users-from-json|edit-user-from-json|modify-user-from-json|edit-user-json|modify-user-json)
        VERB="usr-passthrough"; USR_SUB="edit-json";  shift; USR_REST=("$@"); break ;;
    remove-user|user-remove|delete-user|deluser|removeuser)
        VERB="usr-passthrough"; USR_SUB="remove-cli"; shift; USR_REST=("$@"); break ;;
    remove-users-from-json|remove-user-from-json|delete-user-from-json|remove-user-json|delete-user-json)
        VERB="usr-passthrough"; USR_SUB="remove-json"; shift; USR_REST=("$@"); break ;;
    # ---- top-level shortcut: one-page cheat-sheet for the DIRECT CLI ----
    # surface of script 68 (no JSON required). Read-only, no side effects.
    #   ./run.sh useradm-help        -> users + groups + examples
    #   ./run.sh user-help           -> users only
    #   ./run.sh group-help          -> groups only
    useradm-help|usermgmt-help)
        VERB="useradm-help"; USERADM_SUB="all";   shift; break ;;
    user-help|users-help)
        VERB="useradm-help"; USERADM_SUB="user";  shift; break ;;
    group-help|groups-help)
        VERB="useradm-help"; USERADM_SUB="group"; shift; break ;;
    # ---- top-level shortcut: parse-only orchestrator (script 68) ----
    # Takes a unified spec (--spec FILE), separate JSONs (--groups-json /
    # --users-json), or inline --group / --user entries -- in any
    # combination -- and runs all four leaves in the correct order
    # (groups first) with a single shared summary.
    useradm-bootstrap|usermgmt-bootstrap|user-bootstrap)
        VERB="useradm-bootstrap"; shift; USERADM_BOOT_REST=("$@"); break ;;
    # ---- top-level shortcut: read-only verifier (script 68) ----
    # Pass/fail audit of current user + group state. Same input shapes as
    # the orchestrator (--spec / --groups-json / --users-json / --group / --user).
    useradm-verify|usermgmt-verify|user-verify|verify-users)
        VERB="useradm-verify"; shift; USERADM_VRF_REST=("$@"); break ;;
    # ---- top-level shortcut: E2E test matrix for scripts 65/66/67 ----
    # Runs every per-folder smoke test on the current OS, then drives
    # each script through a sandbox-mode dry-run, then asserts the OS
    # guard fires on the wrong OS, then asserts the root-requirement
    # contract. Pure read-only on the host -- everything happens under
    # mktemp sandboxes.
    e2e-matrix|e2e|test-matrix)
        VERB="e2e-matrix"; shift; break ;;
    # ---- top-level shortcuts to default-apps (browser + mail client) ----
    # Mirrors the Windows side `./run.ps1 os browser <name>` /
    # `./run.ps1 os email <name>`. On Linux uses xdg-settings + xdg-mime,
    # on macOS prefers `duti` and falls back to opening System Settings.
    browser|default-browser|set-browser|web-browser)
        VERB="defapp-passthrough"; DEFAPP_KIND="browser"; shift; DEFAPP_REST=("$@"); break ;;
    email|mail|default-email|default-mail|set-email|mail-client)
        VERB="defapp-passthrough"; DEFAPP_KIND="email"; shift; DEFAPP_REST=("$@"); break ;;
    # ---- top-level shortcut: fast-download (aria2c-first) ---------------
    # ./run.sh download <url> [<dir>] [-s|--splits N] [-p|--piece-size SIZE]
    # ./run.sh url      <url> [<dir>] [-s N] [-p SIZE]   (alias)
    # Defaults: splits=16, piece=1M, dir=$PWD.
    download|url|fast-download|fastdownload)
        VERB="fast-download"; shift; FD_REST=("$@"); break ;;
    # ---- top-level shortcut: model download (script 43) -----------------
    # ./run.sh models list                    print catalog
    # ./run.sh models <id> [<id> ...]         download by id(s)
    # ./run.sh models <id> ... -d /path       custom output dir
    models|model)
        VERB="models"; shift; MODELS_REST=("$@"); break ;;
    # ---- top-level shortcut: chrome fix-ai (Linux/macOS port of script 58 helper) -
    # ./run.sh chrome-fix-ai [--browser chrome|chromium|brave|all]
    #                        [--dry-run] [--verify] [--restore] [--yes]
    chrome-fix-ai|fix-ai|chrome-ai|disable-chrome-ai)
        VERB="chrome-fix-ai"; shift; CFA_REST=("$@"); break ;;
    # ---- top-level shortcut: chrome profile copy/export/import/list ------
    # Linux/macOS port of scripts/58-install-chrome/helpers/profile-copy.ps1
    # ./run.sh chrome-profile-copy <from> [to] <to> [--browser ...] [--dry-run]
    # ./run.sh chrome-profile-export <name> [<outdir>] [--json|--csv]
    # ./run.sh chrome-profile-import <jsonPath> to <name>
    # ./run.sh chrome-profile-list [--browser chrome|chromium|brave]
    chrome-profile-copy|chrome-profile-clone)
        VERB="chrome-profile"; CPC_SUB="copy";   shift; CPC_REST=("$@"); break ;;
    chrome-profile-export|chrome-profile-to-json|chrome-profile-to-csv)
        VERB="chrome-profile"; CPC_SUB="export"; shift; CPC_REST=("$@"); break ;;
    chrome-profile-import|chrome-profile-restore)
        VERB="chrome-profile"; CPC_SUB="import"; shift; CPC_REST=("$@"); break ;;
    chrome-profile-list|chrome-profiles)
        VERB="chrome-profile"; CPC_SUB="list";   shift; CPC_REST=("$@"); break ;;
    # ---- top-level shortcut: SHA256-pinned remote installers ------------
    # ./run.sh install coding-guidelines       (alias: clean-code, cg, cc, code-guide)
    # Streams the upstream install.sh from gitub via curl, verifies the
    # pinned sha256 BEFORE execution, then runs it through bash.
    coding-guidelines|clean-code|cg|cc|code-guide)
        VERB="remote-install"; REMOTE_KEY="coding-guidelines"; shift; break ;;
    # ---- top-level: reset state (.logs / .resolved / .installed) -------
    # Wipes per-run state from the repo root so the next run starts fresh.
    reset|fresh|fresh-start|wipe-state|clear-state)
        VERB="reset"; shift; RESET_REST=("$@"); break ;;
    # ---- top-level shortcuts to script 69 (Antigravity IDE & agy CLI) ----
    agy|antigravity)
        VERB="agy-passthrough"; shift; AGY_REST=("$@"); break ;;
    clean-agy|clear-agy|agy-clean|agy-clear)
        VERB="agy-passthrough"; shift; AGY_REST=("clean" "$@"); break ;;
    # ---- top-level shortcuts for VMware, Codex, Claude ----
    vmware)
        VERB="os-tool-passthrough"; OS_TOOL="vmware"; shift; OS_TOOL_REST=("$@"); break ;;
    codex|codex-ui)
        VERB="os-tool-passthrough"; OS_TOOL="codex"; shift; OS_TOOL_REST=("$@"); break ;;
    claude|claude-code|claude-ui)
        VERB="os-tool-passthrough"; OS_TOOL="claude-code"; shift; OS_TOOL_REST=("$@"); break ;;
    # ---- top-level shortcuts for WhatsApp (script 49) ----
    whatsapp|wa)
        [ -n "$VERB" ] && RUN_ONE_VERB="$VERB"
        VERB="run-one-passthrough"; RUN_ONE_ID="49"; shift; RUN_ONE_REST=("$@"); break ;;
    *)
        # `./run.sh install wordpress [args]` lands here AFTER install was consumed.
        # Re-route it through the wp passthrough so the user-friendly form works.
        if [ "$VERB" = "install" ] && { [ "$1" = "wordpress" ] || [ "$1" = "wp" ] || [ "$1" = "wp-only" ]; }; then
            comp=""
            [ "$1" = "wp-only" ] && comp="wp-only"
            VERB="wp-passthrough"; WP_SUB="install"; WP_COMP="$comp"; shift; WP_REST=("$@"); break
        fi
        if [ "$VERB" = "uninstall" ] && { [ "$1" = "wordpress" ] || [ "$1" = "wp" ] || [ "$1" = "wp-only" ]; }; then
            comp=""
            [ "$1" = "wp-only" ] && comp="wp-only"
            VERB="wp-passthrough"; WP_SUB="uninstall"; WP_COMP="$comp"; shift; WP_REST=("$@"); break
        fi
        if [ "$VERB" = "install" ] && { [ "$1" = "nginx" ] || [ "$1" = "nginx-server" ]; }; then
            VERB="nginx-passthrough"; shift; NGINX_REST=("install" "$@"); break
        fi
        if [ "$VERB" = "uninstall" ] && { [ "$1" = "nginx" ] || [ "$1" = "nginx-server" ]; }; then
            VERB="nginx-passthrough"; shift; NGINX_REST=("uninstall" "$@"); break
        fi
        if [ "$VERB" = "install" ] && { [ "$1" = "agy" ] || [ "$1" = "antigravity" ]; }; then
            VERB="agy-passthrough"; shift; AGY_REST=("install" "$@"); break
        fi
        if [ "$VERB" = "update" ] && { [ "$1" = "agy" ] || [ "$1" = "antigravity" ]; }; then
            VERB="agy-passthrough"; shift; AGY_REST=("update" "$@"); break
        fi
        if [ "$VERB" = "uninstall" ] && { [ "$1" = "agy" ] || [ "$1" = "antigravity" ]; }; then
            VERB="agy-passthrough"; shift; AGY_REST=("uninstall" "$@"); break
        fi
        if [ "$VERB" = "install" ] || [ "$VERB" = "update" ] || [ "$VERB" = "check" ] || [ "$VERB" = "repair" ] || [ "$VERB" = "uninstall" ]; then
            if [ "$1" = "whatsapp" ] || [ "$1" = "wa" ]; then
                RUN_ONE_VERB="$VERB"
                VERB="run-one-passthrough"; RUN_ONE_ID="49"; shift; RUN_ONE_REST=("$@"); break
            fi
            if [ "$1" = "vmware" ]; then
                VERB="os-tool-passthrough"; OS_TOOL="vmware"; shift; OS_TOOL_REST=("$@"); break
            fi
            if [ "$1" = "codex" ] || [ "$1" = "codex-ui" ]; then
                VERB="os-tool-passthrough"; OS_TOOL="codex"; shift; OS_TOOL_REST=("$@"); break
            fi
            if [ "$1" = "claude" ] || [ "$1" = "claude-code" ] || [ "$1" = "claude-ui" ]; then
                VERB="os-tool-passthrough"; OS_TOOL="claude-code"; shift; OS_TOOL_REST=("$@"); break
            fi
        fi
        log_warn "Unknown arg: $1"; shift ;;
  esac
done

show_os_help() {
  cat <<EOF

  OS Subcommands
  ==============

  Usage: ./run.sh os <action> [args]

  Subcommands:
    clean [--only <cats>] [--dry-run] [--yes]   Clean OS and package caches
    dev-cleanup [--dry-run] [--yes]             Clean developer tool caches (npm, go, pip, cargo)
    machine [ls|set|revert]                     Inspect or set machine alias and name
    ip [--json]                                 Display local and public IP addresses
    clear-terminal                              Wipe terminal screen and clear scrollback history
    help                                        Show this OS help screen

  Aliases:
    ./run.sh clean-dev                          Alias for os dev-cleanup
    ./run.sh machine                            Alias for os machine
    ./run.sh ip                                 Alias for os ip
    ./run.sh clear-terminal                     Alias for os clear-terminal

EOF
}

show_gitmap_help() {
  cat <<EOF

  GitMap CLI -- Developer Companion & Fast Scanner
  ========================================================
  Author: MD ALIM UL KARIM  |  Sponsor: RISEUP ASIA LLC
  Usage: ./run.sh gitmap <command> [args]

  Primary Commands:
    status | doctor             Health check, git hygiene, and split-db integrity
    scan                        Discover and index local Git repositories
    pull | sync                 Parallel fetch and sync repositories across disks
    cd <alias|path>             Jump directly to repository root directory
    repo list                   List registered repositories and active branches
    group list                  List logical repository grouping namespaces

  Automation (AUM) & Search:
    aum search | grep           Fast parallel symbol and regex search across repos
    aum guard                   Pre-commit verification and secret leak auditing
    aum sequence                Re-sequence numeric prefixes and normalize filenames
    search <symbol>             Instant SQLite indexed symbol search
    ff <pattern>                Fast file locator (ff, ffa, ffs, ffe)

  Pipeline, AGY & Fleet:
    pipeline status             Query CI/CD status and runner pipeline health
    pipeline errors             Extract and summarize bounded CI failure logs
    agy running-prompts         Inspect active Antigravity background tasks
    agy sug | clear 10          Smart prompt suggestions or prune conversations
    ssh list                    List discovered SSH hosts and credential profiles
    cluster list                Show status of connected multi-node workers
    storage list                Report disk consumption and cleanable caches
    completion install          Install PowerShell/Bash shell auto-completion

EOF
}

show_help() {
  cat <<EOF
Linux Installer Toolkit (v0.129.0)

Per-script verbs:
  install              Install
  check                Verify install state
  repair               Re-run install for a single id
  uninstall            Remove

System-wide verbs:
  --list               List all registered scripts
  health               Doctor: report ok | drift | broken | uninstalled per id
                         --json   emit machine-readable JSON
  repair-all           Run install for every id whose health != ok
                         --only-drift   only repair ids in drift state
  reset                Wipe .logs/ .resolved/ .installed/ from repo root for a fresh start
                         --dry-run      preview only, do not delete
                         --yes / -y     skip confirmation prompt
                         --keep-logs    keep .logs/ (drop only .resolved + .installed)
                         --keep-resolved / --keep-installed   keep that folder

Fast download (aria2c-first, defaults splits=16, piece=1M):
  download <url> [<dir>] [-s|--splits N] [-p|--piece-size SIZE]
  url      <url> [<dir>] [-s N] [-p SIZE]   (alias)
                                Auto-installs aria2c if missing; falls back
                                to curl/wget. Used by all model pulls.

Model download (script 43 llama.cpp model-pull):
  models list                    Print full catalog (id, family, params, size,
                                 RAM required, ratings cod/rea/spd/ovr, name)
                                 Followed by a syntax + filter examples footer.
  models <id> [<id> ...]         Download one or more models by exact id
       --dir <path>              Output directory (default: ~/models/gguf, alias -d)
  model  ...                     Alias of 'models'

  Filters (compose with 'list' to preview, with --all to download):
       --family <pat>            Match family/displayName/id substring (case-insensitive)
       --max-ram <gb> | --min-ram <gb>     Filter by ramRequiredGB
       --max-size <gb> | --min-size <gb>   Filter by fileSizeGB
       --coding | --reasoning | --writing | --voice | --multilingual | --chat
                                 Keep models flagged with that capability
       --exclude <pat>           Drop ids/family/displayName matching (repeatable)
       --all                     Download every model that survives the filters
       --dry-run                 Show what would be downloaded; do not fetch

Examples:
  ./run.sh models list                                        # full catalog + footer
  ./run.sh models qwen2.5-coder-3b                            # one model
  ./run.sh models qwen2.5-coder-3b nemotron-8b-opus-distill --dir /mnt/ai
  ./run.sh models list --family qwen3.7                       # preview Qwen 3.7 family
  ./run.sh models --family qwen3.7 --max-ram 16 --all         # bulk: Qwen 3.7 fitting 16 GB
  ./run.sh models --family qwen3.7 --max-ram 16 --exclude 32b --all
  ./run.sh models --coding --max-size 8 --all --dry-run       # preview coding picks
  ./run.sh models --reasoning --min-ram 8 --max-ram 32 --all  # reasoning band
  Ratings legend: 9-10 exceptional | 7-8 strong | 5-6 competent | <5 weak

Remote installers (SHA256-pinned, mirror of Windows remote.<key>):
  install coding-guidelines    Coding Guidelines v24 -- karim-california/coding-guidelines-v24
  install clean-code           Same as 'install coding-guidelines'
  install cg | cc | code-guide Aliases of 'install coding-guidelines'
                                 Body is downloaded, sha256-verified BEFORE
                                 execution; mismatched bodies are quarantined
                                 in scripts-linux/_shared/remote-installers/.quarantine/
                                 (CODE RED). Pin lives in
                                 scripts-linux/_shared/remote-installers/coding-guidelines.json.

Cross-OS startup management (script 64 shortcuts):
  startup-list                 List startup entries created by this toolkit
  startup-remove <name> [...]  Remove a tool-created entry (alias: startup-rm)
      --method M               Limit to one method (autostart|systemd-user|
                               shell-rc-app|launchagent|login-item|shell-rc-env)
      --all                    Remove from every method that holds it
  startup-add <path> [...]     Register an app to run at login
  startup-env  KEY=VALUE       Persist an env var
  startup-prune                Idempotent sweep: remove ALL tool-tagged entries
      --dry-run                Preview only, no changes
      --yes                    Skip the interactive confirmation prompt

Cross-OS machine identity & network inspection (GitMap parity):
  machine [ls|show] [--json]   Display machine IP, alias, OS hostname, and specs
  machine set <name>           Set custom machine alias/name with rollback
  machine revert               Restore previous machine alias and name
  ip [--json]                  Display active network adapters and IP addresses

Cross-OS terminal history & suggestion cleaner (GitMap parity):
  clear-terminal               Wipe terminal history and suggestions (Bash, Zsh, Sh, PWSH)
  clear terminal               Alias of 'clear-terminal'
      --dry-run                Preview files and targets without deleting
      --reseed-only            Only reseed GitMap suggestions without wiping
      --no-reseed              Wipe history but skip GitMap suggestions reseeding
      --json                   Emit machine-readable JSON summary

Cross-OS developer tools cleanup (clean-dev / dev-cleanup):
  clean-dev                    Sweep dev caches (npm, pnpm, bun, yarn, pip, go, cargo)
      --dry-run                Preview only, no deletions
      --yes                    Skip interactive confirmation prompt
      Aliases: dev-cleanup, cleandev, devcleanup, dev-clean

Cross-OS system cleanup (script 65 shortcuts):
  os-clean                     Sweep temp/caches/trash/pkg-caches/logs (apply mode)
      --dry-run                Preview only, no deletions
      --only A,B,C             Limit to comma-separated category ids
      --exclude A,B,C          Skip these categories
      --yes                    Pre-approve destructive (trash, logs-system)
      --json                   Emit machine-readable summary on stdout
  os-clean-list                Print all defined cleanup categories

Default-app management (cross-OS: Linux uses xdg-settings/xdg-mime, macOS uses duti):
  browser <name> [--list] [--dry-run]   Set default web browser
                                          Names: chrome | firefox | edge | brave |
                                                 opera | vivaldi | librewolf |
                                                 chromium | safari (mac only)
  email <name> [--list] [--dry-run]     Set default mail (mailto:) client
                                          Names: thunderbird | evolution | geary |
                                                 kmail | mailspring | claws | mutt |
                                                 apple-mail | outlook-mac |
                                                 spark | airmail (mac only)
      --list                              Print catalog of available names + exit
      --dry-run                           Detect + plan only; no changes applied
      Linux requires xdg-utils; macOS recommends `brew install duti` for
      non-interactive setting (otherwise opens System Settings as fallback).

Chrome on-device AI disabler (Linux/macOS port of script 58 fix-ai helper):
  chrome-fix-ai [--browser chrome|chromium|brave|all]
                [--dry-run] [--verify] [--restore] [--yes]
                Disable Gemini Nano / Optimization-Guide On-Device Model
                across 3 layers: system managed-policy JSON (root only),
                per-user Local State JSON patch (preserves other flags),
                and on-disk model cache sweep with bytes-freed report.
                Aliases: fix-ai | chrome-ai | disable-chrome-ai

Chrome profile copy / export / import (Linux/macOS port of script 58 helper):
  chrome-profile-list [--browser chrome|chromium|brave]
                Print discovered profiles (dir + display name).
  chrome-profile-copy <from> [to] <to> [--browser ...] [--dry-run] [--yes]
                      [--force] [--with-logins] [--with-site-data]
                Clone a profile into a brand-new OFFLINE profile
                (bookmarks, extensions, preferences, themes; sync stripped).
  chrome-profile-export <name> [<outdir>] [--json] [--csv]
                Export bookmarks + extension list + preferences snapshot.
                Default outdir: ./chrome-profiles/<name>/ ; default both formats.
                Aliases: chrome-profile-to-json | chrome-profile-to-csv
  chrome-profile-import <jsonPath> to <name> [--with-flags] [--yes]
                Recreate an OFFLINE profile from an exported JSON snapshot.
                Aliases: chrome-profile-restore
  Close Chrome first (or pass --force). Spec:
  02-spec/58-install-chrome/profile-copy.md ; details:
  scripts-linux/chrome-profile-copy/readme.md

Nginx Web Server & Virtual Host Domain Manager (script 76):
  ./run.sh nginx install               Install Nginx via apt / pacman / dnf / brew
  ./run.sh nginx help                  Display domain manager CLI help
  ./run.sh nginx add <domain> [flags]  Register vhost, compile conf, sync SQLite & INI
  ./run.sh nginx rm <domain> [--purge] Remove vhost, unlink conf, sync SQLite & INI
  ./run.sh nginx list                  List all virtual hosts registered in SQLite DB
  ./run.sh nginx ini [--sync]          View declarative INI or run two-way sync
  ./run.sh nginx showcase              5-phase showcase of SQLite, INI, and vhost sync

macOS VS Code menu cleanup (script 66 shortcuts; macOS only):
  vscode-mac-clean             Remove Finder Services workflows, LaunchAgents/
                               Daemons, Login Items, code/code-insiders shims,
                               and vscode:// LaunchServices handlers.
      --dry-run                Preview every targeted path/label/handler
      --scope user|system      Default 'auto': system if root, else user
      --only A,B,C             Limit to comma-separated category ids
      --edition stable|insiders Limit to one VS Code edition
  vscode-mac-clean-list        Print all defined cleanup categories

Linux VS Code uninstaller (script 67 shortcuts; Linux only):
  vscode-clean-linux           Detect install method (apt|snap|deb|tarball|
                               binary|user-config) and remove ONLY the matching
                               packages, files, and configuration.
      --dry-run                Preview every targeted package/path
      --scope user|system      Default 'auto': system if root, else user
      --only A,B,C             Limit to comma-separated method ids
      --skip-detect            Run --only methods without re-probing
  vscode-clean-linux-detect    Detect-only: print which install methods are
                               present, no changes
  vscode-resolve-linux         Detect-only, print SINGLE classification line:
                                 method=<apt|snap|deb|tarball|binary|user-config|none>
                                 edition=<stable|insiders|both>  detail='...'
                               Exit codes: 0=single method, 1=multiple, 2=none.
  vscode-clean-linux-list      Print catalog of methods + probes + steps

Ubuntu WordPress installer (script 70 shortcuts; Ubuntu/Debian only):
  install wordpress            Install full LEMP stack + latest WordPress
      -i, --interactive        Prompt for port / data dir / PHP version /
                               install path / DB name / user / password
      --db mysql|mariadb       Pick DB engine (default: mysql)
      --php 8.1|8.2|8.3|latest Pin PHP version (default: latest)
      --port <n>               MySQL port (default: 3306)
      --datadir <path>         MySQL data directory (default: /var/lib/mysql)
      --path <path>            WordPress install path (default: /var/www/wordpress)
      --site-port <n>          nginx HTTP port (default: 80)
  install wp                   Alias of 'install wordpress'
  install wp-only              Only the WordPress component (assumes prereqs)
  uninstall wordpress          Remove WordPress + nginx vhost (keeps PHP / MySQL)

Group management (script 68 shortcuts; Linux + macOS):
  add-group <name> [opts]      Create one local group via direct CLI args
      --gid N                  Pin numeric GID (auto-assigned if omitted)
      --system                 System group (Linux only; ignored on macOS)
      --dry-run                Print what would happen, change nothing
      Aliases: group-add
  add-groups-from-json <file>  Bulk-create groups from a JSON file. Accepts:
                                 single object  : { "name": "devs", "gid": 2000 }
                                 array          : [ { ... }, { ... } ]
                                 wrapped object : { "groups": [ ... ] }
      --dry-run                Preview every record, change nothing
      Aliases: groups-from-json, add-group-from-json

User management (script 68 shortcuts; Linux + macOS):
  add-user <name> [opts]       Create one local user via direct CLI args
      --password PW            Plain-text password (logged masked only)
      --password-file FILE     Read password from a 0600 file
      --uid N                  Pin numeric UID
      --primary-group G        Primary group (created if missing on Linux)
      --groups g1,g2,...       Supplementary groups (comma-separated)
      --shell PATH             Login shell (default /bin/bash | /bin/zsh)
      --home  PATH             Home dir (default /home/<n> | /Users/<n>)
      --comment "..."          GECOS / RealName
      --sudo                   Add to sudo (Linux) / admin (macOS) group
      --system                 System account (Linux only)
      --ssh-key "<line>"       Inline OpenSSH public key. Repeatable.
      --ssh-key-file <path>    Read keys from a file (one per line, '#'
                               and blanks ignored). Repeatable.
                               Installed to <home>/.ssh/authorized_keys
                               (mode 0600, dir 0700, owner=<user>:<pgroup>).
                               Existing keys preserved, duplicates merged.
                               Key contents NEVER logged -- only fingerprints.
      --dry-run                Print what would happen, change nothing
      Aliases: user-add
  add-users-from-json <file>   Bulk-create users from a JSON file. Accepts:
                                 single object  : { "name": "alice", ... }
                                 array          : [ { ... }, { ... } ]
                                 wrapped object : { "users": [ ... ] }
                               Per-record fields: name, password, passwordFile,
                                 uid, primaryGroup, groups[], shell, home,
                                 comment, sudo, system, sshKeys[], sshKeyFiles[]
      --dry-run                Preview every record, change nothing
      Aliases: users-from-json, add-user-from-json
  edit-user <name> [opts]      Modify an existing local user (Linux + macOS)
      --rename NEW             Rename the account (applied last)
      --reset-password         Reset password (combine with --password / --ask)
      --promote / --demote     Add to / remove from sudo (Linux) / admin (macOS)
      --add-group G            Add to a supplementary group (repeatable)
      --remove-group G         Remove from a supplementary group (repeatable)
      --shell PATH             Change login shell
      --comment "..."          Update GECOS / RealName
      --enable / --disable     Unlock / lock the account (mutually exclusive)
      --dry-run                Preview, change nothing
      Aliases: user-edit, modify-user
  edit-users-from-json <file>  Bulk user edits from JSON. Same shapes as
                               add-users-from-json. Per-record fields:
                                 name (required), rename, password,
                                 passwordFile, promote, demote, addGroups[],
                                 removeGroups[], shell, comment, enable, disable
      --dry-run                Preview every record, change nothing
      Aliases: edit-user-from-json, edit-user-json, modify-user-json
  remove-user <name> [opts]    Delete a local user (idempotent)
      --purge-home             Also remove the home directory (DESTRUCTIVE)
      --remove-mail-spool      Linux only: drop /var/mail/<n>
      --yes                    Skip confirmation prompt
      --dry-run                Preview, change nothing
      Aliases: user-remove, delete-user, deluser
  remove-users-from-json <file> Bulk user removal from JSON. Same shapes as
                                add-users-from-json plus a bare-string list:
                                  [ "alice", "bob" ]
                                Per-record fields: name (required), purgeHome,
                                purgeProfile (Windows-friendly alias),
                                removeMailSpool. --yes is always added.
      --dry-run                Preview every record, change nothing
      Aliases: remove-user-from-json, remove-user-json, delete-user-json
  useradm-help                 One-page cheat-sheet for the direct-CLI flags
                               (no JSON required). Filtered variants:
                                 user-help    users only
                                 group-help   groups only
  useradm-bootstrap [opts]     Parse-only orchestrator (script 68). Runs
                               groups first, then users, in the correct
                               order with a single shared summary log.
                               Inputs (any combination):
                                 --spec FILE         unified spec
                                 --groups-json FILE  groups-only JSON
                                 --users-json  FILE  users-only JSON
                                 --group  "n:flags"  inline group (repeat)
                                 --user   "n:flags"  inline user  (repeat)
                                 --dry-run           preview, change nothing
                                 --no-verify         skip BEFORE/AFTER verify
                                 --verify-only       just AFTER-verify (no mutations)
  useradm-verify    [opts]     READ-ONLY pass/fail audit of current user +
                               group state. Same inputs as useradm-bootstrap.
                               Optional: --emit-snapshot FILE (TSV), --quiet.
  e2e-matrix                   End-to-end test matrix for scripts 65/66/67.
                               Runs per-folder smoke tests, sandboxed
                               production dry-runs, OS-guard checks (66 on
                               Linux, 67 on macOS), and root-requirement
                               contract checks. Aliases: e2e, test-matrix.

Flags:
  -I <id>              Restrict to a single script id
  --parallel <N>       Run N installs in parallel (install verb only)
EOF
}

run_one() {
  local id="$1" verb="$2"
  local folder script
  folder=$(registry_get_folder "$id")
  if [ -z "$folder" ]; then log_err "Unknown script id: $id"; return 1; fi
  script="$ROOT/$folder/run.sh"
  if [ ! -f "$script" ]; then
    log_file_error "$script" "script not yet implemented (phase pending)"
    return 0
  fi
  log_info "[$id] $verb -> $folder"
  bash "$script" "$verb"
}

verb_health() {
  local rows
  rows=$(doctor_run_all)
  local ts; ts=$(date +%Y%m%d-%H%M%S)
  local out_json="$ROOT/.summary/health-$ts.json"
  local out_md="$ROOT/.summary/health-$ts.md"
  mkdir -p "$ROOT/.summary" || log_file_error "$ROOT/.summary" "mkdir failed"

  local ok_n=0 drift_n=0 broken_n=0 uninst_n=0 miss_n=0
  while IFS=$'\t' read -r id folder state age detail; do
    case "$state" in
      ok)             ok_n=$((ok_n+1)) ;;
      drift)          drift_n=$((drift_n+1)) ;;
      broken)         broken_n=$((broken_n+1)) ;;
      uninstalled)    uninst_n=$((uninst_n+1)) ;;
      missing_script) miss_n=$((miss_n+1)) ;;
    esac
  done <<< "$rows"

  if [ "$JSON_OUT" -eq 1 ]; then
    {
      echo "{"
      echo "  \"timestamp\": \"$ts\","
      echo "  \"summary\": {\"ok\":$ok_n,\"drift\":$drift_n,\"broken\":$broken_n,\"uninstalled\":$uninst_n,\"missing_script\":$miss_n},"
      echo "  \"results\": ["
      local first=1
      while IFS=$'\t' read -r id folder state age detail; do
        [ "$first" -eq 1 ] || printf ',\n'
        first=0
        printf '    {"id":"%s","folder":"%s","state":"%s","markerAgeSeconds":%s,"detail":"%s"}' \
          "$id" "$folder" "$state" "$([ "$age" = "-" ] && echo null || echo "$age")" "$detail"
      done <<< "$rows"
      echo
      echo "  ]"
      echo "}"
    } | tee "$out_json"
    log_info "Health JSON written: $out_json"
    return 0
  fi

  # human table
  printf '\n%-4s %-32s %-13s %-10s %s\n' "ID" "FOLDER" "STATE" "AGE" "DETAIL"
  printf '%s\n' "------------------------------------------------------------------------------------------------"
  while IFS=$'\t' read -r id folder state age detail; do
    local color age_h
    age_h=$(doctor_age_human "$age")
    case "$state" in
      ok)             color="\033[32m" ;;
      drift)          color="\033[31m" ;;
      broken)         color="\033[33m" ;;
      uninstalled)    color="\033[2m"  ;;
      missing_script) color="\033[35m" ;;
      *)              color=""         ;;
    esac
    printf "${color}%-4s %-32s %-13s %-10s %s\033[0m\n" "$id" "$folder" "$state" "$age_h" "$detail"
  done <<< "$rows"
  printf '\n'
  printf 'Summary: ok=%d  drift=%d  broken=%d  uninstalled=%d  missing_script=%d\n' \
    "$ok_n" "$drift_n" "$broken_n" "$uninst_n" "$miss_n"

  # write markdown
  {
    echo "# Health Report — $ts"
    echo ""
    echo "**Summary:** ok=$ok_n  drift=$drift_n  broken=$broken_n  uninstalled=$uninst_n  missing_script=$miss_n"
    echo ""
    echo "| ID | Folder | State | Marker Age | Detail |"
    echo "|----|--------|-------|------------|--------|"
    while IFS=$'\t' read -r id folder state age detail; do
      printf "| %s | %s | %s | %s | %s |\n" "$id" "$folder" "$state" "$(doctor_age_human "$age")" "$detail"
    done <<< "$rows"
  } > "$out_md" || log_file_error "$out_md" "health markdown write failed"
  log_info "Health report written: $out_md"

  # exit non-zero if anything is in drift or missing_script (CI signal)
  [ "$drift_n" -eq 0 ] && [ "$miss_n" -eq 0 ]
}

verb_repair_all() {
  local rows
  rows=$(doctor_run_all)
  local targets=() id folder state age detail
  while IFS=$'\t' read -r id folder state age detail; do
    if [ "$ONLY_DRIFT" -eq 1 ]; then
      [ "$state" = "drift" ] && targets+=("$id")
    else
      case "$state" in drift|broken|uninstalled) targets+=("$id") ;; esac
    fi
  done <<< "$rows"

  if [ "${#targets[@]}" -eq 0 ]; then
    log_ok "Nothing to repair (all healthy)"
    return 0
  fi
  log_info "repair-all: ${#targets[@]} target(s): ${targets[*]}"
  local rc_total=0
  for id in "${targets[@]}"; do
    run_one "$id" install || { log_warn "[$id] repair-all: install failed"; rc_total=1; }
  done
  return "$rc_total"
}

case "${VERB:-help}" in
  help) show_help ;;
  chrome-fix-ai)
    CFA_SCRIPT="$ROOT/chrome-fix-ai/fix-ai.sh"
    if [ ! -f "$CFA_SCRIPT" ]; then
      log_file_error "$CFA_SCRIPT" "chrome-fix-ai script missing"
      exit 1
    fi
    bash "$CFA_SCRIPT" "${CFA_REST[@]:-}"
    exit $?
    ;;
  chrome-profile)
    CPC_SCRIPT="$ROOT/chrome-profile-copy/profile-copy.sh"
    if [ ! -f "$CPC_SCRIPT" ]; then
      log_file_error "$CPC_SCRIPT" "chrome-profile-copy script missing"
      exit 1
    fi
    bash "$CPC_SCRIPT" "${CPC_SUB:-list}" "${CPC_REST[@]:-}"
    exit $?
    ;;
  fast-download)
    # Parse: <url> [<dir>] [-s|--splits N] [-p|--piece-size SIZE]
    fd_url=""; fd_dir="$PWD"; fd_splits=16; fd_piece="1M"
    fd_pos=0
    fd_args=("${FD_REST[@]:-}")
    fd_i=0
    while [ "$fd_i" -lt "${#fd_args[@]}" ]; do
      fd_a="${fd_args[$fd_i]}"
      case "$fd_a" in
        -s|--splits)            fd_i=$((fd_i+1)); fd_splits="${fd_args[$fd_i]:-16}" ;;
        --splits=*)             fd_splits="${fd_a#*=}" ;;
        -s=*)                   fd_splits="${fd_a#*=}" ;;
        -p|--piece-size|--piece) fd_i=$((fd_i+1)); fd_piece="${fd_args[$fd_i]:-1M}" ;;
        --piece-size=*)         fd_piece="${fd_a#*=}" ;;
        --piece=*)              fd_piece="${fd_a#*=}" ;;
        -p=*)                   fd_piece="${fd_a#*=}" ;;
        -h|--help)
          echo "Usage: ./run.sh download <url> [<dir>] [-s|--splits N] [-p|--piece-size SIZE]"
          echo "Defaults: splits=16, piece=1M, dir=\$PWD"
          exit 0 ;;
        -*)
          log_warn "fast-download: unknown flag '$fd_a'" ;;
        *)
          if [ "$fd_pos" -eq 0 ]; then fd_url="$fd_a"
          elif [ "$fd_pos" -eq 1 ]; then fd_dir="$fd_a"
          else log_warn "fast-download: extra positional '$fd_a' ignored"
          fi
          fd_pos=$((fd_pos+1)) ;;
      esac
      fd_i=$((fd_i+1))
    done
    if [ -z "$fd_url" ]; then
      log_err "fast-download: <url> is required"
      echo "Usage: ./run.sh download <url> [<dir>] [-s N] [-p SIZE]"
      exit 64
    fi
    . "$ROOT/_shared/apt-install.sh" 2>/dev/null || true
    . "$ROOT/_shared/fast-download.sh"
    fast_download "$fd_url" "$fd_dir" "$fd_splits" "$fd_piece"
    exit $?
    ;;
  models)
    mp_first="${MODELS_REST[0]:-}"
    if [ "${#MODELS_REST[@]}" -eq 0 ] || [ "$mp_first" = "help" ] || [ "$mp_first" = "-h" ] || [ "$mp_first" = "--help" ]; then
      cat << 'EOF'

  Local LLM Model Orchestrator (script 43 / llama.cpp):
    ./run.sh models list                    Print full catalog (id, family, size, RAM)
    ./run.sh models <id> [<id> ...]         Download one or more models by exact id
    ./run.sh models <id> --dir <path>       Download to custom directory (alias: -d)
    ./run.sh models list --family <name>    Filter catalog by family (e.g. qwen, llama)
    ./run.sh models --coding --all          Download all coding-focused models
    ./run.sh models --max-ram 16 --all      Download models fitting within RAM limit
    ./run.sh models help                    Show this help message

EOF
      exit 0
    fi

    # Forward every arg to model-pull.sh -- it owns flag parsing (filters,
    # --dir, --all, --dry-run, --exclude, capability flags, etc).
    mp_filtered=()
    for _a in "${MODELS_REST[@]:-}"; do [ -n "$_a" ] && mp_filtered+=("$_a"); done
    MP_SCRIPT="$ROOT/43-install-llama-cpp/model-pull.sh"
    if [ ! -x "$MP_SCRIPT" ] && [ ! -f "$MP_SCRIPT" ]; then
      log_file_error "$MP_SCRIPT" "model-pull.sh missing or not executable"
      exit 1
    fi

    # HARD GUARD: 'models' (a.k.a. models-download) must NEVER install
    # llama.cpp binaries. Snapshot the llama.cpp install dir + bin dir,
    # set the sentinel env var, then post-diff to detect any leak.
    LLAMA_CFG="$ROOT/43-install-llama-cpp/config.json"
    LLAMA_INSTALL_ROOT=""
    LLAMA_BIN_DIR=""
    if [ -f "$LLAMA_CFG" ] && command -v jq >/dev/null 2>&1; then
      _r=$(jq -r '.install.installRoot' "$LLAMA_CFG"); LLAMA_INSTALL_ROOT="${_r//\$\{HOME\}/$HOME}"
      _b=$(jq -r '.install.binDir'      "$LLAMA_CFG"); LLAMA_BIN_DIR="${_b//\$\{HOME\}/$HOME}"
    fi
    SNAP_BEFORE="$(mktemp -t models-dl-snap-before.XXXXXX)"
    SNAP_AFTER="$(mktemp  -t models-dl-snap-after.XXXXXX)"
    _snap() {
      : > "$1"
      for d in "$LLAMA_INSTALL_ROOT" "$LLAMA_BIN_DIR"; do
        [ -n "$d" ] && [ -d "$d" ] && \
          find "$d" -type f \( -name 'llama-*' -o -name '*.so' -o -name '*.dylib' \
                              -o -name '*.tar.gz' -o -name '*.zip' \) \
                    -printf '%p\t%s\n' 2>/dev/null >> "$1"
      done
      sort -o "$1" "$1"
    }
    _snap "$SNAP_BEFORE"

    export MODELS_DOWNLOAD_NO_BINARIES=1
    if [ "${#mp_filtered[@]}" -gt 0 ]; then
      bash "$MP_SCRIPT" "${mp_filtered[@]}"; mp_rc=$?
    else
      bash "$MP_SCRIPT"; mp_rc=$?
    fi
    unset MODELS_DOWNLOAD_NO_BINARIES

    _snap "$SNAP_AFTER"
    LEAK="$(comm -13 "$SNAP_BEFORE" "$SNAP_AFTER" || true)"
    rm -f "$SNAP_BEFORE" "$SNAP_AFTER"
    if [ -n "$LEAK" ] || [ "$mp_rc" = 87 ]; then
      log_err "HARD GUARD: 'models' must not install llama.cpp binaries."
      if [ -n "$LEAK" ]; then
        log_err "Detected new/changed binary file(s) under $LLAMA_INSTALL_ROOT / $LLAMA_BIN_DIR :"
        printf '%s\n' "$LEAK" | sed 's/^/  + /' >&2
      fi
      log_err "Aborting models. Use './run.sh -I 43' to install llama.cpp binaries explicitly."
      exit 87
    fi
    exit "$mp_rc"
    ;;
  remote-install)
    # SHA256-pinned remote installer (Linux mirror of Windows remote.<key>).
    descriptor="$ROOT/_shared/remote-installers/${REMOTE_KEY}.json"
    if [ ! -f "$descriptor" ]; then
      log_file_error "$descriptor" "remote-install: descriptor missing for key '${REMOTE_KEY}'"
      exit 1
    fi
    . "$ROOT/_shared/remote-installers/remote-install.sh"
    remote_install "$descriptor"
    exit $?
    ;;
  reset)
    # Wipe per-run state from the repo root so the next run starts fresh.
    # Targets: .logs/  .resolved/  .installed/  (all under PROJECT_ROOT = $ROOT/..).
    # Flags: --dry-run | --yes/-y | --keep-logs | --keep-resolved | --keep-installed
    PROJECT_ROOT="$(cd "$ROOT/.." && pwd)"
    rs_dry=0; rs_yes=0; rs_keep_logs=0; rs_keep_resolved=0; rs_keep_installed=0
    for _a in "${RESET_REST[@]:-}"; do
      case "$_a" in
        --dry-run|-dry-run|--preview) rs_dry=1 ;;
        --yes|-y|-yes|--force)        rs_yes=1 ;;
        --keep-logs)                  rs_keep_logs=1 ;;
        --keep-resolved)              rs_keep_resolved=1 ;;
        --keep-installed)             rs_keep_installed=1 ;;
        "") ;;
        *) log_warn "reset: ignoring unknown arg '$_a'" ;;
      esac
    done

    rs_targets=()
    [ "$rs_keep_logs"      = 0 ] && rs_targets+=(".logs")
    [ "$rs_keep_resolved"  = 0 ] && rs_targets+=(".resolved")
    [ "$rs_keep_installed" = 0 ] && rs_targets+=(".installed")

    printf '\n  ===== reset: wipe state for fresh start =====\n' >&2
    printf '  Repo root: %s\n\n' "$PROJECT_ROOT" >&2
    rs_any=0
    for name in "${rs_targets[@]}"; do
      p="$PROJECT_ROOT/$name"
      if [ -e "$p" ]; then
        n=$(find "$p" -mindepth 1 2>/dev/null | wc -l | tr -d ' ')
        sz=$(du -sh "$p" 2>/dev/null | awk '{print $1}')
        printf '  [WIPE] %-12s -> %s  (%s items, %s)\n' "$name" "$p" "$n" "${sz:-?}" >&2
        rs_any=1
      else
        printf '  [SKIP] %-12s -> %s  (does not exist)\n' "$name" "$p" >&2
      fi
    done
    printf '\n' >&2

    if [ "$rs_any" = 0 ]; then
      log_ok "Nothing to remove -- repo is already in a fresh-start state."
      exit 0
    fi
    if [ "$rs_dry" = 1 ]; then
      log_info "[DRY-RUN] No files were removed. Re-run without --dry-run to apply."
      exit 0
    fi
    if [ "$rs_yes" != 1 ]; then
      if [ ! -t 0 ] && [ ! -r /dev/tty ]; then
        log_warn "No TTY available and --yes was not passed -- aborting."
        exit 1
      fi
      printf "  Type 'yes' to wipe the folders listed above, anything else to abort: " >&2
      reply=""
      if [ -r /dev/tty ]; then IFS= read -r reply </dev/tty || reply=""
      else IFS= read -r reply || reply=""; fi
      case "$reply" in
        y|Y|yes|YES|Yes) ;;
        *) log_warn "Aborted by operator (reply='$reply'). No changes made."; exit 1 ;;
      esac
    fi

    rs_fail=0
    for name in "${rs_targets[@]}"; do
      p="$PROJECT_ROOT/$name"
      [ -e "$p" ] || continue
      if rm -rf -- "$p" 2>/dev/null; then
        log_ok "removed $p"
      else
        log_file_error "$p" "rm -rf failed during reset"
        rs_fail=1
      fi
    done
    if [ "$rs_fail" = 1 ]; then
      log_err "reset finished with errors. See messages above."
      exit 1
    fi
    log_ok "reset complete -- next run starts fresh."
    exit 0
    ;;
  list) registry_list_all | column -t -s$'\t' ;;
  health)      verb_health ;;
  repair-all)  verb_repair_all ;;
  os-help)
    show_os_help
    exit 0
    ;;
  gitmap-passthrough)
    _gm_sub="${GITMAP_REST[0]:-help}"
    if [ "$_gm_sub" = "help" ] || [ "$_gm_sub" = "-h" ] || [ "$_gm_sub" = "--help" ] || [ ${#GITMAP_REST[@]} -eq 0 ]; then
      show_gitmap_help
      exit 0
    fi
    if command -v gitmap >/dev/null 2>&1; then
      gitmap "${GITMAP_REST[@]}"
      exit $?
    fi
    printf "\n\033[33m  [ NOTE ] GitMap CLI is not installed.\033[0m\n"
    printf "  Install via: curl -fsSL https://raw.githubusercontent.com/karim-california/gitmap-v28/main/install.sh | sh\n"
    printf "  Or run:      ./run.sh install gitmap\n\n"
    exit 1
    ;;
  machine-passthrough)
    _mach_filtered=()
    for _a in "${MACHINE_REST[@]:-}"; do [ -n "$_a" ] && _mach_filtered+=("$_a"); done
    bash "$ROOT/_shared/machine-info.sh" "${_mach_filtered[@]}"
    exit $?
    ;;
  clear-terminal-passthrough)
    _clr_filtered=()
    for _a in "${CLRTERM_REST[@]:-}"; do [ -n "$_a" ] && _clr_filtered+=("$_a"); done
    bash "$ROOT/_shared/clear-terminal.sh" "${_clr_filtered[@]}"
    exit $?
    ;;
  startup-passthrough)
    bash "$ROOT/64-startup-add/run.sh" "$STARTUP_SUB" "${STARTUP_REST[@]:-}"
    ;;
  osclean-passthrough)
    bash "$ROOT/65-os-clean/run.sh" "$OSCLEAN_SUB" "${OSCLEAN_REST[@]:-}"
    ;;
  vscmac-passthrough)
    bash "$ROOT/66-vscode-menu-cleanup-mac/run.sh" "$VSCMAC_SUB" "${VSCMAC_REST[@]:-}"
    ;;
  vsclin-passthrough)
    # Filter out a stray empty element that some bash versions add when "$@"
    # was empty at the time VSCLIN_REST=("$@") was set.
    _vsclin_filtered=()
    for _a in "${VSCLIN_REST[@]:-}"; do [ -n "$_a" ] && _vsclin_filtered+=("$_a"); done
    if [ "${#_vsclin_filtered[@]}" -gt 0 ]; then
      bash "$ROOT/67-vscode-cleanup-linux/run.sh" "$VSCLIN_SUB" "${_vsclin_filtered[@]}"
    else
      bash "$ROOT/67-vscode-cleanup-linux/run.sh" "$VSCLIN_SUB"
    fi
    ;;
  wp-passthrough)
    _wp_filtered=()
    for _a in "${WP_REST[@]:-}"; do [ -n "$_a" ] && _wp_filtered+=("$_a"); done
    if [ -n "$WP_COMP" ]; then
      bash "$ROOT/70-install-wordpress-ubuntu/run.sh" "$WP_SUB" "$WP_COMP" "${_wp_filtered[@]}"
    else
      bash "$ROOT/70-install-wordpress-ubuntu/run.sh" "$WP_SUB" "${_wp_filtered[@]}"
    fi
    ;;
  nginx-passthrough)
    _nginx_filtered=()
    for _a in "${NGINX_REST[@]:-}"; do [ -n "$_a" ] && _nginx_filtered+=("$_a"); done
    if [ "${#_nginx_filtered[@]}" -eq 0 ]; then
      _nginx_filtered=("help")
    fi
    bash "$ROOT/76-install-nginx/run.sh" "${_nginx_filtered[@]}"
    exit $?
    ;;
  agy-passthrough)
    _agy_filtered=()
    for _a in "${AGY_REST[@]:-}"; do [ -n "$_a" ] && _agy_filtered+=("$_a"); done
    if [ "${#_agy_filtered[@]}" -eq 0 ]; then
      _agy_filtered=("help")
    fi
    bash "$ROOT/69-install-antigravity/run.sh" "${_agy_filtered[@]}"
    exit $?
    ;;
  db-passthrough)
    _db_filtered=()
    for _a in "${DB_REST[@]:-}"; do [ -n "$_a" ] && _db_filtered+=("$_a"); done
    first_arg="${_db_filtered[0]:-}"
    if [ "${#_db_filtered[@]}" -eq 0 ] || [ "$first_arg" = "help" ] || [ "$first_arg" = "-h" ] || [ "$first_arg" = "--help" ]; then
      cat << 'EOF'

  Database Management & Installers:
    ./run.sh db help                        Show database installer help
    ./run.sh db menu                        Interactive database installer menu
    ./run.sh db mysql                       Install MySQL database (script 18)
    ./run.sh db postgresql                  Install PostgreSQL database (script 20)
    ./run.sh db sqlite                      Install SQLite database (script 21)
    ./run.sh db mongodb                     Install MongoDB database (script 22)
    ./run.sh db redis                       Install Redis cache (script 24)

EOF
      exit 0
    fi
    if [ "$first_arg" = "menu" ] || [ "$first_arg" = "interactive" ]; then
      if [ -f "$ROOT/../scripts/os/ubuntu/install-databases-menu.sh" ]; then
        bash "$ROOT/../scripts/os/ubuntu/install-databases-menu.sh"
        exit $?
      fi
    fi
    case "$first_arg" in
      mysql)      bash "$ROOT/run.sh" -I 18; exit $? ;;
      mariadb)    bash "$ROOT/run.sh" -I 19; exit $? ;;
      postgresql|postgres) bash "$ROOT/run.sh" -I 20; exit $? ;;
      sqlite)     bash "$ROOT/run.sh" -I 21; exit $? ;;
      mongodb|mongo) bash "$ROOT/run.sh" -I 22; exit $? ;;
      redis)      bash "$ROOT/run.sh" -I 24; exit $? ;;
      *)
        log_err "Unknown database option: $first_arg"
        echo "Run './run.sh db help' for available database options."
        exit 1
        ;;
    esac
    ;;
  services-passthrough)
    cat << 'EOF'

  Services & Automation Overview:
    Nginx Web Server & Domain Manager:
      ./run.sh nginx install               Install Nginx web server
      ./run.sh nginx help                  Show domain manager command help
      ./run.sh nginx list                  List registered domains
    Startup & Boot Automation:
      ./run.sh startup help                Manage startup items (Startup.db)
      ./run.sh startup-list                List active startup items
    Crontab & Scheduled Tasks:
      ./run.sh schedule help               Manage scheduled jobs (Schedule.db)
      ./run.sh schedule-list               List active schedules
    Interactive Macros & Workflows:
      ./run.sh macro help                  Interactive macro sequences (Macro.db)
    Async Monitoring & Storage:
      ./run.sh storage help                Split DB sizes and disk calculation
    Kubernetes Cluster Nodes & Remote Commands:
      ./run.sh cluster help                Cluster nodes and SSH execution

EOF
    exit 0
    ;;
  startup-manager-passthrough)
    _start_filtered=()
    for _a in "${STARTUP_MGR_REST[@]:-}"; do [ -n "$_a" ] && _start_filtered+=("$_a"); done
    first_arg="${_start_filtered[0]:-}"
    mgr_script="$ROOT/../scripts/shared/startup_manager.py"
    if [ "${#_start_filtered[@]}" -eq 0 ] || [ "$first_arg" = "help" ] || [ "$first_arg" = "-h" ] || [ "$first_arg" = "--help" ]; then
      if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
        "$PYTHON_BIN" "$mgr_script" help
      else
        cat << 'EOF'

  Startup Automation Usage:
    ./run.sh startup list                  List registered startup actions
    ./run.sh startup add <path|macro>      Register item to run on startup/login
    ./run.sh startup remove <id>           Unregister startup item
    ./run.sh startup run <id>              Trigger startup item immediately
    ./run.sh startup help                  Show startup command help

EOF
      fi
      exit 0
    fi
    if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
      "$PYTHON_BIN" "$mgr_script" "${_start_filtered[@]}"
      exit $?
    fi
    log_err "Python is required to run startup manager."
    exit 1
    ;;
  schedule-manager-passthrough)
    _sched_filtered=()
    for _a in "${SCHEDULE_MGR_REST[@]:-}"; do [ -n "$_a" ] && _sched_filtered+=("$_a"); done
    first_arg="${_sched_filtered[0]:-}"
    mgr_script="$ROOT/../scripts/shared/schedule_manager.py"
    if [ "${#_sched_filtered[@]}" -eq 0 ] || [ "$first_arg" = "help" ] || [ "$first_arg" = "-h" ] || [ "$first_arg" = "--help" ]; then
      if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
        "$PYTHON_BIN" "$mgr_script" help
      else
        cat << 'EOF'

  Schedule & Crontab Command Usage:
    ./run.sh schedule list                 List all scheduled jobs
    ./run.sh schedule add <type> <target> <timing>
    ./run.sh schedule run <id>             Execute job immediately
    ./run.sh schedule debug <id>           Inspect execution logs
    ./run.sh schedule help                 Show schedule command help

EOF
      fi
      exit 0
    fi
    if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
      "$PYTHON_BIN" "$mgr_script" "${_sched_filtered[@]}"
      exit $?
    fi
    log_err "Python is required to run schedule manager."
    exit 1
    ;;
  macro-manager-passthrough)
    _macro_filtered=()
    for _a in "${MACRO_MGR_REST[@]:-}"; do [ -n "$_a" ] && _macro_filtered+=("$_a"); done
    first_arg="${_macro_filtered[0]:-}"
    mgr_script="$ROOT/../scripts/shared/macro_manager.py"
    if [ "${#_macro_filtered[@]}" -eq 0 ] || [ "$first_arg" = "help" ] || [ "$first_arg" = "-h" ] || [ "$first_arg" = "--help" ]; then
      if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
        "$PYTHON_BIN" "$mgr_script" help
      else
        cat << 'EOF'

  Interactive Macro Command Usage:
    ./run.sh macro list                    List registered macros
    ./run.sh macro add <name> <cmd1>...    Create interactive command sequence
    ./run.sh macro run <name>              Execute macro interactively
    ./run.sh macro help                    Show macro command help

EOF
      fi
      exit 0
    fi
    if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
      "$PYTHON_BIN" "$mgr_script" "${_macro_filtered[@]}"
      exit $?
    fi
    log_err "Python is required to run macro manager."
    exit 1
    ;;
  storage-manager-passthrough)
    _store_filtered=()
    for _a in "${STORAGE_MGR_REST[@]:-}"; do [ -n "$_a" ] && _store_filtered+=("$_a"); done
    first_arg="${_store_filtered[0]:-}"
    mgr_script="$ROOT/../scripts/shared/storage_manager.py"
    if [ "${#_store_filtered[@]}" -eq 0 ] || [ "$first_arg" = "help" ] || [ "$first_arg" = "-h" ] || [ "$first_arg" = "--help" ]; then
      if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
        "$PYTHON_BIN" "$mgr_script" help
      else
        cat << 'EOF'

  Storage & Split DB Inspector Usage:
    ./run.sh storage list                  Show split DB sizes & disk space
    ./run.sh storage partition             Storage partitioning options & swap guides
    ./run.sh storage help                  Show storage command help

EOF
      fi
      exit 0
    fi
    if [ -n "$PYTHON_BIN" ] && [ -f "$mgr_script" ]; then
      "$PYTHON_BIN" "$mgr_script" "${_store_filtered[@]}"
      exit $?
    fi
    log_err "Python is required to run storage manager."
    exit 1
    ;;
  cluster-manager-passthrough)
    _clus_filtered=()
    for _a in "${CLUSTER_MGR_REST[@]:-}"; do [ -n "$_a" ] && _clus_filtered+=("$_a"); done
    first_arg="${_clus_filtered[0]:-}"
    if [ "${#_clus_filtered[@]}" -eq 0 ] || [ "$first_arg" = "help" ] || [ "$first_arg" = "-h" ] || [ "$first_arg" = "--help" ]; then
      cat << 'EOF'

  Cluster Command Help (SQLite + SSH RSA):
    ./run.sh cluster list                  List all cluster nodes from SQLite
    ./run.sh cluster add <name> <role> <ip> [user]  Add node to SQLite database
    ./run.sh cluster remove <name>         Remove node from SQLite
    ./run.sh cluster import [json-path]    Import nodes from config.json
    ./run.sh cluster history               View past command execution logs
    ./run.sh cluster run <target> "<cmd>"  Execute remote command via bash

EOF
      exit 0
    fi
    bridge_script="$ROOT/../scripts/shared/db_bridge.py"
    action_args=()
    if [ "${#_clus_filtered[@]}" -gt 1 ]; then
      action_args=("${_clus_filtered[@]:1}")
    fi
    case "$first_arg" in
      list|ls)
        "$PYTHON_BIN" "$bridge_script" cluster-list-nodes "${action_args[@]}"
        exit $?
        ;;
      add)
        "$PYTHON_BIN" "$bridge_script" cluster-add-node "${action_args[@]}"
        exit $?
        ;;
      remove|rm)
        "$PYTHON_BIN" "$bridge_script" cluster-remove-node "${action_args[@]}"
        exit $?
        ;;
      import)
        json_path="kubernetes/config.json"
        [ "${#action_args[@]}" -gt 0 ] && json_path="${action_args[0]}"
        "$PYTHON_BIN" "$bridge_script" cluster-import-json "$json_path"
        exit $?
        ;;
      history|logs)
        "$PYTHON_BIN" "$bridge_script" cluster-list-logs "${action_args[@]}"
        exit $?
        ;;
      run|exec)
        cmd_script="$ROOT/../kubernetes/07-remote-commands/run-cmd.sh"
        if [ -f "$cmd_script" ]; then
          bash "$cmd_script" "${action_args[@]}"
          exit $?
        else
          log_err "Remote command script missing: $cmd_script"
          exit 1
        fi
        ;;
      *)
        log_err "Unknown cluster action: $first_arg"
        echo "Run './run.sh cluster help' for usage."
        exit 1
        ;;
    esac
    ;;
  grp-passthrough)
    # Filter empties (some bash versions add a stray "" when "$@" was empty
    # at capture time -- same dance as vsclin/wp passthroughs above).
    _grp_filtered=()
    for _a in "${GRP_REST[@]:-}"; do [ -n "$_a" ] && _grp_filtered+=("$_a"); done
    case "$GRP_SUB" in
      cli)
        if [ "${#_grp_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/add-group.sh" "${_grp_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/add-group.sh"
        fi
        ;;
      json)
        if [ "${#_grp_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/add-group-from-json.sh" "${_grp_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/add-group-from-json.sh"
        fi
        ;;
      *)
        log_err "internal: unknown grp sub '$GRP_SUB'"; exit 64 ;;
    esac
    ;;
  usr-passthrough)
    # Same empty-arg-filter dance as grp/vsclin/wp passthroughs.
    _usr_filtered=()
    for _a in "${USR_REST[@]:-}"; do [ -n "$_a" ] && _usr_filtered+=("$_a"); done
    case "$USR_SUB" in
      cli)
        if [ "${#_usr_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/add-user.sh" "${_usr_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/add-user.sh"
        fi
        ;;
      json)
        if [ "${#_usr_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/add-user-from-json.sh" "${_usr_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/add-user-from-json.sh"
        fi
        ;;
      edit-cli)
        if [ "${#_usr_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/edit-user.sh" "${_usr_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/edit-user.sh"
        fi
        ;;
      edit-json)
        if [ "${#_usr_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/edit-user-from-json.sh" "${_usr_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/edit-user-from-json.sh"
        fi
        ;;
      remove-cli)
        if [ "${#_usr_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/remove-user.sh" "${_usr_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/remove-user.sh"
        fi
        ;;
      remove-json)
        if [ "${#_usr_filtered[@]}" -gt 0 ]; then
          bash "$ROOT/68-user-mgmt/remove-user-from-json.sh" "${_usr_filtered[@]}"
        else
          bash "$ROOT/68-user-mgmt/remove-user-from-json.sh"
        fi
        ;;
      *)
        log_err "internal: unknown usr sub '$USR_SUB'"; exit 64 ;;
    esac
    ;;
  useradm-help)
    # One-page cheat-sheet for the direct-CLI surface of script 68.
    # Pure stdout dump -- no helpers loaded, no root required.
    bash "$ROOT/68-user-mgmt/cli-cheatsheet.sh" "${USERADM_SUB:-all}"
    ;;
  useradm-bootstrap)
    # Thin parse-only orchestrator: forwards every flag to orchestrate.sh
    # which then dispatches the four leaves in the correct order.
    _boot_filtered=()
    for _a in "${USERADM_BOOT_REST[@]:-}"; do [ -n "$_a" ] && _boot_filtered+=("$_a"); done
    if [ "${#_boot_filtered[@]}" -gt 0 ]; then
      bash "$ROOT/68-user-mgmt/orchestrate.sh" "${_boot_filtered[@]}"
    else
      bash "$ROOT/68-user-mgmt/orchestrate.sh"
    fi
    ;;
  useradm-verify)
    # Read-only audit. Same arg-filtering dance as the other passthroughs.
    _vrf_filtered=()
    for _a in "${USERADM_VRF_REST[@]:-}"; do [ -n "$_a" ] && _vrf_filtered+=("$_a"); done
    if [ "${#_vrf_filtered[@]}" -gt 0 ]; then
      bash "$ROOT/68-user-mgmt/verify.sh" "${_vrf_filtered[@]}"
    else
      bash "$ROOT/68-user-mgmt/verify.sh"
    fi
    ;;
  e2e-matrix)
    # Pure test harness -- no helpers loaded, no root required, runs
    # everything inside mktemp sandboxes and stubs.
    bash "$ROOT/_shared/tests/e2e/run-matrix.sh"
    ;;
  defapp-passthrough)
    # Filter empties (some bash versions add a stray "" when "$@" was
    # empty at capture time -- same dance as other passthroughs).
    _defapp_filtered=()
    for _a in "${DEFAPP_REST[@]:-}"; do [ -n "$_a" ] && _defapp_filtered+=("$_a"); done
    if [ "${#_defapp_filtered[@]}" -gt 0 ]; then
      bash "$ROOT/default-apps/run.sh" "$DEFAPP_KIND" "${_defapp_filtered[@]}"
    else
      bash "$ROOT/default-apps/run.sh" "$DEFAPP_KIND"
    fi
    ;;
  os-tool-passthrough)
    _os_name="ubuntu"
    if [ "$(uname -s 2>/dev/null)" = "Darwin" ]; then
      _os_name="mac"
    fi

    _tool_script="$ROOT/../scripts/os/$_os_name/install-$OS_TOOL.sh"
    if [ ! -f "$_tool_script" ]; then
      _tool_script="$ROOT/../scripts/os/ubuntu/install-$OS_TOOL.sh"
    fi

    if [ ! -f "$_tool_script" ]; then
      log_file_error "$_tool_script" "installer script for $OS_TOOL not found"
      exit 1
    fi

    _tool_filtered=()
    for _a in "${OS_TOOL_REST[@]:-}"; do [ -n "$_a" ] && _tool_filtered+=("$_a"); done
    if [ "${#_tool_filtered[@]}" -gt 0 ]; then
      bash "$_tool_script" "${_tool_filtered[@]}"
    else
      bash "$_tool_script"
    fi
    exit $?
    ;;
  run-one-passthrough)
    _ro_verb="${RUN_ONE_VERB:-install}"
    _ro_filtered=()
    for _a in "${RUN_ONE_REST[@]:-}"; do
      [ -n "$_a" ] && _ro_filtered+=("$_a")
    done

    if [ "${#_ro_filtered[@]}" -gt 0 ]; then
      case "${_ro_filtered[0]}" in
        install|check|repair|uninstall)
          _ro_verb="${_ro_filtered[0]}"
          ;;
      esac
    fi

    run_one "$RUN_ONE_ID" "$_ro_verb"
    exit $?
    ;;
  install|check|repair|uninstall)
    if [ -n "$ONLY_ID" ]; then
      run_one "$ONLY_ID" "$VERB"
    else
      ids=$(registry_list_ids)
      if [ "$VERB" = "install" ] && [ "$PARALLEL" -gt 1 ]; then
        log_info "Running install in parallel (N=$PARALLEL)"
        cmds=()
        for id in $ids; do cmds+=("bash '$ROOT/run.sh' install -I $id"); done
        run_parallel "$PARALLEL" "${cmds[@]}"
      else
        for id in $ids; do
          run_one "$id" "$VERB" || log_warn "[$id] returned non-zero"
        done
      fi
    fi
    ;;
  *) show_help ;;
esac
