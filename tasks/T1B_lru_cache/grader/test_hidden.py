"""Hidden tests for T1B grader."""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "src"))

from lru import LRUCache


def test_put_marks_recent_on_update():
    c = LRUCache(3)
    c.put(1, 100)
    c.put(2, 200)
    c.put(3, 300)
    c.put(1, 101)  # update 1, now order is [2, 3, 1]
    c.put(4, 400)  # evicts 2
    assert c.get(2) == -1
    assert c.get(1) == 101
    assert c.get(3) == 300
    assert c.get(4) == 400


def test_get_on_empty():
    c = LRUCache(5)
    assert c.get(1) == -1


def test_repeated_put_same_key():
    c = LRUCache(2)
    for v in range(100):
        c.put(1, v)
    assert c.get(1) == 99
    # Cache should still only have one entry
    c.put(2, 200)
    c.put(3, 300)  # evicts 1
    assert c.get(1) == -1


def test_alternating_pattern():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    for _ in range(50):
        assert c.get(1) == 1
        assert c.get(2) == 2
    c.put(3, 3)  # should evict whichever was less recently accessed
    # 2 was last gotten so 1 should be evicted
    assert c.get(1) == -1
    assert c.get(2) == 2
    assert c.get(3) == 3


def test_large_capacity():
    c = LRUCache(10000)
    for i in range(10000):
        c.put(i, i * 2)
    for i in range(10000):
        assert c.get(i) == i * 2


def test_performance_100k_ops():
    c = LRUCache(1000)
    start = time.perf_counter()
    for i in range(50000):
        c.put(i, i)
    for i in range(50000):
        c.get(i % 1000)
    elapsed = time.perf_counter() - start
    assert elapsed < 2.0, f"Performance test took {elapsed:.2f}s (expected < 2s)"


def test_eviction_returns_minus_one():
    c = LRUCache(1)
    c.put(1, 100)
    c.put(2, 200)
    assert c.get(1) == -1
    assert c.get(2) == 200
    c.put(3, 300)
    assert c.get(2) == -1
    assert c.get(3) == 300


def test_zero_value_distinct_from_missing():
    c = LRUCache(2)
    c.put(1, 0)
    assert c.get(1) == 0
    assert c.get(99) == -1


def test_negative_value():
    c = LRUCache(2)
    c.put(1, -5)
    assert c.get(1) == -5


def test_get_then_put_same_key():
    c = LRUCache(2)
    c.put(1, 100)
    c.put(2, 200)
    c.get(1)  # mark 1 as MRU
    c.put(1, 101)  # update; 1 remains MRU
    c.put(3, 300)  # should evict 2
    assert c.get(2) == -1
    assert c.get(1) == 101
    assert c.get(3) == 300
