from dataclasses import dataclass
from datetime import date


@dataclass
class Episode:
    title: str
    artist: str
    album: str
    date: date
    duration: float
    filename: str
    file_size: int = 0
    track_number: int | None = None
    description: str = ""
    cover_art_path: str | None = None
    cover_art_data: bytes | None = None
    cover_art_mime: str | None = None


@dataclass
class Site:
    title: str
    author: str
    description: str
    language: str
    link: str
    cover_image: str | None = None
    license: str = ""
    license_url: str = ""
