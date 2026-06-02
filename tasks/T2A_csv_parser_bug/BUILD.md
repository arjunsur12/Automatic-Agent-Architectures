# Build notes for T2A

The bug is in `csv_parser.py`: after the main while-loop, the final row is never flushed when input doesn't end with `\n`. The intended fix is a few lines at the end of `parse_csv` that, if there's any in-progress data, append it as the last row.

## Reference solution (do NOT commit inside starter/)

```python
# At the end of parse_csv, before returning:
if current_field or current_row or in_quotes:
    current_row.append(''.join(current_field))
    rows.append(current_row)
```

## Setup

1. `pip install pytest pytest-json-report`
2. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T2A baseline (buggy)" && git tag task-baseline
   ```
3. Verify the buggy starter fails the expected tests (`pytest tests/test_visible.py -v` should show 5 pass, 3 fail).
4. Apply the reference fix in a separate clone and verify all visible + hidden tests pass.
