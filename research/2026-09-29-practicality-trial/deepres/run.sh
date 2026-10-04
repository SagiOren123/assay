#!/usr/bin/env bash
# §13 deep research: research (mattpocock) vs hyperresearch. ARM in {research,hyper}; one project dir per run.
set -uo pipefail
D="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; T="$D/.."
B="$HOME/gitClones/bench-corpus/trial-0929"
ARM="$1"; QID="$2"
Q=$(jq -r --arg id "$QID" 'select(.id==$id)|.question' "$D/questions.jsonl")
P="$B/proj-$ARM-$QID"; rm -rf "$P"
case "$ARM" in
  research) mkdir -p "$P/.claude/skills" && cp -r "$HOME/gitClones/dotclaude/repos/skills/skills/engineering/research" "$P/.claude/skills/"
            (cd "$P" && git init -q); PROMPT="Use the research skill to answer this question. Wait for the research to finish, then reply with the full findings, citing sources inline.

$Q"; BUDGET=5 ;;
  hyper)    cp -r "$B/proj-hyper" "$P"; sed -i "s|$B/proj-hyper/|$P/|" "$P/.claude/settings.json"
            PROMPT="Use the hyperresearch skill to answer this question. When the pipeline finishes, reply with the full final report, citing sources inline.

$Q"; BUDGET=20 ;;
esac
OUT="$D/raw/$ARM"; mkdir -p "$OUT"; cd "$P" || exit 70
start=$(date +%s)
PATH="$B/hr2-venv/bin:$PATH" CLAUDE_CONFIG_DIR="$T/cfg" timeout 7200 claude -p "$PROMPT" --no-session-persistence --setting-sources project \
  --strict-mcp-config --model sonnet --permission-mode bypassPermissions --output-format stream-json --verbose \
  --max-budget-usd "$BUDGET" < /dev/null > "$OUT/$QID.jsonl" 2> "$OUT/$QID.err"
echo "{\"arm\":\"$ARM\",\"qid\":\"$QID\",\"exit\":$?,\"wall_s\":$(( $(date +%s) - start ))}" > "$OUT/$QID.meta.json"
echo "[$ARM/$QID] $(cat "$OUT/$QID.meta.json") $(jq -Rr 'fromjson?|select(.type=="result")|"err=\(.is_error) sub=\(.subtype) $\(.total_cost_usd) turns=\(.num_turns)"' "$OUT/$QID.jsonl")"
