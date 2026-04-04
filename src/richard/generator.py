import shutil
from pathlib import Path

from jinja2 import Environment, PackageLoader

from richard.metadata import parse_site_metadata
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

    env = Environment(
        loader=PackageLoader("richard", "templates"),
        autoescape=False,
    )

    # Render HTML
    html_template = env.get_template("index.html")
    html_content = html_template.render(site=site, episodes=episodes)
    (output_dir / "index.html").write_text(html_content, encoding="utf-8")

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

    for ep in episodes:
        if ep.cover_art_path:
            art_src = input_dir / ep.cover_art_path
            if art_src.exists():
                shutil.copy2(art_src, output_dir / ep.cover_art_path)
