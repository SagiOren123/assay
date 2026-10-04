#!/usr/bin/env bash
# Round 2: jina-embeddings-v2-base-code index.
#   zgonly_j   = zg search only, no file access (isolates the embedding-model change)
#   zgfirst_j  = vendor-intended pattern: zg for discovery, native Grep/Read for follow-up
set -uo pipefail
export PATH="$HOME/.local/bin:$PATH"
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CORPUS="$HOME/gitClones/bench-corpus/django"
ARM="$1"; QID="$2"
Q=$(jq -r --arg id "$QID" 'select(.id==$id)|.question' "$BENCH/questions.jsonl")
P=("$BENCH/prompts/base.md" "$BENCH/prompts/zg.md")
case "$ARM" in
  zgonly_j)  TOOLS="mcp__zvec_grep__zvec_grep_search" ;;
  zgfirst_j) TOOLS="mcp__zvec_grep__zvec_grep_search,Grep,Glob,Read"
             P+=("$BENCH/prompts/zg_first.md") ;;
esac
OUT="$BENCH/results/mini2/$ARM/$QID"; mkdir -p "$OUT"
cd "$CORPUS" || exit 70
CLAUDE_CONFIG_DIR="$BENCH/cfg" claude -p "$Q" \
  --disable-slash-commands --strict-mcp-config --no-session-persistence \
  --setting-sources "" --model sonnet --permission-mode bypassPermissions \
  --output-format stream-json --verbose --max-turns 20 \
  --append-system-prompt "$(cat "${P[@]}")" \
  --tools "$TOOLS" --mcp-config "$BENCH/mcp/zvec_grep.json" \
  > "$OUT/1.jsonl" 2>"$OUT/1.err"
echo "[$ARM/$QID] rc=$?"
