"""utils — mixed helpers. Some date stuff lives here that shouldn't."""

import re
from datetime import date, datetime, timedelta


# ---- string helpers ----

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def truncate(text: str, max_len: int, suffix: str = "...") -> str:
    if len(text) <= max_len:
        return text
    return text[:max_len - len(suffix)] + suffix


# ---- collection helpers ----

def chunked(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


def deduplicate(items):
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


# ---- date helpers (TO BE EXTRACTED) ----

def parse_date(s: str) -> date:
    """Parse YYYY-MM-DD."""
    return datetime.strptime(s, "%Y-%m-%d").date()


def format_date(d: date) -> str:
    """Format as YYYY-MM-DD."""
    return d.strftime("%Y-%m-%d")


def days_between(a: date, b: date) -> int:
    """Whole days from a to b."""
    return (b - a).days


def is_weekend(d: date) -> bool:
    return d.weekday() >= 5


def next_business_day(d: date) -> date:
    nxt = d + timedelta(days=1)
    while is_weekend(nxt):
        nxt += timedelta(days=1)
    return nxt
