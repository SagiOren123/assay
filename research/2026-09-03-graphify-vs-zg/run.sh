#!/usr/bin/env bash
# One benchmark run: arm x question x rep -> results/raw/<arm>/<qid>/<rep>.jsonl
set -uo pipefail
export PATH="$HOME/.local/bin:$PATH"

BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CORPUS="${CORPUS:-$HOME/gitClones/bench-corpus/django}"
MODEL="${MODEL:-sonnet}"
MAX_TURNS="${MAX_TURNS:-20}"

ARM="$1"; QID="$2"; REP="$3"

QUESTION=$(jq -r --arg id "$QID" 'select(.id==$id)|.question' "$BENCH/questions.jsonl")
[ -z "$QUESTION" ] && { echo "unknown question id: $QID" >&2; exit 64; }

PROMPT_FILES=("$BENCH/prompts/base.md")
MCP_FLAGS=()
# Deny rules HARD-enforce the arm boundary even if the model improvises.
DENY=""
case "$ARM" in
  control)  DENY="Bash(graphify:*)" ;;
  graphify) PROMPT_FILES+=("$BENCH/prompts/graphify.md") ;;
  zg)       PROMPT_FILES+=("$BENCH/prompts/zg.md")
            MCP_FLAGS=(--mcp-config "$BENCH/mcp/zvec_grep.json")
            DENY="Bash(graphify:*)" ;;
  both)     PROMPT_FILES+=("$BENCH/prompts/graphify.md" "$BENCH/prompts/zg.md")
            MCP_FLAGS=(--mcp-config "$BENCH/mcp/zvec_grep.json") ;;
  *) echo "unknown arm: $ARM" >&2; exit 64 ;;
esac
DENY_FLAGS=(); [ -n "$DENY" ] && DENY_FLAGS=(--disallowedTools "$DENY")

OUT="$BENCH/results/raw/$ARM/$QID"; mkdir -p "$OUT"

cd "$CORPUS" || exit 70
start=$(date +%s.%N)
CLAUDE_CONFIG_DIR="$BENCH/cfg" claude -p "$QUESTION" \
  --disable-slash-commands \
  --strict-mcp-config \
  --no-session-persistence \
  --setting-sources "" \
  --model "$MODEL" \
  --permission-mode bypassPermissions \
  --output-format stream-json --verbose \
  --max-turns "$MAX_TURNS" \
  --append-system-prompt "$(cat "${PROMPT_FILES[@]}")" \
  --tools Bash,Read,Grep,Glob \
  "${DENY_FLAGS[@]}" \
  "${MCP_FLAGS[@]}" \
  > "$OUT/$REP.jsonl" 2>"$OUT/$REP.err"
rc=$?
end=$(date +%s.%N)
w=$(echo "$end - $start" | bc)
echo "{\"arm\":\"$ARM\",\"qid\":\"$QID\",\"rep\":$REP,\"exit\":$rc,\"harness_wall_s\":$w}" > "$OUT/$REP.meta.json"
err=$(jq -r 'select(.type=="result")|.is_error' "$OUT/$REP.jsonl" 2>/dev/null|tail -1)
echo "[$ARM/$QID/$REP] rc=$rc is_error=$err ${w}s"
