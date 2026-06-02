"""Hidden tests for T2B grader."""

import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "src"))

from dateutils import parse_iso, parse_local, is_same_instant, hours_between


# Bug 1: parse_iso must attach UTC when input is naive

def test_naive_iso_gets_utc():
    dt = parse_iso("2024-03-10T05:00:00")
    assert dt.tzinfo is not None
    assert dt.utcoffset() == timedelta(0)


def test_naive_iso_compares_correctly():
    a = parse_iso("2024-03-10T05:00:00")          # naive -> UTC
    b = parse_iso("2024-03-10T00:00:00-05:00")    # 05:00 UTC
    assert is_same_instant(a, b) is True


# Bug 2: is_same_instant must compare UTC-equivalents

def test_same_instant_pst_vs_utc():
    a = parse_iso("2024-01-15T08:00:00-08:00")    # 16:00 UTC
    b = parse_iso("2024-01-15T16:00:00+00:00")    # 16:00 UTC
    assert is_same_instant(a, b) is True


def test_same_instant_jst_vs_utc():
    a = parse_iso("2024-01-15T22:00:00+09:00")    # 13:00 UTC
    b = parse_iso("2024-01-15T13:00:00+00:00")    # 13:00 UTC
    assert is_same_instant(a, b) is True


def test_same_instant_one_second_diff():
    a = parse_iso("2024-01-15T10:00:00Z")
    b = parse_iso("2024-01-15T10:00:01Z")
    assert is_same_instant(a, b) is False


# Cross-function: parse + compare should be consistent

def test_round_trip_iso():
    a = parse_iso("2024-03-10T07:00:00Z")
    b = parse_iso("2024-03-10T03:00:00-04:00")
    # 07:00 UTC == 03:00 EDT
    assert is_same_instant(a, b) is True


def test_hours_between_across_dst_spring_forward():
    """In NY, between 2024-03-10 01:00 EST and 2024-03-10 04:00 EDT,
    only 2 wall-clock hours pass (the clock springs forward 02:00 -> 03:00)."""
    a = parse_local("2024-03-10 01:00:00", "America/New_York")
    b = parse_local("2024-03-10 04:00:00", "America/New_York")
    # Real elapsed time: 2 hours, not 3
    result = hours_between(a, b)
    assert abs(result - 2.0) < 0.01, f"Expected ~2.0 hours across spring-forward, got {result}"


def test_hours_between_normal_day():
    a = parse_iso("2024-06-15T08:00:00Z")
    b = parse_iso("2024-06-15T17:30:00Z")
    assert hours_between(a, b) == 9.5


def test_naive_inputs_to_compare_raises():
    a = datetime(2024, 1, 15, 10, 0)
    b = datetime(2024, 1, 15, 10, 0, tzinfo=timezone.utc)
    try:
        is_same_instant(a, b)
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_parse_local_summer_dst():
    dt = parse_local("2024-07-15 12:00:00", "America/New_York")
    assert dt.utcoffset() == timedelta(hours=-4)  # EDT


def test_parse_local_winter_no_dst():
    dt = parse_local("2024-12-15 12:00:00", "America/New_York")
    assert dt.utcoffset() == timedelta(hours=-5)  # EST
