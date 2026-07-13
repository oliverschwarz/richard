from datetime import date
from pathlib import Path

from mutagen.mp3 import MP3

from richard.models import Episode


def _parse_date(date_str: str) -> date:
    """Parse a date string from ID3 tags. Handles YYYY and YYYY-MM-DD formats."""
    text = str(date_str).strip()
    if len(text) == 4:
        return date(int(text), 1, 1)
    parts = text.split("-")
    return date(int(parts[0]), int(parts[1]), int(parts[2]))


def parse_episode(path: Path) -> Episode:
    """Extract ID3 tags from an MP3 file and return an Episode."""
    audio = MP3(path)
    tags = audio.tags

    title = str(tags.get("TIT2", path.stem))
    artist = str(tags.get("TPE1", "Unknown"))
    album = str(tags.get("TALB", ""))

    date_tag = tags.get("TDRC") or tags.get("TYER")
    episode_date = _parse_date(str(date_tag)) if date_tag else date(1970, 1, 1)

    track_tag = tags.get("TRCK")
    track_number = None
    if track_tag:
        track_text = str(track_tag).split("/")[0]
        track_number = int(track_text) if track_text.isdigit() else None

    description = ""
    txxx_desc = tags.get("TXXX:description")
    if txxx_desc:
        description = str(txxx_desc)
    else:
        for key in tags:
            if key.startswith("COMM"):
                description = str(tags[key])
                break
        # Fall back to the non-standard TXXX:comment frame that some
        # taggers (e.g. Logic Pro) write instead of a real COMM frame.
        if not description:
            txxx_comment = tags.get("TXXX:comment")
            if txxx_comment:
                description = str(txxx_comment)

    cover_art_data = None
    cover_art_mime = None
    for key in tags:
        if key.startswith("APIC"):
            cover_art_data = tags[key].data
            cover_art_mime = tags[key].mime
            break

    return Episode(
        title=title,
        artist=artist,
        album=album,
        date=episode_date,
        duration=audio.info.length,
        filename=path.name,
        file_size=path.stat().st_size,
        track_number=track_number,
        description=description,
        cover_art_data=cover_art_data,
        cover_art_mime=cover_art_mime,
    )


def parse_episodes(directory: Path) -> list[Episode]:
    """Parse all MP3 files in a directory, sorted by date (newest first)."""
    episodes = []
    for mp3_path in sorted(directory.glob("*.mp3")):
        episodes.append(parse_episode(mp3_path))
    episodes.sort(key=lambda ep: (ep.date, ep.track_number or 0), reverse=True)
    return episodes
