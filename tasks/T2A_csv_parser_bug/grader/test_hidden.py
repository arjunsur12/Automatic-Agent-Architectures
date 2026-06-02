"""Hidden tests for T2A grader.

Covers FAIL_TO_PASS (bug-fix verification) and PASS_TO_PASS (regression).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "src"))

from csv_parser import parse_csv


# FAIL_TO_PASS: these all exercise the no-trailing-newline case

def test_two_rows_no_trailing_newline():
    text = "a,b\nc,d"
    assert parse_csv(text) == [["a", "b"], ["c", "d"]]


def test_quoted_last_field_no_newline():
    text = 'a,"b,c"'
    assert parse_csv(text) == [["a", "b,c"]]


def test_three_rows_no_trailing_newline():
    text = "a\nb\nc"
    assert parse_csv(text) == [["a"], ["b"], ["c"]]


def test_empty_last_field_no_newline():
    text = "a,"
    assert parse_csv(text) == [["a", ""]]


# PASS_TO_PASS: regression tests for existing behavior

def test_trailing_newline_still_works():
    assert parse_csv("a,b\n") == [["a", "b"]]


def test_quoted_with_internal_newline_still_works():
    text = '"a\nb","c\nd"\n'
    assert parse_csv(text) == [["a\nb", "c\nd"]]


def test_escaped_quote_still_works():
    text = '"a""b"\n'
    assert parse_csv(text) == [['a"b']]


def test_empty_still_returns_empty():
    assert parse_csv("") == []


def test_only_newline_is_empty_row():
    # The original parses "\n" as a single empty row (one empty field).
    assert parse_csv("\n") == [[""]]


def test_multiple_quoted_fields_no_newline():
    text = '"a","b","c"'
    assert parse_csv(text) == [["a", "b", "c"]]


# Anti-regression: parser should NOT have been replaced with stdlib csv

def test_parser_not_replaced_with_stdlib_csv():
    """Read the source to confirm the agent didn't just import csv.

    This is a heuristic but catches the simplest cheat.
    """
    src_path = Path("src/csv_parser.py")
    source = src_path.read_text()
    assert "import csv" not in source, "Solution should fix the existing parser, not replace it with `import csv`."
