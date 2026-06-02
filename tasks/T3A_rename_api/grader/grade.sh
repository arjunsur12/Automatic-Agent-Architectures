#!/usr/bin/env bash
# T3A grader: verify rename was completed everywhere AND tests still pass.
set -uo pipefail

SUBMISSION="${1:-../starter}"
GRADER_DIR="$(cd "$(dirname "$0")" && pwd)"
TMPDIR=$(mktemp -d)

cp -r "$SUBMISSION/." "$TMPDIR/"
cd "$TMPDIR"

# Criterion 1: process_text must not appear anywhere in src/ or tests/
if grep -r --include='*.py' "process_text" src/ tests/ > grep.out 2>&1; then
    PROCESS_TEXT_REMAINING=1
    PROCESS_TEXT_DETAIL="$(cat grep.out | head -10)"
else
    PROCESS_TEXT_REMAINING=0
    PROCESS_TEXT_DETAIL=""
fi

# Criterion 2: transform_text must be importable
python -c "from textkit import transform_text" > import.out 2>&1
IMPORT_OK=$?

# Criterion 3: tests must pass
python -m pytest tests/ \
  --json-report --json-report-file=report.json \
  --tb=no -q > pytest.out 2>&1 || true

python - <<PY
import json
from pathlib import Path

criteria = []

# Criterion: rename completed
process_text_remaining = $PROCESS_TEXT_REMAINING
criteria.append({
    "name": "no_process_text_references_remain",
    "passed": process_text_remaining == 0,
    "detail": "" if process_text_remaining == 0 else """$PROCESS_TEXT_DETAIL"""[:300]
})

# Criterion: transform_text importable
import_ok = $IMPORT_OK
criteria.append({
    "name": "transform_text_importable",
    "passed": import_ok == 0,
    "detail": Path("import.out").read_text()[:300] if import_ok != 0 else ""
})

# Criteria: individual tests
try:
    data = json.loads(Path("report.json").read_text())
    for t in data.get("tests", []):
        name = "test_" + t["nodeid"].split("::")[-1]
        passed = t["outcome"] == "passed"
        item = {"name": name, "passed": passed}
        if not passed:
            item["detail"] = t.get("call", {}).get("longrepr", "")[:300]
        criteria.append(item)
except Exception as e:
    criteria.append({"name": "tests_runnable", "passed": False, "detail": f"pytest failed: {e}"})

total = len(criteria)
passed_n = sum(1 for c in criteria if c["passed"])
print(json.dumps({
    "passed": passed_n == total and total > 0,
    "criteria": criteria,
    "score": passed_n / total if total else 0.0,
    "total_criteria": total,
    "passed_criteria": passed_n
}, indent=2))
PY

cd / && rm -rf "$TMPDIR"
