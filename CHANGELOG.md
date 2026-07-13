# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.4-beta] - 2026-07-13

### Fixed

- RSS feed and HTML pages now escape special characters (`&`, `<`, `>`) in titles and descriptions; previously an `&` in a description produced an invalid feed

### Added

- Episode description now also read from the non-standard `TXXX:comment` frame (written by some taggers such as Logic Pro), after `TXXX:description` and `COMM`

### Changed

- Episode play button restyled: fixed 44px circular touch target with a soft tinted rest state that brightens on hover; the play/pause glyph swap no longer shifts the layout

### Documentation

- README: MP3 filename governance (RFC 3986 URL-safe naming) and clarified that dates must be ISO 8601 (`YYYY` or `YYYY-MM-DD`)

## [0.3.3-beta] - 2026-04-05

### Fixed

- RSS feed: added required `length` attribute to `<enclosure>` tags
- RSS feed: added `<guid>` to each episode item
- RSS feed: added required `<itunes:explicit>` channel tag

## [0.3.2-beta] - 2026-04-05

### Fixed

- Footer license link color now matches other footer links

## [0.3.1-beta] - 2026-04-05

### Added

- Optional `license_url` field in site.md to link the license text

### Changed

- License field no longer requires YAML quotes

## [0.3.0-beta] - 2026-04-05

### Added

- Configurable `license` field in site.md for footer text (CC-BY, copyleft, etc.)
- Cover image documentation in README

### Changed

- Background color toned down to light warm beige (#F5F0E8)

### Removed

- Dark mode (will be revisited in a future release)

## [0.2.2] - 2026-04-05

### Fixed

- Footer width not matching header/content at desktop breakpoint

## [0.2.1] - 2026-04-05

### Fixed

- Page content not matching header/footer width at desktop breakpoint

## [0.2.0] - 2026-04-05

### Added

- Episode number displayed from ID3 track tag (e.g. "Ep. 3")
- Retro color scheme with warm cream, teal, and navy palette
- Automatic light/dark mode following system preference
- Imprint and privacy pages rendered from optional markdown files
- Site footer with navigation links (legal pages, RSS feed, copyright)
- Title links to homepage on all pages
- Shared base template for consistent layout across pages

### Changed

- Episode sorting now uses track number as tiebreaker for same-date episodes
- Replaced minimal gray theme with retro color palette
- Episode list changed from reversed ordered list to unordered list with explicit episode numbers

## [0.1.1] - 2026-04-04

### Fixed

- Episode descriptions now correctly read from `TXXX:description` ID3 frame (ffmpeg-style metadata), with fallback to `COMM` frame
- Player no longer reserves bottom padding when hidden
- `formatTime` in player now handles episodes longer than 60 minutes
- Semantic HTML: player uses `role="region"` instead of `<footer>`

### Added

- Episode cover art displayed as thumbnails in the episode list
- Visual indicator for currently playing episode (highlighted play button)
- Whole episode card is now clickable to start playback
- Focus-visible outlines on all interactive controls (keyboard accessibility)
- Hover state on player play button
- Larger seek bar thumb for better mobile touch targets (18px)
- iOS safe area support for the sticky player

## [0.1.0] - 2026-04-04

### Added

- Static podcast website generation from MP3 files with ID3 tags
- ID3 tag extraction (title, artist, album, date, duration, track number, description, cover art)
- Site metadata via `site.md` with YAML frontmatter
- Semantic HTML5 output with mobile-first responsive design
- Persistent full-width audio player with play/pause, progress bar, and time display
- Valid RSS 2.0 feed with iTunes namespace for podcast portal compatibility
- CLI interface: `richard <input-dir> --output <output-dir>`
- MP3 files and cover art copied to self-contained output directory
