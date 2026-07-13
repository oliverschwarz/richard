# Richard

Richard is a simple static website generator for podcast websites. It reads the ID3 tag data from MP3 files and generates a static HTML page, CSS, JavaScript, and a valid RSS feed.

## Features

- Extracts episode metadata from MP3 ID3 tags (title, artist, album, date, duration, track number, description, cover art)
- Generates a mobile-first, semantic HTML5 podcast page with episodes sorted newest-first
- Episode numbers displayed from ID3 track tags
- Retro color scheme with automatic light/dark mode (follows system preference)
- Optional imprint and privacy pages rendered from markdown files
- Site footer with legal page links, RSS feed link, and copyright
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

Create a directory with your MP3 files, a `site.md` file, and optionally `imprint.md` and `privacy.md`:

```
my-podcast/
├── site.md
├── imprint.md        (optional — generates imprint.html)
├── privacy.md        (optional — generates privacy.html)
├── episode-001.mp3
├── episode-002.mp3
└── episode-003.mp3
```

#### File naming

MP3 filenames are copied verbatim into the output and become part of each episode's URL in the RSS feed, so they must be URL-safe. Restrict names to the "unreserved" characters defined in [RFC 3986 §2.3](https://www.rfc-editor.org/rfc/rfc3986#section-2.3):

- **lowercase letters `a–z`, digits `0–9`, and the hyphen `-`** as the word separator (kebab-case / "slug")
- **no spaces, umlauts, ampersands, or other punctuation** — these require percent-encoding and break some podcast clients
- **lowercase only** — many web servers are case-sensitive, so `S01E03.mp3` and `s01e03.mp3` are different files once deployed
- **pad episode numbers with leading zeros** (`s01e03`, not `s1e3`) so files sort correctly

Example: `s01e03-die-ki-toolbox.mp3`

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
license: CC BY 4.0 Jane Doe
license_url: https://creativecommons.org/licenses/by/4.0/
---
```

| Field | Required | Description |
|-------|----------|-------------|
| `title` | Yes | Podcast name |
| `author` | Yes | Podcast author or host |
| `description` | Yes | Podcast description |
| `link` | Yes | Podcast website URL |
| `language` | No | Language code (default: `en`) |
| `cover_image` | No | Podcast cover image filename (see below) |
| `license` | No | License text shown in the footer (e.g. `CC BY 4.0 Jane Doe`) |
| `license_url` | No | URL the license text links to |

#### Cover image

The `cover_image` is used in the RSS feed (`<itunes:image>` and `<image>` tags) and is required by most podcast directories. Use a square JPG or PNG, at least 1400x1400 pixels — Apple Podcasts and Spotify both require this minimum size. Place the image file in your content directory alongside the MP3 files.

#### License

The `license` field controls the text shown in the site footer. If omitted, the footer defaults to "© {year} {author}". If `license_url` is also set, the license text becomes a clickable link. For help choosing a license, see [Creative Commons](https://creativecommons.org/choose/) or [Choose a License](https://choosealicense.com/).

### 3. ID3 tags

Richard reads the following ID3 tags from each MP3 file:

| Tag | Used for |
|-----|----------|
| TIT2 (Title) | Episode title |
| TPE1 (Artist) | Episode artist/host |
| TALB (Album) | Podcast/album name |
| TDRC/TYER (Date) | Episode date (`YYYY` or `YYYY-MM-DD`) |
| TRCK (Track) | Episode number |
| COMM / TXXX (Comment) | Episode description |
| APIC (Picture) | Episode cover art |

Duration is calculated automatically from the audio data.

> **Date format:** the date tag must be ISO 8601 — `YYYY` or `YYYY-MM-DD` (year first). Day-first values such as `17-07-2025` (DD-MM-YYYY) are **not** supported and will abort generation. Write `2025-07-17`.

The episode **description** is taken from the first frame present, in this order: `TXXX:description`, then a standard `COMM` (comment) frame, then a non-standard `TXXX:comment` frame (some taggers, e.g. Logic Pro, write comments there).

#### Setting ID3 tags with ffmpeg

Use ffmpeg to tag your MP3 files with the metadata Richard expects. To clear existing tags and set new ones:

```bash
ffmpeg -i input.mp3 -map_metadata -1 -c copy \
  -metadata title="Episode Title" \
  -metadata artist="Host Name" \
  -metadata album="Podcast Name" \
  -metadata date="2026-04-05" \
  -metadata track="3" \
  -metadata description="Episode description" \
  output.mp3
```

The `-map_metadata -1` flag strips all existing tags before applying the new ones.

### 4. Generate the site

```bash
richard ./my-podcast -o ./output
```

This creates a self-contained static site in `./output/` with:
- `index.html` — the podcast page
- `style.css` — styles (retro palette, light/dark mode)
- `player.js` — audio player
- `feed.xml` — RSS feed
- `imprint.html` — imprint page (if `imprint.md` exists)
- `privacy.html` — privacy page (if `privacy.md` exists)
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

### Releasing

Releases follow [Semantic Versioning](https://semver.org/) and are marked with an **annotated** git tag named `vX.Y.Z` (currently with a `-beta` suffix). To cut a release:

1. Bump the version in **both** places (the two formats must stay in sync):
   - `pyproject.toml` → PEP 440 form, e.g. `version = "0.3.4b1"`
   - `src/richard/__init__.py` → display form, e.g. `__version__ = "0.3.4-beta"`
2. Move the `[Unreleased]` changes in `CHANGELOG.md` into a new dated version section.
3. Commit the version bump and changelog.
4. Create an annotated tag whose message mirrors the changelog section:

   ```bash
   git tag -a v0.3.4-beta -m "Richard v0.3.4-beta"
   ```

5. Push the commit and the tag:

   ```bash
   git push && git push --tags
   ```

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a list of changes.

## License

MIT

---

This project is created in collaboration with and the help of [Claude Code](https://claude.ai/code).
