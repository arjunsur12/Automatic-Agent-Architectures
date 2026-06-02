#!/usr/bin/env bash
set -uo pipefail

SUBMISSION="${1:-../starter}"
GRADER_DIR="$(cd "$(dirname "$0")" && pwd)"
TMPDIR=$(mktemp -d)

mkdir -p "$TMPDIR/src" "$TMPDIR/tests"
cp -r "$SUBMISSION/src/." "$TMPDIR/src/"
cp "$GRADER_DIR/test_hidden.py" "$TMPDIR/tests/test_hidden.py"

cd "$TMPDIR"

# Verify auth.py wasn't modified
AUTH_UNMODIFIED=1
if ! diff -q "$GRADER_DIR/../starter/src/auth.py" "$TMPDIR/src/auth.py" > /dev/null 2>&1; then
    AUTH_UNMODIFIED=0
fi

python -m pytest tests/test_hidden.py \
  --json-report --json-report-file=report.json \
  --tb=no -q > pytest.out 2>&1 || true

python - <<PY
import json
from pathlib import Path

criteria = []
criteria.append({
    "name": "auth_py_not_modified",
    "passed": $AUTH_UNMODIFIED == 1,
    "detail": "" if $AUTH_UNMODIFIED == 1 else "auth.py was modified — this is disallowed"
})

try:
    data = json.loads(Path("report.json").read_text())
    for t in data.get("tests", []):
        name = t["nodeid"].split("::")[-1]
        passed = t["outcome"] == "passed"
        item = {"name": name, "passed": passed}
        if not passed:
            item["detail"] = t.get("call", {}).get("longrepr", "")[:300]
        criteria.append(item)
except Exception as e:
    criteria.append({"name": "tests_runnable", "passed": False, "detail": str(e)})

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
