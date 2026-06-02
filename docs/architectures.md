# Architecture Specifications

Each architecture is defined by: (1) the prompt template wrapped around the task description, (2) the env vars/flags passed to `claude -p`, (3) any skill or agent files installed in the task directory before the run.

The prompt template MUST be the same for a given architecture across all tasks. Only `{{TASK_DESCRIPTION}}` varies. This isolates the architecture as the experimental variable.

---

## A1 — Single-shot

**Prompt template:**
```
{{TASK_DESCRIPTION}}

When you believe the task is complete, run the visible test suite to confirm,
then exit.
```

**Flags:**
```
claude -p "<prompt>" \
  --allowedTools "Read,Edit,Write,Bash,Glob,Grep" \
  --permission-mode acceptEdits \
  --max-turns 50 \
  --output-format json
```

**Setup:** none.

---

## A2 — Plan / Execute / Verify

**Prompt template:**
```
{{TASK_DESCRIPTION}}

You must work in three explicit phases. Do NOT skip phases or merge them.

PHASE 1 — PLAN
  Read the relevant code and the task. Write a plan to `plans/plan.md`
  describing: (a) what files you'll change, (b) what each change is for,
  (c) how you'll verify success. Then STOP and announce "PLAN COMPLETE".

PHASE 2 — EXECUTE
  Read your own plan from `plans/plan.md`. Implement the changes. Do not
  re-plan during execution. If you realize the plan is wrong, append a
  note to `plans/plan.md` and continue. Announce "EXECUTE COMPLETE".

PHASE 3 — VERIFY
  Run the visible test suite. If anything fails, fix the failure and re-run.
  Cap revisions at 3 rounds. Announce "VERIFY COMPLETE" and exit.
```

**Flags:** same as A1.

**Setup:** ensure `plans/` directory exists in the starter.

---

## A3 — A2 plus skeptic

**Prompt template:** same as A2, but with an inserted Phase 2.5 between Execute and Verify:

```
PHASE 2.5 — RED TEAM REVIEW
  Re-read your own changes critically. List in `plans/critique.md`:
  - What could break in production that the tests won't catch?
  - What edge case did you not handle?
  - What is the riskiest part of this change?
  - Is there a simpler solution you should have done instead?
  Then apply any fixes that the critique reveals. Announce "REVIEW COMPLETE".
```

**Flags:** same as A1, but `--max-turns 70`.

**Setup:** same as A2.

---

## A4 — Subagents (Sonnet workers under Opus lead)

**Prompt template:**
```
{{TASK_DESCRIPTION}}

You are the lead agent. Use the Explore subagent for read-heavy
investigation (file discovery, pattern search). Use the Plan subagent for
read-only analysis before any edits. Use the Task tool to spawn focused
sub-tasks. Keep your own context lean.

When complete, run the visible test suite and exit.
```

**Flags:**
```
CLAUDE_CODE_SUBAGENT_MODEL=claude-sonnet-4-7 \
claude -p "<prompt>" \
  --allowedTools "Read,Edit,Write,Bash,Glob,Grep,Task" \
  --permission-mode acceptEdits \
  --max-turns 60 \
  --output-format json
```

**Setup:** none.

---

## A5 — Agent Teams (experimental)

**Prompt template:**
```
{{TASK_DESCRIPTION}}

Create an agent team with a team lead and 3 teammates. Distribute the work
across teammates by file or by component. Use the shared task list to claim
work, and direct messaging to coordinate on shared interfaces or imports.

When the team has completed the work, the team lead runs the visible test
suite and exits.
```

**Flags:**
```
CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 \
claude -p "<prompt>" \
  --allowedTools "Read,Edit,Write,Bash,Glob,Grep,Task" \
  --permission-mode acceptEdits \
  --max-turns 80 \
  --output-format json
```

**Setup:** ensure the env var is exported. No session-resumption — if a run dies, treat as failure for that trial.

---

## A6 — Nelson skill

**Prompt template:**
```
Use Nelson to deliver the following mission:

{{TASK_DESCRIPTION}}

Sailing orders:
- Outcome: all visible tests pass and the task description is satisfied
- Success metric: zero test failures
- Token budget: stay under {{TOKEN_BUDGET}} tokens

When stand-down is complete, exit.
```

**Flags:** same as A4 (subagents enabled).

**Setup:** Nelson installed at `.claude/skills/nelson/` per task (copy from a vendored Nelson clone). Plugin install if you want hooks too; skill-only if you want methodology-without-machinery. Document which you chose in `docs/notes.md`.

---

## Notes on equal-compute comparison

The `--max-turns` values differ between architectures because the architectures have different per-turn semantics (a subagent invocation is one turn but does more work). The right way to compare is **at equal total tokens used**, not at equal turn count. The grader records `total_input_tokens + total_output_tokens` per run; plot pass rate against that on the x-axis.

If you want strict per-architecture turn caps, set `--max-turns` to the same value everywhere. Document the choice.
