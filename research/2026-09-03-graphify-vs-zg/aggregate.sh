#!/usr/bin/env bash
set -uo pipefail
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$BENCH/results/results.csv"
echo "arm,qid,rep,exit,input_tok,output_tok,cache_read_tok,cache_creation_tok,duration_ms,duration_api_ms,num_turns,cost_usd,tool_calls,tool_breakdown" > "$OUT"
for f in "$BENCH"/results/raw/*/*/[0-9].jsonl; do
  [ -e "$f" ] || continue
  arm=$(basename "$(dirname "$(dirname "$f")")"); qid=$(basename "$(dirname "$f")"); rep=$(basename "$f" .jsonl)
  meta="$(dirname "$f")/$rep.meta.json"; ec=$(jq -r '.exit // ""' "$meta" 2>/dev/null)
  res=$(jq -Rc 'fromjson? | select(.type=="result")' "$f" 2>/dev/null | tail -1)
  [ -z "$res" ] && { echo "WARN no result event: $f" >&2; continue; }
  tb=$(jq -R 'fromjson? | select(.type=="assistant")|.message.content[]?|select(.type=="tool_use")|.name' -r "$f" 2>/dev/null | sort | uniq -c | sort -rn | awk '{printf "%s:%s;",$2,$1}')
  tc=$(jq -R 'fromjson? | select(.type=="assistant")|.message.content[]?|select(.type=="tool_use")|.name' -r "$f" 2>/dev/null | wc -l)
  echo "$res" | jq -r --arg a "$arm" --arg q "$qid" --arg r "$rep" --arg e "$ec" --arg tc "$tc" --arg tb "$tb" '
    [$a,$q,$r,$e,(.usage.input_tokens//0),(.usage.output_tokens//0),
     (.usage.cache_read_input_tokens//0),(.usage.cache_creation_input_tokens//0),
     (.duration_ms//0),(.duration_api_ms//0),(.num_turns//0),(.total_cost_usd//0),$tc,$tb]|@csv' >> "$OUT"
done
echo "wrote $OUT ($(( $(wc -l < "$OUT") - 1 )) rows)"
