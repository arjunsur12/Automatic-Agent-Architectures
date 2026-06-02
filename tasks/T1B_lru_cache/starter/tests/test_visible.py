"""Visible tests for T1B."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from lru import LRUCache


def test_basic_put_get():
    c = LRUCache(2)
    c.put(1, 100)
    assert c.get(1) == 100


def test_get_missing_returns_minus_one():
    c = LRUCache(2)
    assert c.get(99) == -1


def test_eviction_basic():
    c = LRUCache(2)
    c.put(1, 100)
    c.put(2, 200)
    c.put(3, 300)  # evicts 1
    assert c.get(1) == -1
    assert c.get(2) == 200
    assert c.get(3) == 300


def test_get_marks_recent():
    c = LRUCache(2)
    c.put(1, 100)
    c.put(2, 200)
    c.get(1)  # 1 is now MRU
    c.put(3, 300)  # should evict 2, not 1
    assert c.get(1) == 100
    assert c.get(2) == -1
    assert c.get(3) == 300


def test_update_existing_key():
    c = LRUCache(2)
    c.put(1, 100)
    c.put(1, 101)  # update, not insert
    c.put(2, 200)
    c.put(3, 300)  # should evict 1 (least recently used)
    assert c.get(1) == -1
    assert c.get(2) == 200
    assert c.get(3) == 300


def test_capacity_one():
    c = LRUCache(1)
    c.put(1, 100)
    c.put(2, 200)
    assert c.get(1) == -1
    assert c.get(2) == 200
