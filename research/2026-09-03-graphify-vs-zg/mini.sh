#!/usr/bin/env bash
# Forced-tool mini test: grep-only arm vs zg-only arm. No Bash in either arm,
# so neither can escape to the other's retrieval path.
set -uo pipefail
export PATH="$HOME/.local/bin:$PATH"
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CORPUS="$HOME/gitClones/bench-corpus/django"
ARM="$1"; QID="$2"
Q=$(jq -r --arg id "$QID" 'select(.id==$id)|.question' "$BENCH/questions.jsonl")
P=("$BENCH/prompts/base.md")
MCP=()
case "$ARM" in
  greponly) TOOLS="Grep,Glob,Read" ;;
  zgonly)   TOOLS="mcp__zvec_grep__zvec_grep_search"
            P+=("$BENCH/prompts/zg.md"); MCP=(--mcp-config "$BENCH/mcp/zvec_grep.json") ;;
esac
OUT="$BENCH/results/mini/$ARM/$QID"; mkdir -p "$OUT"
cd "$CORPUS" || exit 70
CLAUDE_CONFIG_DIR="$BENCH/cfg" claude -p "$Q" \
  --disable-slash-commands --strict-mcp-config --no-session-persistence \
  --setting-sources "" --model sonnet --permission-mode bypassPermissions \
  --output-format stream-json --verbose --max-turns 20 \
  --append-system-prompt "$(cat "${P[@]}")" \
  --tools "$TOOLS" "${MCP[@]}" > "$OUT/1.jsonl" 2>"$OUT/1.err"
echo "[$ARM/$QID] rc=$?"
