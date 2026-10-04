#!/usr/bin/env bash
# One rewrite: arm x draft x rep -> out/<arm>/<id>.<rep>.md
set -uo pipefail
S="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; CFG="$S/../cfg"
ARM="$1"; ID="$2"; REP="$3"
kind=$(jq -r --arg i "$ID" 'select(.id==$i)|.kind' "$S/drafts.jsonl")
case "$ARM" in
  rule)       SYS="$(cat "$S/prompts/rule.md")" ;;
  sharpening) SYS="Apply the skill below to the draft the user gives you. The user has pre-confirmed every edit you would suggest: skip the table and return only the final revised text.

$(cat "$S/prompts/sharpening.md")" ;;
  humanizer)  SYS="Apply the skill below to the draft the user gives you. Return only the final revised text.

$(cat "$S/prompts/humanizer.md")" ;;
esac
mkdir -p "$S/out/$ARM"; o="$S/out/$ARM/$ID.$REP"
cd "$S" && CLAUDE_CONFIG_DIR="$CFG" claude -p "Revise this $kind before it goes out. Keep every fact. Return only the revised text.

---
$(cat "$S/out/orig/$ID.md")" --model sonnet --tools "" --setting-sources "" --strict-mcp-config --disable-slash-commands \
  --no-session-persistence --append-system-prompt "$SYS" --output-format json > "$o.json"
jq -r .result "$o.json" > "$o.md"
