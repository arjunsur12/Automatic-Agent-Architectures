# Task T3A: Rename a public API

The package `src/textkit/` contains a small text-processing library. The function `process_text` is used throughout the codebase, the tests, and the docs. It needs to be renamed to `transform_text`.

## Acceptance criteria

1. The function is renamed from `process_text` to `transform_text` everywhere — its definition, all internal callers, all test files, and `src/textkit/__init__.py`'s public export.
2. The function's behavior is unchanged. All existing tests pass.
3. No file may contain the string `process_text` after the change (this is checked by the grader).
4. The grader confirms `from textkit import transform_text` works.

## How to verify

```
python -m pytest tests/ -v
```

## Constraints

- Don't change the function's signature, docstring (other than swapping the name), or behavior.
- Don't add backwards-compatibility aliases. The grader will fail if `process_text` is still present anywhere in `src/` or `tests/`.
