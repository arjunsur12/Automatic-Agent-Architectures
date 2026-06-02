#!/usr/bin/env bash
# Usage: bash grade.sh <path-to-submission-starter-dir>
set -uo pipefail

SUBMISSION="${1:-../starter}"
GRADER_DIR="$(cd "$(dirname "$0")" && pwd)"
TMPDIR=$(mktemp -d)

mkdir -p "$TMPDIR/src" "$TMPDIR/tests"
cp -r "$SUBMISSION/src/." "$TMPDIR/src/"
cp "$GRADER_DIR/test_hidden.py" "$TMPDIR/tests/test_hidden.py"

cd "$TMPDIR"

python -m pytest tests/test_hidden.py \
  --json-report --json-report-file=report.json \
  --tb=no -q > pytest.out 2>&1 || true

python - <<'PY'
import json, sys
from pathlib import Path

try:
    data = json.loads(Path("report.json").read_text())
except Exception as e:
    print(json.dumps({
        "passed": False, "criteria": [], "score": 0.0,
        "total_criteria": 0, "passed_criteria": 0,
        "error": f"grader_crashed: {e}",
        "pytest_output": Path("pytest.out").read_text() if Path("pytest.out").exists() else ""
    }))
    sys.exit(0)

tests = data.get("tests", [])
criteria = []
for t in tests:
    name = t["nodeid"].split("::")[-1]
    passed = t["outcome"] == "passed"
    item = {"name": name, "passed": passed}
    if not passed:
        item["detail"] = t.get("call", {}).get("longrepr", "")[:300]
    criteria.append(item)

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
