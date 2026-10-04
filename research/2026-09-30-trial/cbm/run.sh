#!/usr/bin/env bash
# §1 cbm arm, same harness as 2026-09-29-practicality-trial/run.sh (questions, base prompt, model, cfg, flags).
#   usage: run.sh <cbm|codegraph> <qid> <rep> <free|first>
set -uo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; T9="$C/../../2026-09-29-practicality-trial"
B9="$HOME/gitClones/bench-corpus/trial-0929"; B="$HOME/gitClones/bench-corpus/trial-0930"
export PATH="$B9/bin:$HOME/.local/bin:$PATH"
Q="$T9/../2026-09-03-graphify-vs-zg/questions.jsonl"; BASE="$T9/../2026-09-03-graphify-vs-zg/prompts/base.md"
ARM="$1"; QID="$2"; REP="$3"; PHASE="${4:-free}"
QUESTION=$(jq -r --arg id "$QID" 'select(.id==$id)|.question' "$Q"); [ -z "$QUESTION" ] && exit 64
case "$ARM" in
  cbm)       P=("$BASE" "$C/prompts/cbm.md"); MCP=(--mcp-config "$C/mcp/cbm.json"); FIRST='`mcp__cbm__search_graph`'; CORP="$B/corpus-cbm" ;;
  codegraph) P=("$BASE" "$T9/prompts/codegraph.md"); MCP=(--mcp-config "$T9/mcp/codegraph.json"); FIRST='`mcp__codegraph__codegraph_explore`'; CORP="$B9/corpus-codegraph" ;;
  *) exit 64 ;;
esac
SYS="$(cat "${P[@]}")"
if [ "$PHASE" = first ]; then SYS="$SYS

Retrieval procedure for this task (follow it):
- Your FIRST tool call must be $FIRST. Use it to discover where the relevant material lives before reading anything.
- After that, use native Grep/Glob/Read freely for focused follow-up.
- Return to it whenever you need to discover something new rather than confirm something known."; fi
OUT="$C/results/raw/$PHASE/$ARM/$QID"; mkdir -p "$OUT"
cd "$CORP" || exit 70
CLAUDE_CONFIG_DIR="$T9/cfg" claude -p "$QUESTION" \
  --disable-slash-commands --strict-mcp-config --no-session-persistence --setting-sources "" \
  --model sonnet --permission-mode bypassPermissions --output-format stream-json --verbose --max-turns 20 \
  --append-system-prompt "$SYS" --tools "Bash,Read,Grep,Glob" \
  --disallowedTools "Bash(codegraph:*),Bash(grepai:*),Bash(ripwire:*),Bash(graphify:*),Bash(codebase-memory-mcp:*)" \
  "${MCP[@]}" > "$OUT/$REP.jsonl" 2>"$OUT/$REP.err"
echo "[$PHASE/$ARM/$QID/$REP] rc=$? is_error=$(jq -Rr 'fromjson?|select(.type=="result")|.is_error' "$OUT/$REP.jsonl" | tail -1)"
