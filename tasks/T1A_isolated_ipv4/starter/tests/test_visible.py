"""Visible tests for T1A. Claude can see these.

The grader runs an additional hidden test suite.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ipv4 import is_valid_ipv4


def test_simple_valid():
    assert is_valid_ipv4("192.168.1.1") is True


def test_all_zeros():
    assert is_valid_ipv4("0.0.0.0") is True


def test_all_max():
    assert is_valid_ipv4("255.255.255.255") is True


def test_leading_zero():
    assert is_valid_ipv4("192.168.01.1") is False


def test_out_of_range():
    assert is_valid_ipv4("256.0.0.0") is False


def test_too_few_octets():
    assert is_valid_ipv4("192.168.1") is False


def test_too_many_octets():
    assert is_valid_ipv4("192.168.1.1.1") is False


def test_internal_whitespace():
    assert is_valid_ipv4("192.168.1. 1") is False


def test_signed():
    assert is_valid_ipv4("192.168.1.-1") is False


def test_empty():
    assert is_valid_ipv4("") is False


def test_non_numeric():
    assert is_valid_ipv4("abc.def.ghi.jkl") is False
