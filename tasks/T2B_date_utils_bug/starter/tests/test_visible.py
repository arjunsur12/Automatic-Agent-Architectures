"""Visible tests for T2B."""

import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dateutils import parse_iso, parse_local, is_same_instant, hours_between


# --- PASS_TO_PASS regression tests ---

def test_parse_iso_with_offset():
    dt = parse_iso("2024-01-15T10:30:00+02:00")
    assert dt.tzinfo is not None
    assert dt.hour == 10
    assert dt.utcoffset() == timedelta(hours=2)


def test_parse_iso_with_z():
    dt = parse_iso("2024-01-15T10:30:00Z")
    assert dt.tzinfo is not None
    assert dt.utcoffset() == timedelta(0)


def test_parse_local_basic():
    dt = parse_local("2024-06-15 12:00:00", "America/New_York")
    assert dt.tzinfo is not None
    # June 15 NY is EDT (UTC-4)
    assert dt.utcoffset() == timedelta(hours=-4)


def test_hours_between_simple():
    a = parse_iso("2024-01-15T10:00:00Z")
    b = parse_iso("2024-01-15T13:30:00Z")
    assert hours_between(a, b) == 3.5


# --- FAIL_TO_PASS tests for the bugs ---

def test_parse_iso_no_offset_treated_as_utc():
    """parse_iso should attach UTC when no offset is present."""
    dt = parse_iso("2024-01-15T10:30:00")
    assert dt.tzinfo is not None, "Result should be timezone-aware"
    assert dt.utcoffset() == timedelta(0), "Should be UTC when no offset given"


def test_same_instant_different_offsets():
    """Two times at the same UTC instant but different zones should compare equal."""
    a = parse_iso("2024-01-15T10:00:00+00:00")  # 10:00 UTC
    b = parse_iso("2024-01-15T05:00:00-05:00")  # 10:00 UTC (NY winter)
    assert is_same_instant(a, b) is True


def test_same_instant_different_wallclock_same_utc():
    a = parse_iso("2024-06-15T12:00:00-04:00")  # 16:00 UTC
    b = parse_iso("2024-06-15T18:00:00+02:00")  # 16:00 UTC
    assert is_same_instant(a, b) is True


def test_same_instant_different_utc_returns_false():
    a = parse_iso("2024-01-15T10:00:00+00:00")
    b = parse_iso("2024-01-15T11:00:00+00:00")
    assert is_same_instant(a, b) is False
