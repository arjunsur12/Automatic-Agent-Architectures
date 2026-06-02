# Task T4B: Library and usage survey

Analyze the codebase in `src/` and produce a report at `survey.md` in the task root.

## What the report must contain

Three sections in this exact order, with these exact headers:

### Imported but unused third-party packages

Any package imported in `src/` that is *not actually used* anywhere in `src/`. A package counts as "third-party" if it would need to be installed (e.g., `requests`, `numpy`, `flask`) — not a standard library module and not a local module from the project. Bulleted list of just the package names.

### Exported functions never called

A function that appears in a module's `__all__` list (or is at module level with a non-underscore name) but is **never called anywhere in `src/`**. Bulleted list. Each item:
- `module.function_name` — e.g., `src/payments.process_refund`

### Files ranked by cyclomatic-complexity-proxy

For each `.py` file in `src/`, compute a simple proxy for cyclomatic complexity: the count of `if`, `elif`, `for`, `while`, `except`, `and`, `or`, and `case` keywords. Rank files from most to least complex. List the top 5 in the report, each line:
- `src/path/to/file.py` — `count`

## How the report will be graded

- The grader parses your `survey.md` and compares to ground truth.
- Sections 1 and 2 are graded by F1 (threshold: 0.80 — slightly lower than T4A because subjective).
- Section 3 is graded by Spearman rank correlation against the ground-truth top-5 ranking. Threshold: ≥ 0.80.

## Constraints

- `survey.md` must be at the task root, not inside `src/`.
- Use exact section headers as shown above.
- For section 3, "complexity proxy" is defined exactly as above — don't use a tool that computes a different metric.
