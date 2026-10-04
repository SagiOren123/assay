#!/usr/bin/env bash
set -uo pipefail
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$BENCH/results/answers.jsonl"; : > "$OUT"
for f in "$BENCH"/results/raw/*/*/[0-9].jsonl; do
  [ -e "$f" ] || continue
  arm=$(basename "$(dirname "$(dirname "$f")")"); qid=$(basename "$(dirname "$f")"); rep=$(basename "$f" .jsonl)
  jq -R --arg a "$arm" --arg q "$qid" --arg r "$rep" -c \
     'fromjson? | select(.type=="result")|{arm:$a,qid:$q,rep:($r|tonumber),answer:(.result//"")}' "$f" 2>/dev/null | tail -1 >> "$OUT"
done
echo "wrote $OUT ($(wc -l < "$OUT") answers)"
