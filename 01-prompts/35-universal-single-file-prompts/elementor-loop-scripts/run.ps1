# PowerShell launcher for our Elementor Website Visual Parity Pipeline
$ErrorActionPreference = "Stop"
python scripts/cli_dispatcher.py pipeline --config pipeline.json
python scripts/cli_dispatcher.py loop --dry-run
