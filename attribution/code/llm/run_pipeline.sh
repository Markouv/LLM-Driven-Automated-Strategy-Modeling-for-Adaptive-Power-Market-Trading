#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CODE_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
RESULT_BASE="$CODE_ROOT/attribution/results/SHANXI/thermal/legacy_llm"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
DATE_TAG="${1:-$(date +%Y%m)}"
BATCH_DATES="${2:-}"
PYTHON_BIN="${PYTHON_BIN:-python3.11}"

build_month_dates() {
  "$PYTHON_BIN" - "$1" <<'PY'
import calendar
import sys

date_tag = sys.argv[1]
year = int(date_tag[:4])
month = int(date_tag[4:6])
days = calendar.monthrange(year, month)[1]
print(",".join(f"{date_tag}{day:02d}" for day in range(1, days + 1)))
PY
}

if [[ -z "$BATCH_DATES" ]]; then
  BATCH_DATES="$(build_month_dates "$DATE_TAG")"
fi

ATTRIBUTION_REPORT="$RESULT_BASE/attribution/Fire/batch_attribution_report_${TIMESTAMP}.md"
ADVICE_REPORT="$RESULT_BASE/reflection/Fire/strategy_advice_${TIMESTAMP}.md"
REFINED_REPORT="$RESULT_BASE/refinement/Fire/strategy_refined_${TIMESTAMP}.md"
EXTRACT_REPORT="$RESULT_BASE/extract/Fire/extract_model_${TIMESTAMP}.md"
CODE_OUTPUT="$RESULT_BASE/code_refine/Fire/code_refine_${TIMESTAMP}.py"

echo "Using timestamp tag: $TIMESTAMP"
echo "Using date_tag: $DATE_TAG"
echo "Using batch_dates: $BATCH_DATES"

"$SCRIPT_DIR/attribution/run_attribution.sh" "$DATE_TAG" "$BATCH_DATES" "$TIMESTAMP"

"$PYTHON_BIN" "$SCRIPT_DIR/reflection/strategy_client.py" \
  --analysis-report "$ATTRIBUTION_REPORT" \
  --timestamp "$TIMESTAMP" \
  --output "$ADVICE_REPORT"

"$PYTHON_BIN" "$SCRIPT_DIR/refinement/refinement_client.py" \
  --advice-report "$ADVICE_REPORT" \
  --timestamp "$TIMESTAMP" \
  --output "$REFINED_REPORT"

"$PYTHON_BIN" "$SCRIPT_DIR/extract/extract_client.py" \
  --refined-strategy "$REFINED_REPORT" \
  --timestamp "$TIMESTAMP" \
  --output "$EXTRACT_REPORT"

"$PYTHON_BIN" "$SCRIPT_DIR/code_refine/code_refine_client.py" \
  --refined-strategy "$EXTRACT_REPORT" \
  --timestamp "$TIMESTAMP" \
  --output "$CODE_OUTPUT"

echo ""
echo "Pipeline completed."
echo "Attribution report: $ATTRIBUTION_REPORT"
echo "Advice report:      $ADVICE_REPORT"
echo "Refined report:     $REFINED_REPORT"
echo "Extract report:     $EXTRACT_REPORT"
echo "Code output:        $CODE_OUTPUT"
