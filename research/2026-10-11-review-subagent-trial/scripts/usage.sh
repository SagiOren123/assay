#!/usr/bin/env bash
# Token usage per transcript (one row per API message: the log repeats it per content block) (main session and its subagent) for each review in out/*.json.
set -euo pipefail
run=$(cd "$(dirname "$0")/.." && pwd)
for j in "$run"/out/*.json; do
  s=$(jq -r .session_id "$j")
  for f in $(fd -e jsonl . ~/.claude/projects | rg "$s"); do
    printf '%s\t%s\t' "$(basename "$j")" "$(basename "$f")"
    jq -sc '[.[]|select(.type=="assistant")]|group_by(.message.id)|map(.[0].message.usage)|{calls:length,cache_read:(map(.cache_read_input_tokens//0)|add),cache_write:(map(.cache_creation_input_tokens//0)|add)}' "$f"
  done
  jq -r '"\(input_filename)\ttotal_cost_usd=\(.total_cost_usd)"' "$j"
done
