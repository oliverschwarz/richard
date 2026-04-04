# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
