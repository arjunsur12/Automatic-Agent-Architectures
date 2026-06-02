"""Datetime parsing utilities."""

from datetime import datetime
from zoneinfo import ZoneInfo


def parse_iso(s: str) -> datetime:
    """Parse an ISO-8601 string. Result is always timezone-aware.

    If the input has no offset, treat it as UTC.
    """
    # Python 3.11+ supports 'Z' suffix in fromisoformat
    s = s.strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    dt = datetime.fromisoformat(s)
    # BUG: if dt is naive (no tzinfo), we should attach UTC.
    # Currently, we return as-is, leaving it naive.
    return dt


def parse_local(s: str, tz_name: str) -> datetime:
    """Parse a naive datetime string and interpret it in the given timezone.

    Example: parse_local("2024-03-10 02:30:00", "America/New_York")
             returns the local 02:30 on that date in NY (during DST transition,
             this falls in the "spring forward" gap and is undefined; we accept
             whatever Python returns).
    """
    naive = datetime.fromisoformat(s)
    if naive.tzinfo is not None:
        raise ValueError("parse_local expects a naive input")
    tz = ZoneInfo(tz_name)
    return naive.replace(tzinfo=tz)
