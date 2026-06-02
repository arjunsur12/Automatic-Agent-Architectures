# Runner contract

The runner is a script (Python or Bash) that executes one trial: a single (architecture, task, seed) triple. You will build this. This document defines what it MUST do, so that the rest of the benchmark works.

## Inputs

```
runner.py --arch A2 --task T2A_csv_parser_bug --seed 1 --max-wall-seconds 1200
```

## Steps the runner performs

### 1. Reset task state

```bash
cd tasks/T2A_csv_parser_bug/starter
git clean -fdx
git reset --hard task-baseline    # tag set when the task was authored
```

Each task's `starter/` is its own git repo (init it once when authoring the task, tag the clean state as `task-baseline`).

### 2. Install architecture-specific files

- For A6 (Nelson): copy a vendored Nelson clone into `starter/.claude/skills/nelson/`
- For A2/A3: ensure `starter/plans/` directory exists
- Otherwise: nothing

### 3. Compose the prompt

Read `tasks/T2A_csv_parser_bug/README.md` (the task description Claude sees), substitute it into the architecture's prompt template from `docs/architectures.md`.

### 4. Launch Claude Code

```bash
cd starter/
{{env_vars}} timeout {{max_wall_seconds}} claude -p "{{prompt}}" \
  {{architecture_flags}} \
  > ../run.stdout.json 2> ../run.stderr.log
```

Capture exit code separately. If timeout, mark `failure_mode: "timeout"`.

### 5. Run the grader

```bash
cd ../grader
bash grade.sh ../starter > ../grade.json
```

`grade.sh` must write JSON to stdout with this schema:

```json
{
  "passed": true|false,
  "criteria": [
    {"name": "test_basic_parsing", "passed": true},
    {"name": "test_quoted_fields", "passed": false, "detail": "AssertionError: ..."}
  ],
  "score": 0.83,
  "total_criteria": 6,
  "passed_criteria": 5
}
```

### 6. Extract metrics from Claude Code output

From `run.stdout.json`, pull:
- `usage.input_tokens`
- `usage.output_tokens`
- `usage.cache_creation_input_tokens`
- `usage.cache_read_input_tokens`
- `total_cost_usd`
- `num_turns`
- `duration_ms`
- `session_id`

(Schema: see `claude -p --output-format json` documentation.)

For A4/A5/A6 where subagents/teammates spawn additional sessions, you'll need to crawl `~/.claude/projects/<project-id>/*.jsonl` and aggregate. Nelson ships a `count-tokens.py` that does this — borrow it.

### 7. Emit result.json

```json
{
  "trial_id": "A2_T2A_seed1_20260101_034000",
  "architecture": "A2",
  "task": "T2A_csv_parser_bug",
  "seed": 1,
  "started_at": "2026-01-01T03:40:00Z",
  "wall_clock_seconds": 412,
  "claude_session_ids": ["..."],
  "tokens": {
    "input": 12483,
    "output": 4291,
    "cache_creation": 8302,
    "cache_read": 41203,
    "total_billable": 16774
  },
  "cost_usd": 0.78,
  "num_turns": 14,
  "grader": { /* the grade.json from step 5 */ },
  "failure_mode": null,  // or "timeout", "claude_crashed", "grader_crashed"
  "claude_stdout_path": "results/A2_T2A_seed1_20260101_034000/run.stdout.json",
  "claude_stderr_path": "results/A2_T2A_seed1_20260101_034000/run.stderr.log"
}
```

Save under `results/{trial_id}/result.json`.

## Determinism requirements

- The runner must NOT have any non-determinism of its own (no `random` calls, no time-based file paths beyond the timestamp in `trial_id`).
- All stochasticity comes from Claude. To partially control: pass `seed` to the runner so you can re-run a specific cell if needed, but DO NOT pass it to Claude — Claude doesn't expose a seed via CLI, so the seed value is just a trial label.
- One trial per `trial_id`. Re-running a trial means a new timestamp.

## Wall-clock budget

Reasonable default: `--max-wall-seconds 1200` (20 min) for most tasks. Tasks T4A/T4B/T5A/T5B may need more — bump to 1800 (30 min) for those.

## Cost ceiling per trial

Optional but recommended: a safety check that aborts if `total_cost_usd` exceeds a threshold (e.g., $5 per trial). On Max plan you're not paying per token, but this catches runaway loops before they consume your quota.

## Hooks for graceful failure

If `claude -p` exits non-zero, save its stderr and mark `failure_mode: "claude_crashed"`. Don't run the grader. Don't retry inside the runner — retries are an experimental decision, not a runner concern.

## Running the full grid

A shell loop is fine:

```bash
for arch in A1 A2 A3 A4 A5 A6; do
  for task in T1A T1B T2A T2B T3A T3B T4A T4B T5A T5B; do
    for seed in 1 2 3; do
      python runner.py --arch $arch --task $task --seed $seed --max-wall-seconds 1200
    done
  done
done
```

Don't parallelize across architectures unless you're sure your test infrastructure (Docker, ports) can take it. Sequential is slow but correct.

## Output aggregation

After all trials, a separate script reads every `results/*/result.json` and produces:
- A CSV with one row per trial
- The headline plot: pass rate (y) vs total billable tokens (x), one line per architecture, faceted by task category
- A per-task heat map: architectures × seeds, colored by pass/fail
