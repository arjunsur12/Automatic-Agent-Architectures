"""Visible tests for T2A.

Some of these tests fail on the current (buggy) implementation. Your job is
to make them all pass, while not breaking the tests that already pass.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from csv_parser import parse_csv


# --- Tests that currently PASS (regression: must keep passing) ---

def test_simple_with_trailing_newline():
    text = "a,b,c\n1,2,3\n"
    assert parse_csv(text) == [["a", "b", "c"], ["1", "2", "3"]]


def test_quoted_field_with_comma():
    text = 'a,"b,c",d\n'
    assert parse_csv(text) == [["a", "b,c", "d"]]


def test_quoted_field_with_escaped_quote():
    text = 'a,"he said ""hi""",b\n'
    assert parse_csv(text) == [["a", 'he said "hi"', "b"]]


def test_quoted_field_with_newline():
    text = '"line1\nline2",b\n'
    assert parse_csv(text) == [["line1\nline2", "b"]]


def test_empty_input():
    assert parse_csv("") == []


# --- Tests that currently FAIL (the bug you need to fix) ---

def test_simple_without_trailing_newline():
    """The final row should still be returned when there's no trailing \\n."""
    text = "a,b,c\n1,2,3"
    assert parse_csv(text) == [["a", "b", "c"], ["1", "2", "3"]]


def test_single_row_no_newline():
    text = "a,b,c"
    assert parse_csv(text) == [["a", "b", "c"]]


def test_single_field_no_newline():
    text = "hello"
    assert parse_csv(text) == [["hello"]]
