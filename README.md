# Claude Code Self-Loop Architecture Benchmark

A controlled experiment comparing self-loop architectures available in Claude Code: single-shot, plan/execute/verify, skeptic, subagents, agent teams, and Nelson-skilled. The goal is to measure speed, accuracy, and token cost across task types where different architectures *should theoretically* win.

## Why this exists

Most "multi-agent vs single agent" comparisons online don't control for token budget, so the multi-agent wins are mostly compute illusions. A 2026 Stanford paper showed single agents match or beat multi-agent systems on reasoning when given equal thinking tokens. But Anthropic's own research found multi-agent decisively wins for breadth-first exploration. So the truth is: it depends on the task type. This benchmark is built to measure that, properly.

## What you measure

Three axes per run:

- **Speed** — wall-clock time from kickoff to grader exit
- **Accuracy** — binary per-criterion grading by execution (run hidden tests), aggregated to a pass-rate
- **Cost** — input tokens, output tokens, cached tokens, and total USD per run

The headline plot is **pass rate vs tokens consumed**, per architecture, per task category. Architectures dominate when their curve sits above another's at the same x.

## What you compare

| ID | Architecture | One-line description |
|---|---|---|
| A1 | Single-shot | `claude -p "<task>"` — vanilla agent loop |
| A2 | Plan/Execute/Verify | Same session, prompt structures the phases |
| A3 | A2 + Skeptic | A2 plus an explicit red-team review pass |
| A4 | Subagents | Built-in Explore/Plan subagents + Sonnet workers under Opus lead |
| A5 | Agent Teams | `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, 3-agent peer team |
| A6 | Nelson skill | Nelson installed, methodology-driven routing |

## Task suite

10 tasks across 5 categories. Each has a frozen starter state, a `README.md` shown to Claude as the task description, and a `grader/` whose output decides pass/fail.

| ID | Category | Predicted winner |
|---|---|---|
| T1A, T1B | Isolated implementation | A1 (overhead = waste) |
| T2A, T2B | Bug fix in existing code | A2 / A3 |
| T3A, T3B | Multi-file refactor | A2 (sequential, interdependent) |
| T4A, T4B | Breadth-first exploration | A4 / A5 (parallelizable) |
| T5A, T5B | Stateful feature-add | A2 or A5 (depends on the task) |

## How to run a single trial

A trial is one (architecture, task, seed) triple. The runner:

1. Resets the task's `starter/` directory to a known git state.
2. Sets up the environment for the architecture (env vars, skill install for A6, etc).
3. Launches `claude -p` with the appropriate prompt and flags, captures stdout/stderr.
4. After Claude exits (or wall-clock timeout), copies the result, runs `grader/grade.sh`.
5. Writes a `result.json` with metrics: pass/fail per criterion, tokens used, wall-clock, failure mode.

See `runner/README.md` for the runner contract.

## Repo layout

```
benchmark/
├── README.md                # this file
├── docs/                    # design notes, predictions, postmortems
├── runner/                  # scripts that orchestrate runs
└── tasks/
    ├── T1A_isolated_ipv4/
    │   ├── README.md            # task description Claude sees
    │   ├── starter/             # initial state (reset each run)
    │   └── grader/              # hidden tests + grade.sh
    ├── T1B_lru_cache/
    ├── T2A_csv_parser_bug/
    ├── T2B_date_utils_bug/
    ├── T3A_rename_api/
    ├── T3B_extract_module/
    ├── T4A_codebase_audit/
    │   ├── README.md
    │   ├── starter/
    │   ├── grader/
    │   └── ground_truth/        # expected report contents
    ├── T4B_library_survey/
    ├── T5A_rest_endpoint/
    └── T5B_cli_tool/
```

## Methodological rules

A few rules from the literature that you must hold:

1. **At least 3 runs per (architecture × task)** cell. LLMs are stochastic and one run tells you nothing.
2. **Equal compute caps across architectures.** Set `--max-turns` to the same value for all architectures on the same task. Set a wall-clock timeout (e.g., 20 min) as a backstop.
3. **Reset task state between runs.** Every trial starts from the same tagged git commit. The runner enforces this.
4. **Same prompt phrasing per architecture across tasks.** The architecture's prompt template is fixed; only the per-task instruction varies. This isolates the architecture as the variable.
5. **Pre-register predictions.** Before running, write down which architecture you expect to win for each category in `docs/predictions.md`. Compare after. This protects against post-hoc storytelling.
6. **Execution-based grading only.** No LLM-as-judge. Every criterion is a deterministic check (tests pass, file exists, F1 against ground truth >= threshold).

## Status of this starter pack

What's here: task READMEs, starter files, grader skeletons, and the runner contract. Each task has the structure in place but you'll use Claude Code itself to flesh out the test fixtures and any remaining starter code — instructions for that are in each task's `BUILD.md`.

What's NOT here yet: the runner implementation (you'll write that), the actual experiment results, and the final analysis notebook.

## Suggested order to build this out

1. Read `docs/predictions.md` and write your predictions down before looking at anything else.
2. Pick the simplest task (T1A) and have Claude Code complete it manually using A1. Measure how long it takes, how many tokens. This calibrates expectations.
3. Build the runner (`runner/`). Make it work end-to-end for A1 on T1A first.
4. Add architectures A2 → A6 one at a time. Verify each works on T1A before scaling.
5. Add tasks T1B through T5B one category at a time, calibrating difficulty as you go.
6. Run the full grid overnight. Analyze.
