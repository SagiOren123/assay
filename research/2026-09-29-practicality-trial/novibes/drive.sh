#!/usr/bin/env bash
set -uo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPS="${1:-2}"
for rep in $(seq 0 $((REPS-1))); do
  for tid in $(jq -r .id "$C/tasks.jsonl"); do
    for arm in none hook; do
      f="$C/raw/$arm/$tid/$rep.jsonl"
      if [ -s "$f" ] && [ "$(jq -Rr 'fromjson?|select(.type=="result")|.is_error' "$f" | tail -1)" = false ]; then
        continue
      fi
      "$C/run.sh" "$arm" "$tid" "$rep"
    done
  done
done
