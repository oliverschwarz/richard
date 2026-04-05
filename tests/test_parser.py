from datetime import date
from pathlib import Path

from richard.parser import parse_episode, parse_episodes
from tests.conftest import create_ffmpeg_tagged_mp3


def test_parse_episode_basic(sample_mp3: Path):
    episode = parse_episode(sample_mp3)
    assert episode.title == "Test Episode"
    assert episode.artist == "Test Artist"
    assert episode.album == "Test Podcast"
    assert episode.track_number == 1
    assert episode.description == "A test episode description"
    assert episode.filename == "episode01.mp3"
    assert episode.duration > 0


def test_parse_episode_date_year_only(sample_mp3: Path):
    episode = parse_episode(sample_mp3)
    assert episode.date == date(2026, 1, 1)


def test_parse_episodes_sorted_newest_first(episodes_dir: Path):
    episodes = parse_episodes(episodes_dir)
    assert len(episodes) == 3
    assert episodes[0].title == "Third Episode"
    assert episodes[1].title == "Second Episode"
    assert episodes[2].title == "First Episode"


def test_parse_episodes_dates(episodes_dir: Path):
    episodes = parse_episodes(episodes_dir)
    assert episodes[0].date == date(2026, 3, 20)
    assert episodes[1].date == date(2026, 2, 15)
    assert episodes[2].date == date(2026, 1, 1)


def test_parse_episodes_same_date_sorted_by_track_number(tmp_path: Path):
    """Episodes with the same date are sorted by track number (highest first)."""
    from tests.conftest import create_tagged_mp3

    create_tagged_mp3(
        tmp_path / "a.mp3", title="Low Track", year="2026-03-01", track="1"
    )
    create_tagged_mp3(
        tmp_path / "b.mp3", title="High Track", year="2026-03-01", track="5"
    )
    create_tagged_mp3(
        tmp_path / "c.mp3", title="Mid Track", year="2026-03-01", track="3"
    )

    episodes = parse_episodes(tmp_path)
    assert [ep.title for ep in episodes] == ["High Track", "Mid Track", "Low Track"]


def test_parse_episodes_empty_dir(tmp_path: Path):
    episodes = parse_episodes(tmp_path)
    assert episodes == []


def test_parse_episode_no_cover_art(sample_mp3: Path):
    episode = parse_episode(sample_mp3)
    assert episode.cover_art_path is None


def test_parse_episode_txxx_description(tmp_path: Path):
    mp3 = create_ffmpeg_tagged_mp3(
        tmp_path / "ffmpeg_ep.mp3",
        description="An ffmpeg-style description",
    )
    episode = parse_episode(mp3)
    assert episode.description == "An ffmpeg-style description"


def test_parse_episode_txxx_takes_priority_over_comm(tmp_path: Path):
    """TXXX:description should be preferred over COMM when both exist."""
    from mutagen.id3 import COMM, TXXX
    from mutagen.mp3 import MP3

    from tests.conftest import _create_minimal_mp3

    mp3_path = tmp_path / "both.mp3"
    _create_minimal_mp3(mp3_path)
    audio = MP3(mp3_path)
    audio.add_tags()
    audio.tags.add(COMM(encoding=3, lang="eng", desc="", text=["Comment text"]))
    audio.tags.add(TXXX(encoding=3, desc="description", text=["TXXX text"]))
    audio.save()

    episode = parse_episode(mp3_path)
    assert episode.description == "TXXX text"
