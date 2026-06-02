# Build notes for T5B

Starter is essentially empty — just the package skeleton with a stubbed `__main__.py`. The agent builds the whole CLI from scratch per the README spec.

## Setup

1. `pip install pytest pytest-json-report`
2. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T5B baseline" && git tag task-baseline
   ```
3. Write a gold solution (~150 lines) and verify all 20 hidden tests pass.

## Why this task

This is the most "feature-build from a clean spec" task. Four largely independent subcommands — `init`, `add`, `list`, `done`. **Theoretically parallel-friendly**: each subcommand could be built by a separate agent. So this is the cleanest test of whether agent teams (A5) actually exploit parallelism on real coding work.

If A5 wins decisively here while losing on T3 (sequential refactor) and T5A (interdependent endpoint), that's the cleanest possible vindication of the "task decomposability" theory. If A5 doesn't win here, the case for multi-agent on coding work is essentially closed.

## Common implementation pitfalls

These trip up real implementations and will produce interesting partial-credit distributions:
- Forgetting to write `next_id` to the JSON, so ids reset after a restart (some tests detect this)
- Forgetting that exit codes for argparse errors are 2, not 1
- Using `print` for errors instead of `print(..., file=sys.stderr)`
- Implementing `done` as a string match on title instead of id
