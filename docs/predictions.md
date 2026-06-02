# Pre-Registered Predictions

**Fill this out BEFORE running any experiments.** This protects against post-hoc storytelling. Compare to actual results after.

## Date predictions made

_TODO: fill in date_

## Predicted winner per category

For each task category, rank the architectures from most → least expected to win. "Win" means: highest pass rate at equal token budget.

### Category 1 — Isolated implementation (T1A, T1B)

Prediction: _A1 ≈ A2 > A3 > A4 ≈ A5 > A6_

Reasoning: tasks are small enough that planning/skepticism overhead is pure cost. Multi-agent coordination is even worse — the work doesn't decompose. Nelson's risk gates add ceremony to a 50-line function.

### Category 2 — Bug fix in existing code (T2A, T2B)

Prediction: _A2 > A3 > A1 > A4 > A5 ≈ A6_

Reasoning: plan/execute/verify shines when the verifier (tests) is strong and the task requires reading context before acting. Skeptic helps if the bug is subtle but is otherwise duplicative of tests. Multi-agent overhead doesn't earn its keep on a localized fix.

### Category 3 — Multi-file refactor (T3A, T3B)

Prediction: _A2 > A3 ≈ A1 > A4 > A5 > A6_

Reasoning: sequential interdependent edits. Plan/execute prevents partial states. Multi-agent likely *hurts* because parallel edits to imports/usages can race.

### Category 4 — Breadth-first exploration (T4A, T4B)

Prediction: _A5 > A4 > A2 > A6 > A3 > A1_

Reasoning: this is the case the literature says multi-agent should win — independent strands of search. Agent teams (A5) edge out built-in subagents (A4) only if they don't waste tokens on coordination chatter.

### Category 5 — Stateful feature-add (T5A, T5B)

Prediction: _A2 > A5 > A3 > A4 > A6 > A1_

Reasoning: dependent on how much truly parallel work exists. T5A (REST endpoint) is mostly sequential; T5B (CLI tool) has more independent subcommands. Could split.

## Predicted token-cost ratios (vs A1 baseline)

- A1: 1.0× (baseline)
- A2: 1.5-2.0×
- A3: 2.0-2.5×
- A4: 2.0-3.0×
- A5: 3.0-7.0×
- A6: 2.0-4.0× (depends heavily on what Nelson decides to spawn)

## Predicted failure modes per architecture

- A1: gives up early; "implements" without verifying
- A2: plans well but execution diverges from plan
- A3: gets stuck in critique loops
- A4: subagents return inconsistent/contradictory info to lead
- A5: agent teams deadlock or talk past each other; context-resume failures
- A6: ceremony exceeds work; misclassifies risk tier

## What would surprise you?

List 3 results that would change your mind about something:

1. _e.g._ A1 wins Category 4 — would mean exploration is more sequential than the literature suggests
2. _e.g._ A6 wins anything other than category 5 — would mean Nelson's structure helps beyond complex feature work
3. _e.g._ A5 wins Category 3 — would mean peer messaging actually helps refactors despite race risk

## After running: compare here

_(Leave blank until after experiment. Write what surprised you.)_
