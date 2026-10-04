#!/usr/bin/env bash
# Run one arm across all questions x reps, skipping runs that already succeeded.
set -uo pipefail
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ARM="$1"; REPS="${2:-3}"
LOCK="$BENCH/.lock.$ARM"
if ! mkdir "$LOCK" 2>/dev/null; then echo "ERROR: driver for arm $ARM already running (lock $LOCK)" >&2; exit 75; fi
trap 'rmdir "$LOCK" 2>/dev/null' EXIT
QIDS=$(jq -r .id "$BENCH/questions.jsonl")
for rep in $(seq 0 $((REPS-1))); do
  for qid in $QIDS; do
    f="$BENCH/results/raw/$ARM/$qid/$rep.jsonl"
    if [ -s "$f" ] && [ "$(jq -r 'select(.type=="result")|.is_error' "$f" 2>/dev/null|tail -1)" = "false" ]; then
      echo "[$ARM/$qid/$rep] skip (already done)"; continue
    fi
    "$BENCH/run.sh" "$ARM" "$qid" "$rep"
  done
done
echo "=== ARM $ARM COMPLETE ==="
