# Roadmap

Future plans for Richard, organized by release.

## v0.4 — Open Audio Formats

Richard currently supports MP3 only. This release adds support for open audio formats, bringing feature parity across all supported types.

- **OGG Vorbis** (.ogg) — tag extraction, cover art, duration, RSS enclosures
- **Opus** (.opus) — tag extraction, cover art, duration, RSS enclosures
- **FLAC** (.flac) — tag extraction, cover art, duration, RSS enclosures
- Correct MIME types in RSS feed (`audio/ogg`, `audio/opus`, `audio/flac`)
- Mixed format support within a single podcast (e.g. some episodes MP3, others Opus)

Open format support is the gate to v1.0.

## v1.0 — Stable Release

First stable release. Removes the beta tag and adds Podcasting 2.0 basics.

- **Podcasting 2.0 namespace** — `<podcast:transcript>` tag in RSS feed
- **Transcript support** — detect `.txt` or `.srt` files alongside audio files, copy to output, add download link on episode card
- Stabilize CLI interface and site.md schema

## v1.1 — UX & Discovery

Polish the generated site with features for larger podcasts and better sharing.

- **Pagination** — paginated episode lists for podcasts with many episodes
- **Dark mode** — re-add dark mode support (removed in v0.3.0)
- **Open Graph / social meta tags** — better link previews when sharing episodes
- **Custom theming** — configure colors and fonts via site.md

## v1.2 — Fediverse

Make podcasts first-class citizens of the fediverse.

- **ActivityPub** — podcast as a fediverse actor, followers receive new episodes
- **Podcasting 2.0 extended** — chapters, value tags, and other open podcast features

## Future Ideas

Features that may land in a later release:

- **Search** — full-text search across episodes and transcripts
- **Incremental builds** — only regenerate changed episodes
