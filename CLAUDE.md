# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Richard is a static website generator for podcast websites. It reads ID3 tag data from MP3 files and generates static HTML, CSS, JavaScript, and an RSS feed.

## Development Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
```

Always use the virtual environment. Never install into system Python.

## Commands

- **Run tests:** `pytest`
- **Run single test:** `pytest tests/test_parser.py::test_function_name`
- **Lint:** `ruff check src/ tests/`
- **Format:** `ruff format src/ tests/`
- **Format check:** `ruff format --check src/ tests/`
- **Generate site:** `richard <input-dir> -o <output-dir>`

## Architecture

Single-pass pipeline: `cli.py` → `generator.py` → (`metadata.py` + `parser.py`) → Jinja2 templates → output directory.

- `src/richard/models.py` — Episode and Site dataclasses
- `src/richard/parser.py` — ID3 tag extraction via mutagen
- `src/richard/metadata.py` — site.md YAML frontmatter parser
- `src/richard/generator.py` — pipeline orchestrator
- `src/richard/rss.py` — RSS formatting helpers
- `src/richard/cli.py` — argparse CLI entry point
- `src/richard/templates/` — Jinja2 HTML, CSS, JS, and RSS templates
