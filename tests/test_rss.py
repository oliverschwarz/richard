from datetime import date

from richard.rss import format_duration, format_pub_date


def test_format_duration_short():
    assert format_duration(65.0) == "00:01:05"


def test_format_duration_with_hours():
    assert format_duration(3661.0) == "01:01:01"


def test_format_duration_zero():
    assert format_duration(0.0) == "00:00:00"


def test_format_duration_large():
    assert format_duration(7200.0) == "02:00:00"


def test_format_pub_date():
    result = format_pub_date(date(2026, 3, 20))
    assert "20 Mar 2026" in result
    assert "GMT" in result


def test_format_pub_date_format():
    result = format_pub_date(date(2026, 1, 5))
    assert "05 Jan 2026" in result
