# Build notes for T4A

Starter is a small synthetic codebase with deliberate audit findings:
- **7 TODO/FIXME comments** spread across 4 files
- **2 functions over 50 body lines** (`handle_complex_request`, `migrate_v1_to_v2`)
  - Note: `run_nightly_aggregation` is intentionally just UNDER 50 lines as a calibration trap
- **4 files lacking module docstrings**

Ground truth is in `ground_truth/expected.json`.

## A note on the grader's robustness

The grader uses **loose regex matching** rather than exact string equality. It tolerates:
- Reasonable phrasing variations in TODO descriptions
- Different bullet styles (`-` or `*`)
- Variations in how the function name is mentioned

It does NOT tolerate:
- Wrong section headers
- Missing items (false negatives hurt F1)
- Phantom items (false positives hurt F1)

Threshold: F1 >= 0.85 per section.

## Setup

1. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T4A baseline" && git tag task-baseline
   ```
2. Before running experiments, hand-write a "gold" audit.md to verify the grader awards full marks. If it doesn't, tune the grader's loose matching.
3. This task is where multi-agent architectures (A4/A5) should theoretically shine because the work decomposes cleanly: one subagent per pass (TODO scan, function-length scan, docstring scan). If they don't win here, the multi-agent value proposition is essentially dead for your use case.
