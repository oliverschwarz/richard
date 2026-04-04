# Richard — Static Podcast Website Generator

## Overview

Richard is a CLI tool that reads MP3 files from a directory, extracts ID3 tag metadata, and generates a self-contained static podcast website with an RSS feed.

## Tech Stack

- **Language:** Python 3.10+
- **Packaging:** pyproject.toml + pip, virtual environment mandatory
- **ID3 parsing:** mutagen
- **Templating:** Jinja2
- **Testing:** pytest
- **Linting/formatting:** ruff
- **Source layout:** `src/richard/`

## Project Structure

```
richard/
├── src/richard/
│   ├── __init__.py          # version
│   ├── cli.py               # CLI entry point (argparse)
│   ├── parser.py            # ID3 tag extraction via mutagen
│   ├── models.py            # Episode and Site dataclasses
│   ├── metadata.py          # site.md parser (frontmatter → Site)
│   ├── generator.py         # orchestrates the pipeline
│   ├── rss.py               # RSS feed generation
│   └── templates/
│       ├── index.html       # Jinja2 HTML template
│       ├── style.css        # minimal CSS
│       ├── player.js        # audio player JS
│       └── feed.xml         # RSS template
├── tests/
│   ├── conftest.py          # shared fixtures (sample MP3s, tmp dirs)
│   ├── test_parser.py
│   ├── test_metadata.py
│   ├── test_generator.py
│   ├── test_rss.py
│   └── test_cli.py
├── pyproject.toml
├── CHANGELOG.md
├── README.md
├── LICENSE
├── CLAUDE.md
└── .gitignore
```

## Data Models

### Episode (dataclass)

Represents one MP3 file's extracted metadata:

- `title: str` — from ID3 TIT2
- `artist: str` — from ID3 TPE1
- `album: str` — from ID3 TALB
- `date: datetime.date` — from ID3 TDRC/TYER
- `duration: float` — audio duration in seconds
- `track_number: int | None` — from ID3 TRCK
- `description: str` — from ID3 comment frame
- `cover_art_path: str | None` — extracted cover art file path (if APIC present)
- `filename: str` — original MP3 filename

### Site (dataclass)

Parsed from `site.md` frontmatter in the input directory:

- `title: str` — podcast name
- `author: str` — podcast author/host
- `description: str` — podcast description
- `language: str` — e.g. "en"
- `link: str` — podcast website URL
- `cover_image: str | None` — path to podcast cover image

### site.md format

```markdown
---
title: My Podcast
author: Jane Doe
description: A podcast about interesting things
language: en
link: https://mypodcast.example.com
cover_image: cover.jpg
---

Optional body text (unused in v0.1.0, reserved for future use).
```

## Pipeline

```
cli.py  →  generator.py (orchestrator)
               ├── metadata.py  → reads site.md → Site
               ├── parser.py    → reads *.mp3  → list[Episode]
               ├── sorts episodes by date (newest first)
               ├── renders index.html via Jinja2
               ├── renders feed.xml via Jinja2
               ├── copies style.css + player.js
               └── copies MP3 files + cover art to output/
```

Single-pass, full rebuild each run. No caching or incremental builds in v0.1.0.

## CLI Interface

```
richard <input-dir> --output <output-dir>
```

- `input-dir` (positional, required): directory containing MP3 files and `site.md`
- `--output` / `-o` (optional, default `./output`): where to write the generated site

## Generated Website

### HTML (index.html)

- Semantic HTML5: `<main>`, `<article>`, `<header>`, `<footer>`, `<time>`
- Episode list sorted newest-first
- Each episode card shows: title, date, duration, description
- Play button on each episode to load it into the player
- Mobile-first responsive layout

### CSS (style.css)

- Minimal, lightweight — no framework
- Clean typography, readable on all screen sizes
- Mobile-first with media queries for larger screens
- Sticky player styling at viewport bottom

### JavaScript (player.js)

- Unobtrusive — no inline scripts, attaches via event listeners
- Manages a single `<audio>` element
- Clicking an episode replaces the current track immediately and starts playback
- Shows: current episode title, play/pause toggle, progress bar, elapsed/total time
- Full-width sticky bar fixed to viewport bottom

### RSS Feed (feed.xml)

- Valid RSS 2.0
- iTunes namespace for podcast portal compatibility (Spotify, Apple Podcasts)
- `<channel>` populated from site.md metadata
- `<item>` per episode with `<enclosure>` tags for MP3 files
- Episode metadata: title, description, date, duration, author

## Rules & Conventions

- Virtual environment mandatory — never use system Python
- No "Co-Authored-By" in commit messages
- Single Claude Code attribution line at bottom of README
- CLAUDE.md and .claude/ committed to repository
- README.md serves as primary documentation
- CHANGELOG.md follows keepachangelog.com format, semver starting at 0.1.0
- Never push to remote without explicit user permission
- Generated output is vanilla HTML, CSS, JS — no frameworks
- Solid test coverage required

## Versioning

- Semantic versioning, starting at 0.1.0
- CHANGELOG.md per keepachangelog.com
- Target: v0.1.0 covers the full feature set described in this spec
