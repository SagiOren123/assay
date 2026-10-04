#!/usr/bin/env bash
# All arms x tasks x reps for §3, sequential; skips runs that already succeeded.
set -uo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; REPS="${1:-3}"
for rep in $(seq 0 $((REPS-1))); do
  for tid in $(jq -r .id "$C/tasks.jsonl"); do
    for arm in none rtk headroom; do
      f="$C/raw/$arm/$tid/$rep.jsonl"
      [ -s "$f" ] && [ "$(jq -Rr 'fromjson?|select(.type=="result")|.is_error' "$f" | tail -1)" = false ] && continue
      "$C/run.sh" "$arm" "$tid" "$rep"
    done
  done
done
echo "=== comp COMPLETE ==="
