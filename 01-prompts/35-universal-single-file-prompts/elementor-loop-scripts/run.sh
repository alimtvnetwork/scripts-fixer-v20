#!/usr/bin/env bash
set -euo pipefail
python3 scripts/cli_dispatcher.py pipeline --config pipeline.json
python3 scripts/cli_dispatcher.py loop --dry-run
