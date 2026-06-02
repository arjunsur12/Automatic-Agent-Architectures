"""Tests for textkit. These all use process_text — they should pass after renaming."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from textkit import process_text, tokenize
from textkit.pipeline import basic_pipeline, bulk_clean


def test_process_basic():
    assert process_text("  Hello   World  ") == "hello world"


def test_process_no_lower():
    assert process_text("Hello World", lowercase=False) == "Hello World"


def test_process_tokens():
    assert process_text("Hello, World!", tokens=True) == ["hello", "world"]


def test_pipeline_basic():
    assert basic_pipeline("First. Second. Third.") == ["First", "Second", "Third"]


def test_bulk():
    assert bulk_clean(["  a ", "", " b "]) == ["a", "b"]


def test_tokenize_standalone():
    assert tokenize("one two three") == ["one", "two", "three"]
