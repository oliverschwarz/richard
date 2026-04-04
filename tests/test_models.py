from datetime import date

from richard.models import Episode, Site


def test_episode_creation():
    episode = Episode(
        title="Test Episode",
        artist="Test Artist",
        album="Test Album",
        date=date(2026, 1, 15),
        duration=180.5,
        filename="episode01.mp3",
        track_number=1,
        description="A test episode",
    )
    assert episode.title == "Test Episode"
    assert episode.artist == "Test Artist"
    assert episode.album == "Test Album"
    assert episode.date == date(2026, 1, 15)
    assert episode.duration == 180.5
    assert episode.filename == "episode01.mp3"
    assert episode.track_number == 1
    assert episode.description == "A test episode"
    assert episode.cover_art_path is None


def test_episode_defaults():
    episode = Episode(
        title="Minimal",
        artist="Artist",
        album="Album",
        date=date(2026, 1, 1),
        duration=60.0,
        filename="ep.mp3",
    )
    assert episode.track_number is None
    assert episode.description == ""
    assert episode.cover_art_path is None


def test_site_creation():
    site = Site(
        title="My Podcast",
        author="Jane Doe",
        description="A great podcast",
        language="en",
        link="https://example.com",
        cover_image="cover.jpg",
    )
    assert site.title == "My Podcast"
    assert site.author == "Jane Doe"
    assert site.language == "en"
    assert site.link == "https://example.com"
    assert site.cover_image == "cover.jpg"


def test_site_defaults():
    site = Site(
        title="Podcast",
        author="Author",
        description="Desc",
        language="en",
        link="https://example.com",
    )
    assert site.cover_image is None
