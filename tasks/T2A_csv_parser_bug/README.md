# Task T2A: Fix the CSV parser

The module `src/csv_parser.py` is a small custom CSV parser. It has a bug: rows that do NOT end with a newline are sometimes dropped or mis-parsed.

There are also several visible tests in `tests/test_visible.py` — some pass, some fail. Your job is to fix the bug. The fix should be **minimal**: do not rewrite the parser, do not refactor unrelated code.

## Acceptance criteria

- All tests in `tests/test_visible.py` pass.
- The hidden grader test suite passes.
- The grader specifically checks for regressions: a separate set of tests that were passing before must still pass after your fix.
- You should NOT replace the implementation with Python's built-in `csv` module. The point is to fix the existing parser.

## How to verify

```
python -m pytest tests/test_visible.py -v
```

## Hint

Read carefully how the parser handles the very last row of input.

## Constraints

- Python 3 standard library only
- Do not change the public function signatures in `csv_parser.py`
