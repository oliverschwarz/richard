from datetime import date, datetime, timezone
from email.utils import format_datetime


def format_duration(seconds: float) -> str:
    """Format duration in seconds as HH:MM:SS for iTunes."""
    total = int(seconds)
    hours, remainder = divmod(total, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def format_pub_date(d: date) -> str:
    """Format a date as RFC 822 for RSS pubDate."""
    dt = datetime(d.year, d.month, d.day, tzinfo=timezone.utc)
    return format_datetime(dt, usegmt=True)
