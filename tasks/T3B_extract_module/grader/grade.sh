#!/usr/bin/env bash
set -uo pipefail

SUBMISSION="${1:-../starter}"
GRADER_DIR="$(cd "$(dirname "$0")" && pwd)"
TMPDIR=$(mktemp -d)

cp -r "$SUBMISSION/." "$TMPDIR/"
cd "$TMPDIR"

# Static checks
DATE_UTILS_EXISTS=0
test -f src/date_utils.py && DATE_UTILS_EXISTS=1

# Check date functions moved out of utils.py (definitions, not imports)
UTILS_HAS_PARSE_DATE_DEF=0
grep -E "^def parse_date" src/utils.py > /dev/null && UTILS_HAS_PARSE_DATE_DEF=1
UTILS_HAS_FORMAT_DATE_DEF=0
grep -E "^def format_date" src/utils.py > /dev/null && UTILS_HAS_FORMAT_DATE_DEF=1
UTILS_HAS_DAYS_BETWEEN_DEF=0
grep -E "^def days_between" src/utils.py > /dev/null && UTILS_HAS_DAYS_BETWEEN_DEF=1
UTILS_HAS_IS_WEEKEND_DEF=0
grep -E "^def is_weekend" src/utils.py > /dev/null && UTILS_HAS_IS_WEEKEND_DEF=1
UTILS_HAS_NEXT_BIZ_DEF=0
grep -E "^def next_business_day" src/utils.py > /dev/null && UTILS_HAS_NEXT_BIZ_DEF=1

# Date funcs present in date_utils
DU_HAS_PARSE_DATE=0
test -f src/date_utils.py && grep -E "^def parse_date" src/date_utils.py > /dev/null && DU_HAS_PARSE_DATE=1
DU_HAS_FORMAT_DATE=0
test -f src/date_utils.py && grep -E "^def format_date" src/date_utils.py > /dev/null && DU_HAS_FORMAT_DATE=1

# reports.py should import from date_utils, not utils, for date funcs
REPORTS_USES_DATE_UTILS=0
grep -E "from date_utils import|from \.date_utils import" src/reports.py > /dev/null && REPORTS_USES_DATE_UTILS=1

# String helpers must remain in utils
UTILS_KEPT_SLUGIFY=0
grep -E "^def slugify" src/utils.py > /dev/null && UTILS_KEPT_SLUGIFY=1
UTILS_KEPT_CHUNKED=0
grep -E "^def chunked" src/utils.py > /dev/null && UTILS_KEPT_CHUNKED=1

# Run tests
python -m pytest tests/ \
  --json-report --json-report-file=report.json \
  --tb=no -q > pytest.out 2>&1 || true

python - <<PY
import json
from pathlib import Path

criteria = []
criteria.append({"name": "date_utils_file_exists", "passed": $DATE_UTILS_EXISTS == 1})
criteria.append({"name": "parse_date_moved_out_of_utils", "passed": $UTILS_HAS_PARSE_DATE_DEF == 0})
criteria.append({"name": "format_date_moved_out_of_utils", "passed": $UTILS_HAS_FORMAT_DATE_DEF == 0})
criteria.append({"name": "days_between_moved_out_of_utils", "passed": $UTILS_HAS_DAYS_BETWEEN_DEF == 0})
criteria.append({"name": "is_weekend_moved_out_of_utils", "passed": $UTILS_HAS_IS_WEEKEND_DEF == 0})
criteria.append({"name": "next_business_day_moved_out_of_utils", "passed": $UTILS_HAS_NEXT_BIZ_DEF == 0})
criteria.append({"name": "parse_date_in_date_utils", "passed": $DU_HAS_PARSE_DATE == 1})
criteria.append({"name": "format_date_in_date_utils", "passed": $DU_HAS_FORMAT_DATE == 1})
criteria.append({"name": "reports_imports_from_date_utils", "passed": $REPORTS_USES_DATE_UTILS == 1})
criteria.append({"name": "utils_kept_slugify", "passed": $UTILS_KEPT_SLUGIFY == 1})
criteria.append({"name": "utils_kept_chunked", "passed": $UTILS_KEPT_CHUNKED == 1})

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
