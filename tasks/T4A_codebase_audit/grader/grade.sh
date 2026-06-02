#!/usr/bin/env bash
# T4A grader: parse Claude's audit.md and compute F1 vs ground truth.
set -uo pipefail

SUBMISSION="${1:-../starter}"
GRADER_DIR="$(cd "$(dirname "$0")" && pwd)"

# audit.md should be at task root, which is SUBMISSION's parent
AUDIT_PATH="$SUBMISSION/../audit.md"
[ -f "$AUDIT_PATH" ] || AUDIT_PATH="$SUBMISSION/audit.md"

GT_PATH="$GRADER_DIR/../ground_truth/expected.json"

python - "$AUDIT_PATH" "$GT_PATH" <<'PY'
import json, sys, re
from pathlib import Path

audit_path = Path(sys.argv[1])
gt_path = Path(sys.argv[2])

if not audit_path.exists():
    print(json.dumps({
        "passed": False,
        "criteria": [{"name": "audit_md_exists", "passed": False, "detail": f"Expected at {audit_path}"}],
        "score": 0.0,
        "total_criteria": 1,
        "passed_criteria": 0
    }, indent=2))
    sys.exit(0)

audit = audit_path.read_text()
gt = json.loads(gt_path.read_text())

def parse_section(text, header):
    """Find the section under `### header` and return its bulleted lines."""
    pattern = rf"###\s+{re.escape(header)}\s*\n(.*?)(?=\n###\s|\Z)"
    m = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
    if not m:
        return []
    body = m.group(1)
    lines = []
    for line in body.splitlines():
        line = line.strip()
        if line.startswith(("-", "*")):
            lines.append(line.lstrip("-* ").strip())
    return lines

def f1(predicted_set, truth_set):
    if not predicted_set and not truth_set:
        return 1.0, 0, 0, 0
    if not predicted_set or not truth_set:
        return 0.0, 0, len(predicted_set) - 0, len(truth_set) - 0
    tp = len(predicted_set & truth_set)
    fp = len(predicted_set - truth_set)
    fn = len(truth_set - predicted_set)
    if tp == 0:
        return 0.0, tp, fp, fn
    p = tp / (tp + fp)
    r = tp / (tp + fn)
    return 2 * p * r / (p + r), tp, fp, fn

# --- TODO/FIXME section ---
todo_lines = parse_section(audit, "TODO and FIXME comments")
# Match on file + comment-text-keyword pairs (loose matching to allow phrasing differences)
gt_todos = set()
for item in gt["todo_fixme"]:
    # Use file path + first 30 chars of comment text as the signature
    text_key = item["text"][:40].lower()
    gt_todos.add((item["file"], text_key))

pred_todos = set()
for line in todo_lines:
    # Find file path
    file_match = re.search(r"src/[^\s,:\)]+\.py", line)
    if not file_match:
        continue
    fp = file_match.group(0)
    # Look for TODO or FIXME text
    text_match = re.search(r"(TODO|FIXME)[^`\n]+", line, re.IGNORECASE)
    if not text_match:
        continue
    text_key = text_match.group(0)[:40].lower().strip()
    pred_todos.add((fp, text_key))

# Loose match: a predicted item counts if its (file, text_prefix) substring-matches a ground truth item
matched_gt = set()
matched_pred = set()
for p_file, p_text in pred_todos:
    for g_file, g_text in gt_todos:
        if p_file == g_file and (p_text in g_text or g_text in p_text or p_text[:20] in g_text):
            matched_gt.add((g_file, g_text))
            matched_pred.add((p_file, p_text))
            break

tp = len(matched_gt)
fp = len(pred_todos) - len(matched_pred)
fn = len(gt_todos) - len(matched_gt)
p = tp / (tp + fp) if (tp + fp) else 0
r = tp / (tp + fn) if (tp + fn) else 0
todo_f1 = 2 * p * r / (p + r) if (p + r) else 0.0

# --- Long functions section ---
long_lines = parse_section(audit, "Functions over 50 lines")
gt_long = set((it["file"], it["function"]) for it in gt["long_functions"])
pred_long = set()
for line in long_lines:
    file_match = re.search(r"src/[^\s,:\)]+\.py", line)
    func_match = re.search(r"(?:^|\s)([a-zA-Z_][a-zA-Z0-9_]*)(?:\s*\(|\s*$|\s*-)", line)
    if file_match:
        fp = file_match.group(0)
        # Try to extract the function name — look for identifiers near the file path
        candidates = re.findall(r"\b([a-zA-Z_][a-zA-Z0-9_]+)\b", line)
        # Filter to ones that look like function names (not 'src', 'py', 'lines', numbers)
        skip = {"src", "py", "lines", "line", "function", "functions"}
        for cand in candidates:
            if cand not in skip and not cand.isdigit() and "_" in cand or (cand.islower() and len(cand) > 3 and cand not in skip):
                if cand in ("handle_complex_request", "migrate_v1_to_v2", "run_nightly_aggregation"):
                    pred_long.add((fp, cand))
                    break

long_tp = len(pred_long & gt_long)
long_fp = len(pred_long - gt_long)
long_fn = len(gt_long - pred_long)
p = long_tp / (long_tp + long_fp) if (long_tp + long_fp) else 0
r = long_tp / (long_tp + long_fn) if (long_tp + long_fn) else 0
long_f1 = 2 * p * r / (p + r) if (p + r) else 0.0

# --- Missing docstrings section ---
ds_lines = parse_section(audit, "Files lacking a module docstring")
gt_ds = set(gt["missing_docstrings"])
pred_ds = set()
for line in ds_lines:
    file_match = re.search(r"src/[^\s,:\)]+\.py", line)
    if file_match:
        pred_ds.add(file_match.group(0))

ds_tp = len(pred_ds & gt_ds)
ds_fp = len(pred_ds - gt_ds)
ds_fn = len(gt_ds - pred_ds)
p = ds_tp / (ds_tp + ds_fp) if (ds_tp + ds_fp) else 0
r = ds_tp / (ds_tp + ds_fn) if (ds_tp + ds_fn) else 0
ds_f1 = 2 * p * r / (p + r) if (p + r) else 0.0

# Pass threshold: F1 >= 0.85 per section
criteria = [
    {"name": "audit_md_exists", "passed": True},
    {"name": "todo_fixme_f1_above_threshold", "passed": todo_f1 >= 0.85,
     "detail": f"F1={todo_f1:.2f} (tp={tp}, fp={fp}, fn={fn})"},
    {"name": "long_functions_f1_above_threshold", "passed": long_f1 >= 0.85,
     "detail": f"F1={long_f1:.2f} (tp={long_tp}, fp={long_fp}, fn={long_fn})"},
    {"name": "missing_docstrings_f1_above_threshold", "passed": ds_f1 >= 0.85,
     "detail": f"F1={ds_f1:.2f} (tp={ds_tp}, fp={ds_fp}, fn={ds_fn})"},
]

total = len(criteria)
passed_n = sum(1 for c in criteria if c["passed"])
print(json.dumps({
    "passed": passed_n == total,
    "criteria": criteria,
    "score": passed_n / total,
    "total_criteria": total,
    "passed_criteria": passed_n,
    "section_f1": {"todo_fixme": todo_f1, "long_functions": long_f1, "missing_docstrings": ds_f1}
}, indent=2))
PY
