import subprocess
import sys
from pathlib import Path

from tests.conftest import create_tagged_mp3


def _create_site_md(directory: Path) -> None:
    (directory / "site.md").write_text(
        "---\n"
        "title: CLI Test Podcast\n"
        "author: Host\n"
        "description: Testing the CLI\n"
        "language: en\n"
        "link: https://example.com\n"
        "---\n"
    )


def test_cli_generates_site(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    _create_site_md(input_dir)
    create_tagged_mp3(input_dir / "ep01.mp3")
    output_dir = tmp_path / "output"

    result = subprocess.run(
        [sys.executable, "-m", "richard.cli", str(input_dir), "-o", str(output_dir)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "1 episode(s)" in result.stdout
    assert (output_dir / "index.html").exists()


def test_cli_missing_directory(tmp_path: Path):
    result = subprocess.run(
        [sys.executable, "-m", "richard.cli", str(tmp_path / "nonexistent")],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "not a directory" in result.stderr


def test_cli_missing_site_md(tmp_path: Path):
    input_dir = tmp_path / "input"
    input_dir.mkdir()

    result = subprocess.run(
        [sys.executable, "-m", "richard.cli", str(input_dir)],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "site.md" in result.stderr


def test_cli_version():
    result = subprocess.run(
        [sys.executable, "-m", "richard.cli", "--version"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "0.3.2-beta" in result.stdout
