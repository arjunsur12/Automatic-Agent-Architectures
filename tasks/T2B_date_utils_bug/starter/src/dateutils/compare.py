"""Datetime comparison utilities."""

from datetime import datetime, timezone


def is_same_instant(a: datetime, b: datetime) -> bool:
    """Return True if a and b refer to the same instant in time.

    Both inputs must be timezone-aware. The function should compare their
    UTC-equivalent moments regardless of the original timezone.
    """
    if a.tzinfo is None or b.tzinfo is None:
        raise ValueError("Both datetimes must be timezone-aware")
    # BUG: This compares wall-clock fields, not the underlying instant.
    # Two times with different tz offsets that point to the same UTC instant
    # will be reported as different.
    return (a.year == b.year and a.month == b.month and a.day == b.day
            and a.hour == b.hour and a.minute == b.minute and a.second == b.second)


def hours_between(a: datetime, b: datetime) -> float:
    """Return the number of hours from a to b (b - a), as a float.

    Both inputs must be timezone-aware. The result must account for DST
    transitions correctly.
    """
    if a.tzinfo is None or b.tzinfo is None:
        raise ValueError("Both datetimes must be timezone-aware")
    delta = b - a
    return delta.total_seconds() / 3600.0
