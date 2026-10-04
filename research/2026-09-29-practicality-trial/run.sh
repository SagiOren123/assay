#!/usr/bin/env bash
# §1 code-intel trial: one run = arm x question x rep x phase -> results/raw/<phase>/<arm>/<qid>/<rep>.jsonl
# Questions and gold facts are the 09-03 set (../2026-09-03-graphify-vs-zg/questions.jsonl).
#   phase free  — tool available with its vendor guidance; the model chooses (adoption)
#   phase first — the tool's search must be the FIRST call, natives unlocked after (retrieval)
set -uo pipefail
T="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
B="$HOME/gitClones/bench-corpus/trial-0929"
export PATH="$B/bin:$HOME/.local/bin:$PATH"
Q="$T/../2026-09-03-graphify-vs-zg/questions.jsonl"
BASE="$T/../2026-09-03-graphify-vs-zg/prompts/base.md"
MODEL="${MODEL:-sonnet}"; MAX_TURNS="${MAX_TURNS:-20}"

ARM="$1"; QID="$2"; REP="$3"; PHASE="${4:-free}"
QUESTION=$(jq -r --arg id "$QID" 'select(.id==$id)|.question' "$Q")
[ -z "$QUESTION" ] && { echo "unknown question id: $QID" >&2; exit 64; }

P=("$BASE"); MCP=(); TOOLS="Bash,Read,Grep,Glob"
# Deny every other arm's CLI so no arm can borrow another's retrieval.
ALL_CLI=(codegraph grepai ripwire graphify)
case "$ARM" in
  grep)        FIRST="" ;;
  codegraph)   P+=("$T/prompts/codegraph.md"); MCP=(--mcp-config "$T/mcp/codegraph.json")
               FIRST='`mcp__codegraph__codegraph_explore`' ;;
  socraticode) P+=("$T/prompts/socraticode.md"); MCP=(--mcp-config "$T/mcp/socraticode.json")
               FIRST='`mcp__socraticode__codebase_search`' ;;
  grepai)      P+=("$T/prompts/grepai.md"); FIRST='`grepai search` (via Bash)' ;;
  ripwire)     P+=("$T/prompts/ripwire.md"); FIRST='`ripwire .` (via Bash, any verb)' ;;
  *) echo "unknown arm: $ARM" >&2; exit 64 ;;
esac
DENY=(); for c in "${ALL_CLI[@]}"; do [ "$c" = "$ARM" ] || DENY+=("Bash($c:*)"); done
SYS="$(cat "${P[@]}")"
if [ "$PHASE" = first ]; then
  [ -z "$FIRST" ] && { echo "grep arm has no first phase" >&2; exit 64; }
  SYS="$SYS

Retrieval procedure for this task (follow it):
- Your FIRST tool call must be $FIRST. Use it to discover where the relevant material lives before reading anything.
- After that, use native Grep/Glob/Read freely for focused follow-up.
- Return to it whenever you need to discover something new rather than confirm something known."
fi

OUT="$T/results/raw/$PHASE/$ARM/$QID"; mkdir -p "$OUT"
cd "$B/corpus-$ARM" || exit 70
start=$(date +%s.%N)
CLAUDE_CONFIG_DIR="$T/cfg" claude -p "$QUESTION" \
  --disable-slash-commands --strict-mcp-config --no-session-persistence --setting-sources "" \
  --model "$MODEL" --permission-mode bypassPermissions \
  --output-format stream-json --verbose --max-turns "$MAX_TURNS" \
  --append-system-prompt "$SYS" --tools "$TOOLS" \
  --disallowedTools "$(IFS=,; echo "${DENY[*]}")" \
  "${MCP[@]}" > "$OUT/$REP.jsonl" 2>"$OUT/$REP.err"
rc=$?
w=$(echo "$(date +%s.%N) - $start" | bc)
echo "{\"arm\":\"$ARM\",\"qid\":\"$QID\",\"rep\":$REP,\"phase\":\"$PHASE\",\"exit\":$rc,\"harness_wall_s\":$w}" > "$OUT/$REP.meta.json"
echo "[$PHASE/$ARM/$QID/$REP] rc=$rc is_error=$(jq -Rr 'fromjson?|select(.type=="result")|.is_error' "$OUT/$REP.jsonl" | tail -1) ${w}s"
