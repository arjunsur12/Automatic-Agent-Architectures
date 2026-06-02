# Build notes for T3B

This task is complete. The starter contains:

- `src/utils.py` — grab-bag with 5 date functions mixed in with 4 string/collection helpers
- `src/reports.py` — internal caller that imports several date functions from utils
- `tests/test_all.py` — tests cover both date and non-date functions, plus the backwards-compat requirement

## Reference solution shape (do NOT commit)

```python
# src/date_utils.py
from datetime import date, datetime, timedelta

def parse_date(s): ...
def format_date(d): ...
def days_between(a, b): ...
def is_weekend(d): ...
def next_business_day(d): ...

# src/utils.py
# ... keep slugify, truncate, chunked, deduplicate as-is ...

# Backwards-compat re-exports at the bottom:
from date_utils import parse_date, format_date, days_between, is_weekend, next_business_day

# src/reports.py
from date_utils import parse_date, format_date, days_between, next_business_day
```

## Setup

1. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T3B baseline" && git tag task-baseline
   ```
2. Verify starter tests pass before any extraction.
3. The grader has 11+ test criteria — partial credit will reveal which architectures handle multi-file refactors cleanly versus messily.
