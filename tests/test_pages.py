from pathlib import Path

from richard.pages import parse_page, render_markdown


def test_render_markdown_basic():
    html = render_markdown("Hello **world**")
    assert "<strong>world</strong>" in html


def test_render_markdown_heading():
    html = render_markdown("# Title\n\nSome text")
    assert "<h1>Title</h1>" in html


def test_parse_page_extracts_title(tmp_path: Path):
    page = tmp_path / "test.md"
    page.write_text("# My Page Title\n\nSome content here.", encoding="utf-8")
    title, html = parse_page(page)
    assert title == "My Page Title"
    assert "Some content here." in html


def test_parse_page_fallback_title(tmp_path: Path):
    page = tmp_path / "imprint.md"
    page.write_text("No heading here, just text.", encoding="utf-8")
    title, html = parse_page(page)
    assert title == "Imprint"


def test_generator_creates_legal_pages(episodes_dir: Path, tmp_path: Path):
    """Generator produces imprint.html and privacy.html when md files exist."""
    from richard.generator import generate

    # Create site.md
    (episodes_dir / "site.md").write_text(
        "---\ntitle: Test\nauthor: Host\ndescription: A podcast\nlink: https://example.com\n---\n",
        encoding="utf-8",
    )
    (episodes_dir / "imprint.md").write_text(
        "# Imprint\n\nSome legal info.", encoding="utf-8"
    )
    (episodes_dir / "privacy.md").write_text(
        "# Privacy Policy\n\nWe respect your privacy.", encoding="utf-8"
    )

    output = tmp_path / "out"
    generate(episodes_dir, output)

    assert (output / "imprint.html").exists()
    assert (output / "privacy.html").exists()

    imprint_html = (output / "imprint.html").read_text(encoding="utf-8")
    assert "Some legal info." in imprint_html
    assert "Imprint" in imprint_html

    privacy_html = (output / "privacy.html").read_text(encoding="utf-8")
    assert "We respect your privacy." in privacy_html

    # Footer links should be present
    index_html = (output / "index.html").read_text(encoding="utf-8")
    assert 'href="imprint.html"' in index_html
    assert 'href="privacy.html"' in index_html


def test_generator_skips_legal_pages_when_absent(episodes_dir: Path, tmp_path: Path):
    """Generator does not create legal pages when md files are absent."""
    from richard.generator import generate

    (episodes_dir / "site.md").write_text(
        "---\ntitle: Test\nauthor: Host\ndescription: A podcast\nlink: https://example.com\n---\n",
        encoding="utf-8",
    )

    output = tmp_path / "out"
    generate(episodes_dir, output)

    assert not (output / "imprint.html").exists()
    assert not (output / "privacy.html").exists()

    # Footer should not have legal links
    index_html = (output / "index.html").read_text(encoding="utf-8")
    assert 'href="imprint.html"' not in index_html
    assert 'href="privacy.html"' not in index_html
