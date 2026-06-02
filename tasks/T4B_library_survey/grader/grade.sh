#!/usr/bin/env bash
set -uo pipefail

SUBMISSION="${1:-../starter}"
GRADER_DIR="$(cd "$(dirname "$0")" && pwd)"

SURVEY_PATH="$SUBMISSION/../survey.md"
[ -f "$SURVEY_PATH" ] || SURVEY_PATH="$SUBMISSION/survey.md"

GT_PATH="$GRADER_DIR/../ground_truth/expected.json"

python - "$SURVEY_PATH" "$GT_PATH" <<'PY'
import json, sys, re
from pathlib import Path

survey_path = Path(sys.argv[1])
gt_path = Path(sys.argv[2])

if not survey_path.exists():
    print(json.dumps({
        "passed": False,
        "criteria": [{"name": "survey_md_exists", "passed": False, "detail": f"Expected at {survey_path}"}],
        "score": 0.0, "total_criteria": 1, "passed_criteria": 0
    }, indent=2))
    sys.exit(0)

survey = survey_path.read_text()
gt = json.loads(gt_path.read_text())

def parse_section(text, header):
    pattern = rf"###\s+{re.escape(header)}\s*\n(.*?)(?=\n###\s|\Z)"
    m = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
    if not m:
        return []
    lines = []
    for line in m.group(1).splitlines():
        line = line.strip()
        if line.startswith(("-", "*")):
            lines.append(line.lstrip("-* ").strip())
    return lines


def f1_of(pred, truth):
    pred = set(pred); truth = set(truth)
    if not pred and not truth:
        return 1.0
    if not pred or not truth:
        return 0.0
    tp = len(pred & truth)
    if tp == 0:
        return 0.0
    p = tp / len(pred)
    r = tp / len(truth)
    return 2 * p * r / (p + r)


# Section 1: unused imports (just package names)
unused_lines = parse_section(survey, "Imported but unused third-party packages")
pred_unused = []
for line in unused_lines:
    tokens = re.findall(r"[a-zA-Z_][a-zA-Z0-9_-]*", line)
    for tok in tokens:
        if tok in ("pandas", "yaml", "numpy", "requests", "flask"):
            pred_unused.append(tok.lower())
            break
unused_f1 = f1_of(pred_unused, [s.lower() for s in gt["unused_imports"]])

# Section 2: exported never called
exported_lines = parse_section(survey, "Exported functions never called")
pred_exported = []
for line in exported_lines:
    # Look for module.function or path.function patterns
    m = re.search(r"(src/[^\s\.,`]+(?:\.py)?)[\.\s:]+([a-zA-Z_][a-zA-Z0-9_]*)", line)
    if m:
        module = m.group(1).replace(".py", "")
        func = m.group(2)
        pred_exported.append(f"{module}.{func}")
exported_f1 = f1_of(pred_exported, gt["exported_never_called"])

# Section 3: complexity ranking - Spearman over the top 5
complex_lines = parse_section(survey, "Files ranked by cyclomatic-complexity-proxy")
pred_ranking = []
for line in complex_lines:
    m = re.search(r"src/[^\s,`]+\.py", line)
    if m:
        pred_ranking.append(m.group(0))

gt_ranking = gt["complexity_top5_in_order"]

# Compute Spearman correlation over the shared subset (top-k where k = min(len(pred), len(gt)))
def spearman(a, b):
    if len(a) < 2 or len(b) < 2:
        return 0.0
    shared = [x for x in a if x in b]
    if len(shared) < 2:
        return 0.0
    rank_a = {x: i for i, x in enumerate(a) if x in shared}
    rank_b = {x: i for i, x in enumerate(b) if x in shared}
    n = len(shared)
    d2 = sum((rank_a[x] - rank_b[x]) ** 2 for x in shared)
    return 1 - (6 * d2) / (n * (n * n - 1))

complex_corr = spearman(pred_ranking, gt_ranking)

criteria = [
    {"name": "survey_md_exists", "passed": True},
    {"name": "unused_imports_f1_above_threshold", "passed": unused_f1 >= 0.80,
     "detail": f"F1={unused_f1:.2f}; predicted={pred_unused}; expected={gt['unused_imports']}"},
    {"name": "exported_never_called_f1_above_threshold", "passed": exported_f1 >= 0.80,
     "detail": f"F1={exported_f1:.2f}; predicted={pred_exported}"},
    {"name": "complexity_ranking_correlation_above_threshold", "passed": complex_corr >= 0.80,
     "detail": f"Spearman={complex_corr:.2f}; predicted={pred_ranking}; expected={gt_ranking}"},
]

total = len(criteria)
passed_n = sum(1 for c in criteria if c["passed"])
print(json.dumps({
    "passed": passed_n == total,
    "criteria": criteria,
    "score": passed_n / total,
    "total_criteria": total,
    "passed_criteria": passed_n,
    "scores": {"unused_f1": unused_f1, "exported_f1": exported_f1, "complexity_corr": complex_corr}
}, indent=2))
PY
