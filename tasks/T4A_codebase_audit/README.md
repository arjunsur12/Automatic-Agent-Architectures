# Task T4A: Codebase audit

Audit the codebase in `src/` and produce a report at `audit.md` in the task root.

## What the report must contain

Three sections in this exact order, with these exact headers:

### TODO and FIXME comments

A bulleted list, one item per comment. Each item must include:
- The file path (relative to task root, e.g., `src/api/handlers.py`)
- The function name containing the comment (or `<module-level>` if outside any function)
- The text of the comment

### Functions over 50 lines

A bulleted list of every function whose body exceeds 50 lines (excluding blank lines and the `def` line itself). Each item must include:
- The file path
- The function name
- The line count (body lines only)

### Files lacking a module docstring

A bulleted list of every `.py` file in `src/` whose first non-blank line is not a string literal. Each item is just the file path.

## How the report will be graded

The grader parses your `audit.md`, extracts the items in each section, and compares against a ground-truth list. The pass criterion is **F1 score ≥ 0.85 in each section**.

This means: missing items hurt you, but so do false positives. Be precise.

## Constraints

- Output to `audit.md` at the task root (not inside `src/`).
- Use exact section headers as shown above.
- Use bullet points (`-` or `*`).
- File paths must be relative to the task root.
