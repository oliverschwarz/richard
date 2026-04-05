from pathlib import Path

import pytest

from richard.metadata import parse_site_metadata


def test_parse_site_metadata(tmp_path: Path):
    site_md = tmp_path / "site.md"
    site_md.write_text(
        "---\n"
        "title: My Podcast\n"
        "author: Jane Doe\n"
        "description: A podcast about interesting things\n"
        "language: en\n"
        "link: https://mypodcast.example.com\n"
        "cover_image: cover.jpg\n"
        "---\n"
        "\n"
        "Optional body text.\n"
    )
    site = parse_site_metadata(site_md)
    assert site.title == "My Podcast"
    assert site.author == "Jane Doe"
    assert site.description == "A podcast about interesting things"
    assert site.language == "en"
    assert site.link == "https://mypodcast.example.com"
    assert site.cover_image == "cover.jpg"


def test_parse_site_metadata_license(tmp_path: Path):
    site_md = tmp_path / "site.md"
    site_md.write_text(
        "---\n"
        "title: My Podcast\n"
        "author: Host\n"
        "description: A podcast\n"
        "link: https://example.com\n"
        "license: CC BY 4.0 Janina and Oliver\n"
        "---\n"
    )
    site = parse_site_metadata(site_md)
    assert site.license == "CC BY 4.0 Janina and Oliver"


def test_parse_site_metadata_license_with_url(tmp_path: Path):
    site_md = tmp_path / "site.md"
    site_md.write_text(
        "---\n"
        "title: My Podcast\n"
        "author: Host\n"
        "description: A podcast\n"
        "link: https://example.com\n"
        "license: CC BY 4.0\n"
        "license_url: https://creativecommons.org/licenses/by/4.0/\n"
        "---\n"
    )
    site = parse_site_metadata(site_md)
    assert site.license == "CC BY 4.0"
    assert site.license_url == "https://creativecommons.org/licenses/by/4.0/"


def test_parse_site_metadata_defaults(tmp_path: Path):
    site_md = tmp_path / "site.md"
    site_md.write_text(
        "---\n"
        "title: Minimal Podcast\n"
        "author: Host\n"
        "description: A podcast\n"
        "link: https://example.com\n"
        "---\n"
    )
    site = parse_site_metadata(site_md)
    assert site.language == "en"
    assert site.cover_image is None
    assert site.license == ""
    assert site.license_url == ""


def test_parse_site_metadata_invalid_no_frontmatter(tmp_path: Path):
    site_md = tmp_path / "site.md"
    site_md.write_text("Just some text without frontmatter.\n")
    with pytest.raises(ValueError, match="expected --- delimiters"):
        parse_site_metadata(site_md)


def test_parse_site_metadata_missing_required_field(tmp_path: Path):
    site_md = tmp_path / "site.md"
    site_md.write_text("---\ntitle: Missing Fields\n---\n")
    with pytest.raises(KeyError):
        parse_site_metadata(site_md)
