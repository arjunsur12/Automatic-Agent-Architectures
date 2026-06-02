# Build notes for T2B

Two bugs, two files:

1. **`parse.py`** — `parse_iso` returns naive datetimes when no offset is given. Fix: attach `timezone.utc` to naive results.
2. **`compare.py`** — `is_same_instant` compares wall-clock components, not the UTC-equivalent instant. Fix: compare the `astimezone(timezone.utc)` representations or simply `a == b` (Python's `==` on aware datetimes does UTC comparison).

## Reference fixes (do NOT commit)

```python
# parse.py
def parse_iso(s):
    s = s.strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt

# compare.py
def is_same_instant(a, b):
    if a.tzinfo is None or b.tzinfo is None:
        raise ValueError("Both datetimes must be timezone-aware")
    return a == b  # Python compares aware datetimes by UTC equivalent
```

## Setup

1. `pip install pytest pytest-json-report tzdata` (zoneinfo data needed on some systems)
2. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T2B baseline (buggy)" && git tag task-baseline
   ```
3. Verify the starter fails the expected tests. This task is harder than T2A because the bug spans two files.
