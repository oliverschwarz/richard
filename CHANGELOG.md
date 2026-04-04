# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
