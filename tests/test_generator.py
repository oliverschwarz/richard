from pathlib import Path

from mutagen.id3 import APIC
from mutagen.mp3 import MP3

from richard.generator import generate
from tests.conftest import create_tagged_mp3


def _create_site_md(directory: Path) -> None:
    (directory / "site.md").write_text(
        "---\n"
        "title: Test Podcast\n"
        "author: Test Host\n"
        "description: A test podcast\n"
        "language: en\n"
        "link: https://example.com\n"
        "---\n"
    )


def test_generate_creates_output_files(episodes_dir: Path, tmp_path: Path):
    _create_site_md(episodes_dir)
    output_dir = tmp_path / "output"
    generate(episodes_dir, output_dir)

    assert (output_dir / "index.html").exists()
    assert (output_dir / "feed.xml").exists()
    assert (output_dir / "style.css").exists()
    assert (output_dir / "player.js").exists()


def test_generate_copies_mp3_files(episodes_dir: Path, tmp_path: Path):
    _create_site_md(episodes_dir)
    output_dir = tmp_path / "output"
    generate(episodes_dir, output_dir)

    assert (output_dir / "ep01.mp3").exists()
    assert (output_dir / "ep02.mp3").exists()
    assert (output_dir / "ep03.mp3").exists()


def test_generate_html_contains_episodes(episodes_dir: Path, tmp_path: Path):
    _create_site_md(episodes_dir)
    output_dir = tmp_path / "output"
    generate(episodes_dir, output_dir)

    html = (output_dir / "index.html").read_text()
    assert "First Episode" in html
    assert "Second Episode" in html
    assert "Third Episode" in html
    assert "Test Podcast" in html


def test_generate_html_episodes_newest_first(episodes_dir: Path, tmp_path: Path):
    _create_site_md(episodes_dir)
    output_dir = tmp_path / "output"
    generate(episodes_dir, output_dir)

    html = (output_dir / "index.html").read_text()
    third_pos = html.index("Third Episode")
    second_pos = html.index("Second Episode")
    first_pos = html.index("First Episode")
    assert third_pos < second_pos < first_pos


def test_generate_rss_contains_episodes(episodes_dir: Path, tmp_path: Path):
    _create_site_md(episodes_dir)
    output_dir = tmp_path / "output"
    generate(episodes_dir, output_dir)

    rss = (output_dir / "feed.xml").read_text()
    assert "<title>Test Podcast</title>" in rss
    assert "<title>First Episode</title>" in rss
    assert "audio/mpeg" in rss
    assert "itunes:duration" in rss


def test_generate_creates_output_dir(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    _create_site_md(input_dir)
    create_tagged_mp3(input_dir / "ep.mp3")
    output_dir = tmp_path / "deep" / "nested" / "output"

    generate(input_dir, output_dir)
    assert output_dir.exists()
    assert (output_dir / "index.html").exists()


def test_generate_html_shows_cover_art(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    _create_site_md(input_dir)
    mp3_path = create_tagged_mp3(input_dir / "ep_with_art.mp3")

    # Add a fake APIC frame
    audio = MP3(mp3_path)
    audio.tags.add(
        APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=b"\xff\xd8fake")
    )
    audio.save()

    output_dir = tmp_path / "output"
    generate(input_dir, output_dir)

    html = (output_dir / "index.html").read_text()
    assert 'class="episode-cover"' in html
    assert "ep_with_art.jpg" in html
    assert (output_dir / "ep_with_art.jpg").exists()
