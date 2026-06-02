# Task T2B: Fix the date-handling bug

The package `src/dateutils/` provides utilities for working with dates and timezones. There is a bug: some functions silently drop timezone information, causing comparisons to return wrong results around DST transitions.

The bug spans **two files**. Find and fix both.

## Acceptance criteria

- All tests in `tests/test_visible.py` pass.
- The hidden grader test suite passes.
- Existing regression tests must continue to pass.
- The fix should preserve the existing public API.

## How to verify

```
python -m pytest tests/test_visible.py -v
```

## Hint

- Run the visible tests first to see what's broken.
- The failure pattern involves naive (timezone-unaware) datetime objects being compared with aware ones, or being converted in ways that lose offset information.

## Constraints

- Python 3 standard library only (`datetime`, `zoneinfo` are allowed)
- Do not change the public function signatures
