import shutil
from datetime import date
from pathlib import Path

from jinja2 import Environment, PackageLoader, select_autoescape

from richard.metadata import parse_site_metadata
from richard.pages import parse_page
from richard.parser import parse_episodes
from richard.rss import format_duration, format_pub_date


def _enrich_episode(episode):
    """Add computed template fields to an episode."""
    episode.duration_formatted = format_duration(episode.duration)
    episode.pub_date = format_pub_date(episode.date)
    return episode


def generate(input_dir: Path, output_dir: Path) -> None:
    """Generate a static podcast site from MP3 files and site metadata."""
    site = parse_site_metadata(input_dir / "site.md")
    episodes = parse_episodes(input_dir)

    for ep in episodes:
        _enrich_episode(ep)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Extract episode cover art to output directory
    for ep in episodes:
        if ep.cover_art_data:
            ext = ".jpg" if ep.cover_art_mime == "image/jpeg" else ".png"
            cover_name = Path(ep.filename).with_suffix(ext).name
            (output_dir / cover_name).write_bytes(ep.cover_art_data)
            ep.cover_art_path = cover_name

    env = Environment(
        loader=PackageLoader("richard", "templates"),
        # Escape .html/.xml templates (so & < > in tag data are valid),
        # but not .css/.js. page_content is trusted rendered HTML and is
        # marked |safe in page.html.
        autoescape=select_autoescape(),
    )

    has_imprint = (input_dir / "imprint.md").exists()
    has_privacy = (input_dir / "privacy.md").exists()

    shared_context = {
        "site": site,
        "year": date.today().year,
        "has_imprint": has_imprint,
        "has_privacy": has_privacy,
    }

    # Render HTML
    html_template = env.get_template("index.html")
    html_content = html_template.render(**shared_context, episodes=episodes)
    (output_dir / "index.html").write_text(html_content, encoding="utf-8")

    # Render legal pages
    page_template = env.get_template("page.html")
    for page_name in ("imprint", "privacy"):
        page_path = input_dir / f"{page_name}.md"
        if page_path.exists():
            page_title, page_content = parse_page(page_path)
            page_html = page_template.render(
                **shared_context, page_title=page_title, page_content=page_content
            )
            (output_dir / f"{page_name}.html").write_text(
                page_html, encoding="utf-8"
            )

    # Render RSS feed
    rss_template = env.get_template("feed.xml")
    rss_content = rss_template.render(site=site, episodes=episodes)
    (output_dir / "feed.xml").write_text(rss_content, encoding="utf-8")

    # Copy static assets
    templates_dir = Path(__file__).parent / "templates"
    shutil.copy2(templates_dir / "style.css", output_dir / "style.css")
    shutil.copy2(templates_dir / "player.js", output_dir / "player.js")

    # Copy MP3 files
    for ep in episodes:
        src = input_dir / ep.filename
        dst = output_dir / ep.filename
        shutil.copy2(src, dst)

    # Copy cover art if present
    if site.cover_image:
        cover_src = input_dir / site.cover_image
        if cover_src.exists():
            shutil.copy2(cover_src, output_dir / site.cover_image)

