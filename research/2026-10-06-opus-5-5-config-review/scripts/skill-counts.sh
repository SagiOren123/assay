#!/usr/bin/env bash
# Count skill invocations per skill from the skill-telemetry log (PostToolUse(Skill) hook).
set -euo pipefail
log=${1:-$HOME/.claude/logs/skill-usage.jsonl}
jq -r '.skill' "$log" | sort | uniq -c | sort -rn
printf 'rows: %s, first: %s, last: %s\n' "$(wc -l < "$log")" "$(head -1 "$log" | jq -r .ts)" "$(tail -1 "$log" | jq -r .ts)"
