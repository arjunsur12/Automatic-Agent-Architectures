"""Hidden tests for T1A grader. Claude must NOT see these during the run.

The grader copies this into a temp location and runs it against the submitted src/.
"""

import sys
from pathlib import Path

# When run by grade.sh, the working directory is set to a tmpdir containing
# src/ipv4.py copied from the submission.
sys.path.insert(0, str(Path.cwd() / "src"))

from ipv4 import is_valid_ipv4


# Edge cases that go beyond the visible tests

def test_octet_with_plus_sign():
    assert is_valid_ipv4("+1.2.3.4") is False


def test_internal_plus_sign():
    assert is_valid_ipv4("1.+2.3.4") is False


def test_leading_whitespace():
    assert is_valid_ipv4(" 192.168.1.1") is False


def test_trailing_whitespace():
    assert is_valid_ipv4("192.168.1.1 ") is False


def test_trailing_newline():
    assert is_valid_ipv4("192.168.1.1\n") is False


def test_octet_256():
    assert is_valid_ipv4("1.2.3.256") is False


def test_octet_999():
    assert is_valid_ipv4("999.1.1.1") is False


def test_octet_with_hex():
    assert is_valid_ipv4("0x1.0x2.0x3.0x4") is False


def test_double_zero_octet():
    assert is_valid_ipv4("00.0.0.0") is False


def test_zero_followed_by_zero():
    assert is_valid_ipv4("0.0.0.00") is False


def test_only_dots():
    assert is_valid_ipv4("...") is False


def test_trailing_dot():
    assert is_valid_ipv4("1.2.3.4.") is False


def test_leading_dot():
    assert is_valid_ipv4(".1.2.3.4") is False


def test_double_dot():
    assert is_valid_ipv4("1..2.3.4") is False


def test_127_0_0_1():
    assert is_valid_ipv4("127.0.0.1") is True


def test_boundary_255():
    assert is_valid_ipv4("255.255.255.0") is True


def test_octet_too_long_but_valid_value():
    # "001" represents 1 but has leading zeros — should be False
    assert is_valid_ipv4("001.002.003.004") is False


def test_none_like():
    assert is_valid_ipv4("None") is False
