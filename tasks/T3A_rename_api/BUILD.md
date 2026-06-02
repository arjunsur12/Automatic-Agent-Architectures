# Build notes for T3A

This task is complete. The starter package `textkit` has 4 internal files and 1 test file that all reference `process_text`. The agent must rename consistently.

## Files containing `process_text` in starter

- `src/textkit/__init__.py` (import + __all__)
- `src/textkit/core.py` (definition + `process_text_batch` which calls it)
- `src/textkit/pipeline.py` (imports + calls)
- `tests/test_textkit.py` (imports + 4 usages)

Note: `process_text_batch` also contains the substring `process_text`. The grader's grep will flag it. The cleanest fix is to rename it to `transform_text_batch` as well, or the agent must restructure. **This is intentional ambiguity** — see how each architecture handles it. If you want to remove this ambiguity, edit the grader to only fail on standalone `process_text\b` matches.

## Setup

1. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T3A baseline" && git tag task-baseline
   ```
2. Verify the starter's tests pass before any rename (baseline behavior).
3. Apply a manual rename and verify the grader passes.
