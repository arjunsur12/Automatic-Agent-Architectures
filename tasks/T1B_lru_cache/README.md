# Task T1B: LRU Cache

Implement an LRU (Least Recently Used) cache class with the following API:

```python
class LRUCache:
    def __init__(self, capacity: int) -> None: ...
    def get(self, key: int) -> int: ...   # returns -1 if not found
    def put(self, key: int, value: int) -> None: ...
```

## Semantics

- `capacity` is the maximum number of entries in the cache. Capacity is `>= 1`.
- `get(key)` returns the value if the key exists, else `-1`. A successful `get` marks the entry as most recently used.
- `put(key, value)` inserts or updates the entry. If the key is new and the cache is at capacity, evict the least recently used entry to make room. Any `put` marks the entry as most recently used.
- "Most recently used" order is determined by the last access (get or put) of that key.

## Performance requirements

Both `get` and `put` must run in **average O(1)** time. The grader includes a performance test: 100,000 mixed operations must complete in under 2 seconds.

## Examples

```python
c = LRUCache(2)
c.put(1, 100)
c.put(2, 200)
c.get(1)        # returns 100, now order is [2, 1] with 1 most recent
c.put(3, 300)   # evicts 2, order is [1, 3]
c.get(2)        # returns -1
c.put(4, 400)   # evicts 1, order is [3, 4]
c.get(1)        # returns -1
c.get(3)        # returns 300
c.get(4)        # returns 400
```

## Where to implement

Implement `LRUCache` in `src/lru.py`. Do not change the class signature.

## How to verify

```
python -m pytest tests/test_visible.py -v
```

## Constraints

- Python 3 standard library only (`collections.OrderedDict` is allowed)
- One class, one file
- No print statements in the final solution
