from pathlib import Path

import pytest
from mutagen.id3 import COMM, TALB, TDRC, TIT2, TPE1, TRCK, TXXX
from mutagen.mp3 import MP3


def _create_minimal_mp3(path: Path) -> None:
    """Create a minimal valid MP3 file with multiple frames for mutagen."""
    # MPEG1 Layer 3, 128kbps, 44100Hz, Joint Stereo
    # Frame header bytes: FF FB 90 00
    frame_header = b"\xff\xfb\x90\x00"
    # Frame size at 128kbps/44100Hz = 417 bytes total (header + 413 body)
    frame_body = b"\x00" * 413
    frame = frame_header + frame_body
    # Write enough frames for mutagen to sync (needs at least 2)
    path.write_bytes(frame * 4)


def create_tagged_mp3(
    path: Path,
    title: str = "Test Episode",
    artist: str = "Test Artist",
    album: str = "Test Podcast",
    year: str = "2026",
    track: str = "1",
    comment: str = "A test episode description",
) -> Path:
    """Create a minimal MP3 file with ID3 tags."""
    _create_minimal_mp3(path)
    audio = MP3(path)
    audio.add_tags()
    audio.tags.add(TIT2(encoding=3, text=[title]))
    audio.tags.add(TPE1(encoding=3, text=[artist]))
    audio.tags.add(TALB(encoding=3, text=[album]))
    audio.tags.add(TDRC(encoding=3, text=[year]))
    audio.tags.add(TRCK(encoding=3, text=[track]))
    audio.tags.add(COMM(encoding=3, lang="eng", desc="", text=[comment]))
    audio.save()
    return path


def create_ffmpeg_tagged_mp3(
    path: Path,
    title: str = "Test Episode",
    artist: str = "Test Artist",
    album: str = "Test Podcast",
    year: str = "2026",
    track: str = "1",
    description: str = "An ffmpeg-style description",
) -> Path:
    """Create an MP3 with TXXX:description (ffmpeg-style metadata)."""
    _create_minimal_mp3(path)
    audio = MP3(path)
    audio.add_tags()
    audio.tags.add(TIT2(encoding=3, text=[title]))
    audio.tags.add(TPE1(encoding=3, text=[artist]))
    audio.tags.add(TALB(encoding=3, text=[album]))
    audio.tags.add(TDRC(encoding=3, text=[year]))
    audio.tags.add(TRCK(encoding=3, text=[track]))
    audio.tags.add(TXXX(encoding=3, desc="description", text=[description]))
    audio.save()
    return path


@pytest.fixture
def sample_mp3(tmp_path: Path) -> Path:
    return create_tagged_mp3(tmp_path / "episode01.mp3")


@pytest.fixture
def episodes_dir(tmp_path: Path) -> Path:
    """Create a directory with multiple tagged MP3 files."""
    create_tagged_mp3(
        tmp_path / "ep01.mp3",
        title="First Episode",
        artist="Host",
        album="My Podcast",
        year="2026-01-01",
        track="1",
        comment="The first episode",
    )
    create_tagged_mp3(
        tmp_path / "ep02.mp3",
        title="Second Episode",
        artist="Host",
        album="My Podcast",
        year="2026-02-15",
        track="2",
        comment="The second episode",
    )
    create_tagged_mp3(
        tmp_path / "ep03.mp3",
        title="Third Episode",
        artist="Host",
        album="My Podcast",
        year="2026-03-20",
        track="3",
        comment="The third episode",
    )
    return tmp_path
