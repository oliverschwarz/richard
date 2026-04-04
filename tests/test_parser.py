from datetime import date
from pathlib import Path

from richard.parser import parse_episode, parse_episodes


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


def test_parse_episodes_empty_dir(tmp_path: Path):
    episodes = parse_episodes(tmp_path)
    assert episodes == []


def test_parse_episode_no_cover_art(sample_mp3: Path):
    episode = parse_episode(sample_mp3)
    assert episode.cover_art_path is None
