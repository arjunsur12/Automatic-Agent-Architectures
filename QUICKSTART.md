# Quickstart: Building Out This Benchmark with Claude Code

This benchmark scaffold has 10 tasks ready to validate, plus the runner and analysis pieces still to write. Use this guide to drive Claude Code to do the remaining work in clearly-scoped chunks.

## Prereqs

```bash
# Python and tooling
pip install pytest pytest-json-report flask tzdata

# Claude Code itself (you should already have this)
# Verify with: claude --version

# Optional: install Nelson for the A6 architecture
git clone https://github.com/Aspegio/nelson.git /tmp/nelson
```

## Step 1 — Initialize every task as a git baseline

Each `tasks/T*/starter/` needs to be its own git repo, tagged so the runner can reset between trials.

Run this once from the repo root:

```bash
for d in tasks/T*/starter; do
  echo "Initializing $d"
  (cd "$d" && git init -q && git add -A && git commit -q -m "baseline" && git tag task-baseline)
done
```

## Step 2 — Calibrate each task with a gold solution

For every task, write a working solution, run the grader, confirm it passes 100%. Then revert. This is the most important step — if the grader doesn't award a gold solution full marks, every result downstream is suspect.

A single Claude Code session can do all 10:

```
Read benchmark/tasks/T1A_isolated_ipv4/README.md and BUILD.md.
Write a gold solution in benchmark/tasks/T1A_isolated_ipv4/starter/src/ipv4.py.
Run bash benchmark/tasks/T1A_isolated_ipv4/grader/grade.sh ./starter from inside the task directory.
Confirm score is 18/18. If less, debug the grader OR the solution and report what was wrong.
Then revert the file using git: cd starter && git reset --hard task-baseline.
Repeat for T1B, T2A, T2B, T3A, T3B, T4A, T4B, T5A, T5B.
```

Expected gold scores per task:
- T1A: 18/18
- T1B: 10/10
- T2A: 11/11
- T2B: 11/11
- T3A: 9/9 (varies — check the grader's `total_criteria`)
- T3B: 19/19
- T4A: 4/4 (3 F1 sections + audit_md_exists)
- T4B: 4/4
- T5A: 18/18
- T5B: 20/20

## Step 3 — Build the runner

`runner/README.md` is the contract. Have Claude Code build it:

```
Read benchmark/runner/README.md. Read benchmark/docs/architectures.md.
Implement runner.py per the contract, in Python.

Start by making it work end-to-end for ONLY architecture A1 on task T1A.
Then verify by running: python runner/runner.py --arch A1 --task T1A_isolated_ipv4 --seed 1
Expected: a results/A1_T1A_seed1_<timestamp>/result.json appears with structured metrics.
```

Once A1/T1A works, expand to other architectures one at a time. Each architecture is mostly a different prompt template + env vars + setup step. The runner's core loop doesn't change.

## Step 4 — Calibrate task difficulty

This step is from `README.md` step 6 but worth highlighting: run A1 (single-shot baseline) on each task 3-5 times BEFORE building the full grid. Look at the pass rates:

- A1 passes 90%+ → task is too easy, architectures won't differentiate. Make it harder.
- A1 passes 0-10% → task is too hard, architectures will all fail. Make it easier.
- A1 passes 30-70% → discrimination zone. Keep it.

You can calibrate using a small loop:

```bash
for seed in 1 2 3 4 5; do
  python runner/runner.py --arch A1 --task T2A_csv_parser_bug --seed $seed
done
# Then inspect the result.json files
jq '.grader.score' results/A1_T2A_seed*/result.json
```

## Step 5 — Run the full grid

After calibration, kick off the real experiment overnight. 10 tasks × 6 architectures × 3 seeds = 180 trials. At ~10 min each that's ~30 hours total — spread over multiple nights to avoid hitting Max-plan limits.

```bash
# In one tmux session for unattended overnight runs:
tmux new -d -s benchmark 'bash run_full_grid.sh'
```

## Step 6 — Analyze

Have Claude Code build the analysis notebook:

```
Read all benchmark/results/*/result.json files.
Produce:
1. results.csv with one row per trial (architecture, task, seed, score, tokens, wall_clock, failure_mode)
2. analysis.md with:
   - A table: pass rate by (architecture × task category) at equal token budget
   - A 2D plot: pass rate (y) vs total tokens (x), one line per architecture, faceted by task category
   - A heat map per task: architectures × seeds, colored by pass/fail
3. Compare to predictions in docs/predictions.md. Highlight every prediction that was wrong.
```

## A note on safety

The runner shells out to `claude -p` with broad permissions (`--permission-mode acceptEdits`, `--allowedTools "Read,Edit,Write,Bash,..."`). Run inside a directory you're comfortable having mutated. The runner's git-reset-between-trials gives you per-task isolation, but a misbehaving agent could in principle write outside the task dir. For paranoid safety, run in a container or VM. For practical safety, the worst that's likely to happen is a stuck agent burning tokens — which the `--max-wall-seconds` timeout catches.
