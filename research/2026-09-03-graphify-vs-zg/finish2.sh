#!/usr/bin/env bash
# Wait for the both arm, aggregate, then grade all answers 8-way in parallel.
set -uo pipefail
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "### waiting for both arm ($(date +%H:%M:%S))"
while ps -eo cmd | grep -q '[d]rive.sh both'; do sleep 15; done
echo "### both arm done ($(date +%H:%M:%S))"

"$BENCH/aggregate.sh"
"$BENCH/answers.sh"

echo "### grading $(wc -l < "$BENCH/results/answers.jsonl") answers, 8-way parallel ($(date +%H:%M:%S))"
: > "$BENCH/results/grades.jsonl"
# one judge call per answer line, 8 concurrent; append atomically (lines are small)
mapfile -t LINES < "$BENCH/results/answers.jsonl"
printf '%s\0' "${LINES[@]}" \
  | xargs -0 -P 8 -I{} "$BENCH/grade_one.sh" {} \
  >> "$BENCH/results/grades.jsonl" 2>"$BENCH/results/grade_errors.log"

echo "### GRADING COMPLETE ($(date +%H:%M:%S)) graded=$(wc -l < "$BENCH/results/grades.jsonl") failures=$(grep -c JUDGE_FAIL "$BENCH/results/grade_errors.log" 2>/dev/null || echo 0)"
