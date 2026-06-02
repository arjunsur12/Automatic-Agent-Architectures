"""A module that uses the date utilities — must be updated to import from date_utils."""

from utils import parse_date, format_date, days_between, next_business_day


def summarize_period(start: str, end: str) -> dict:
    s = parse_date(start)
    e = parse_date(end)
    return {
        "start": format_date(s),
        "end": format_date(e),
        "days": days_between(s, e),
        "next_business": format_date(next_business_day(e)),
    }
