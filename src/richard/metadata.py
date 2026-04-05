from pathlib import Path

import yaml

from richard.models import Site


def parse_site_metadata(path: Path) -> Site:
    """Parse a site.md file with YAML frontmatter and return a Site."""
    content = path.read_text(encoding="utf-8")
    parts = content.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"Invalid frontmatter in {path}: expected --- delimiters")

    data = yaml.safe_load(parts[1])
    if not isinstance(data, dict):
        raise ValueError(f"Invalid frontmatter in {path}: expected YAML mapping")

    return Site(
        title=data["title"],
        author=data["author"],
        description=data["description"],
        language=data.get("language", "en"),
        link=data["link"],
        cover_image=data.get("cover_image"),
        license=data.get("license", ""),
        license_url=data.get("license_url", ""),
    )
