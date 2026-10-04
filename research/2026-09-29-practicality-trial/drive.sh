#!/usr/bin/env bash
# All questions x reps for one arm+phase, sequential, lock-protected; skips runs that already succeeded.
set -uo pipefail
T="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ARM="$1"; REPS="${2:-3}"; PHASE="${3:-free}"
LOCK="$T/.lock.$PHASE.$ARM"
mkdir "$LOCK" 2>/dev/null || { echo "driver for $PHASE/$ARM already running" >&2; exit 75; }
trap 'rmdir "$LOCK" 2>/dev/null' EXIT
for rep in $(seq 0 $((REPS-1))); do
  for qid in $(jq -r .id "$T/../2026-09-03-graphify-vs-zg/questions.jsonl"); do
    f="$T/results/raw/$PHASE/$ARM/$qid/$rep.jsonl"
    [ -s "$f" ] && [ "$(jq -Rr 'fromjson?|select(.type=="result")|.is_error' "$f" | tail -1)" = false ] && continue
    "$T/run.sh" "$ARM" "$qid" "$rep" "$PHASE"
  done
done
echo "=== $PHASE/$ARM COMPLETE ==="
