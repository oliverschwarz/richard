import re
from pathlib import Path

import markdown


def render_markdown(text: str) -> str:
    """Render markdown text to HTML."""
    return markdown.markdown(text)


def parse_page(path: Path) -> tuple[str, str]:
    """Parse a markdown file, returning (title, rendered HTML).

    The title is extracted from the first # heading. If no heading is found,
    the filename (without extension) is used as the title.
    """
    text = path.read_text(encoding="utf-8")

    title = path.stem.capitalize()
    match = re.match(r"^#\s+(.+)$", text, re.MULTILINE)
    if match:
        title = match.group(1).strip()

    html = render_markdown(text)
    return title, html
