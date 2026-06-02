"""Tests for T3B. These must keep passing through the refactor."""

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

# Backwards-compat: utils must still expose these
from utils import parse_date, format_date, days_between, is_weekend, next_business_day
# Other utils stay where they are
from utils import slugify, truncate, chunked, deduplicate
# Internal callers
from reports import summarize_period


def test_parse_format_roundtrip():
    assert format_date(parse_date("2024-03-15")) == "2024-03-15"


def test_days_between():
    assert days_between(date(2024, 1, 1), date(2024, 1, 31)) == 30


def test_is_weekend():
    assert is_weekend(date(2024, 3, 9)) is True   # Saturday
    assert is_weekend(date(2024, 3, 11)) is False  # Monday


def test_next_business_day_weekend():
    # Friday -> Monday
    assert next_business_day(date(2024, 3, 8)) == date(2024, 3, 11)


def test_slugify_still_works():
    assert slugify("Hello World!") == "hello-world"


def test_truncate_still_works():
    assert truncate("hello world", 8) == "hello..."


def test_chunked_still_works():
    assert list(chunked([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]


def test_deduplicate_still_works():
    assert deduplicate([1, 2, 1, 3, 2]) == [1, 2, 3]


def test_summarize_period():
    result = summarize_period("2024-03-01", "2024-03-08")
    assert result["days"] == 7
    assert result["next_business"] == "2024-03-11"
