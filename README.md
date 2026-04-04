# Richard

Richard is a simple static website generator for podcast websites. It reads the ID3 tag data from MP3 files and generates a static HTML page, CSS, JavaScript, and a valid RSS feed.

## Features

- Extracts episode metadata from MP3 ID3 tags (title, artist, album, date, duration, track number, description, cover art)
- Generates a mobile-first, semantic HTML5 podcast page with episodes sorted newest-first
- Full-width sticky audio player at the bottom of the page
- Valid RSS 2.0 feed with iTunes namespace (compatible with Spotify, Apple Podcasts, etc.)
- Self-contained output directory — ready to deploy as-is
- Podcast metadata defined in a simple `site.md` markdown file

## Requirements

- Python 3.10 or higher

## Installation

Always use a virtual environment. Do not install into your system Python.

```bash
git clone https://github.com/your-username/richard.git
cd richard
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

## Usage

### 1. Prepare your content directory

Create a directory with your MP3 files and a `site.md` file:

```
my-podcast/
├── site.md
├── episode-001.mp3
├── episode-002.mp3
└── episode-003.mp3
```

### 2. Create `site.md`

The `site.md` file uses YAML frontmatter to define your podcast metadata:

```markdown
---
title: My Podcast
author: Jane Doe
description: A podcast about interesting things
language: en
link: https://mypodcast.example.com
cover_image: cover.jpg
---
```

| Field | Required | Description |
|-------|----------|-------------|
| `title` | Yes | Podcast name |
| `author` | Yes | Podcast author or host |
| `description` | Yes | Podcast description |
| `link` | Yes | Podcast website URL |
| `language` | No | Language code (default: `en`) |
| `cover_image` | No | Podcast cover image filename |

### 3. ID3 tags

Richard reads the following ID3 tags from each MP3 file:

| Tag | Used for |
|-----|----------|
| TIT2 (Title) | Episode title |
| TPE1 (Artist) | Episode artist/host |
| TALB (Album) | Podcast/album name |
| TDRC/TYER (Date) | Episode date (YYYY or YYYY-MM-DD) |
| TRCK (Track) | Episode number |
| COMM (Comment) | Episode description |
| APIC (Picture) | Episode cover art |

Duration is calculated automatically from the audio data.

### 4. Generate the site

```bash
richard ./my-podcast -o ./output
```

This creates a self-contained static site in `./output/` with:
- `index.html` — the podcast page
- `style.css` — styles
- `player.js` — audio player
- `feed.xml` — RSS feed
- All MP3 files copied over

### CLI options

```
richard <input-dir> [options]

positional arguments:
  input_dir             Directory containing MP3 files and site.md

options:
  -o, --output DIR      Output directory (default: ./output)
  -v, --version         Show version and exit
  -h, --help            Show help and exit
```

## Development

### Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
```

### Run tests

```bash
pytest
```

### Lint and format

```bash
ruff check src/ tests/
ruff format src/ tests/
```

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a list of changes.

## License

MIT

---

This project is created in collaboration with and the help of [Claude Code](https://claude.ai/code).
