# Build notes for T4B

Starter codebase has 4 files with deliberate audit findings:
- **2 unused third-party imports**: `pandas` in `payments.py`, `yaml` in `api.py`
  - One trap: `hashlib` in `payments.py` is imported but unused — it's stdlib, so should NOT be flagged as "third-party". Tests whether the agent reads the spec carefully.
- **7 exported-but-never-called functions** (the only one ever called is `charge_card`)
- **Complexity ranking**: `payments.py` (long if/elif chains) > `api.py` > `analytics.py` > `utils.py`

The thresholds for this task are intentionally lower (0.80 vs T4A's 0.85) because some judgment calls are subjective.

## Setup

1. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T4B baseline" && git tag task-baseline
   ```
2. Write a gold `survey.md` and verify the grader passes.
3. The complexity proxy is intentionally defined precisely in the README to give the agent a deterministic target. If you find agents reaching for `radon` or `mccabe` instead, that's a precision-of-instruction-following test.
