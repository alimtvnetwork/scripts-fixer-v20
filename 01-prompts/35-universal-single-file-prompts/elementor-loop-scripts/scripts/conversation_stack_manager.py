"""Manage stacked conversations/XX-<slug>-<window>.md files and README.md ledger."""
from __future__ import annotations

import time
from pathlib import Path
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EncodingConstants, PathConstants, TelemetryConstants

README_TEMPLATE = (
    "# Task Conversation Ledger & Knowledge Base (Our Elementor Websites)\n\n"
    "## Knowledge Acquisition Checklist\n"
    "- [ ] Confirmed first-party ownership & REST access on both of our websites.\n"
    "- [ ] Desktop screen fixed first (1920x1080 / 1440x900) for Home Page & Menu.\n"
    "- [ ] Header navigation menu structure, centering, and hover states aligned.\n"
    "- [ ] Zero `!important` rules in custom CSS.\n"
    "- [ ] Immutable `<slug>-old` clone & `before/` snapshots verified.\n\n"
    "## File Reading Ledger\n"
    "| File Path | Type | Lines Read | Timestamp UTC | Architectural Insight |\n"
    "| :--- | :--- | :--- | :--- | :--- |\n"
)


class ConversationStackManager:
    """Persist page-by-page conversation turns and cumulative file reading checklists."""

    def __init__(self, base_dir: Path | str | None = None) -> None:
        self.conv_dir = Path(base_dir or PathConstants.CONVERSATIONS_DIR)
        self.conv_dir.mkdir(parents=True, exist_ok=True)
        self.readme_path = self.conv_dir / PathConstants.README_FILE
        self.ensure_readme_initialized()

    def ensure_readme_initialized(self) -> None:
        """Initialize conversations/README.md checklist and file-read ledger if absent."""
        if not self.readme_path.is_file():
            self.readme_path.write_bytes(README_TEMPLATE.encode(EncodingConstants.UTF8))

    def build_filename(self, seq_num: int, slug: str, start_turn: int, end_turn: int) -> str:
        """Build XX-<slug>-<window>.md replacing literal 'Slack' with page/topic slug."""
        clean_slug = slug.strip().lower().replace(" ", "-")

        return f"{seq_num:02d}-{clean_slug}-{start_turn:02d}{end_turn:02d}.md"

    def append_turn_to_stack(
        self, seq_num: int, slug: str, start_turn: int, end_turn: int, title: str, content: str
    ) -> Result[Path]:
        """Write sequential conversation stack file under conversations/."""
        target = self.conv_dir / self.build_filename(seq_num, slug, start_turn, end_turn)
        ts = time.strftime(TelemetryConstants.UTC_ISO_FORMAT, time.gmtime())
        doc = f"# Conversation Turn: {title}\n\n- **Sequence:** {seq_num:02d}\n- **Slug:** `{slug}`\n- **Turn Window:** {start_turn} to {end_turn}\n- **Timestamp:** `{ts}`\n\n## Trace & Notes\n\n{content}\n"
        try:
            target.write_bytes(doc.encode(EncodingConstants.UTF8).replace(b"\r\n", b"\n"))
            return Result.ok(target)
        except OSError as err:
            return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, str(err)))

    def record_file_read(self, file_path: str, file_type: str, lines_read: int, insight: str) -> Result[Path]:
        """Append file-read knowledge row into conversations/README.md ledger."""
        ts = time.strftime(TelemetryConstants.UTC_ISO_FORMAT, time.gmtime())
        row = f"| `{file_path}` | {file_type} | {lines_read} | `{ts}` | {insight} |\n"
        try:
            with open(self.readme_path, EncodingConstants.MODE_APPEND, encoding=EncodingConstants.UTF8) as handle:
                handle.write(row)

            return Result.ok(self.readme_path)
        except OSError as err:
            return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, str(err)))
