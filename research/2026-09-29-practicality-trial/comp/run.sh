#!/usr/bin/env bash
# §3 compression trial: arm x task x rep -> raw/<arm>/<tid>/<rep>.jsonl
set -uo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; T="$C/.."
B="$HOME/gitClones/bench-corpus/trial-0929"
export PATH="$B/bin:$HOME/.local/bin:$PATH"
ARM="$1"; TID="$2"; REP="$3"
Q=$(jq -r --arg id "$TID" 'select(.id==$id)|.question' "$C/tasks.jsonl")
EXTRA=(); ENV=()
case "$ARM" in
  none) ;;
  rtk) EXTRA=(--settings "$C/rtk-settings.json") ;;
  headroom) ENV=(ANTHROPIC_BASE_URL=http://127.0.0.1:8787) ;;
esac
OUT="$C/raw/$ARM/$TID"; mkdir -p "$OUT"
cd "$B/click-$ARM" || exit 70
env "${ENV[@]}" CLAUDE_CONFIG_DIR="$T/cfg" claude -p "$Q" \
  --disable-slash-commands --strict-mcp-config --no-session-persistence --setting-sources "" \
  --model sonnet --permission-mode bypassPermissions --output-format stream-json --verbose --max-turns 20 \
  --append-system-prompt "Answer from what you observe in the repository in the working directory. Be direct; no preamble." \
  --tools Bash,Read,Grep,Glob "${EXTRA[@]}" < /dev/null > "$OUT/$REP.jsonl" 2> "$OUT/$REP.err"
echo "[$ARM/$TID/$REP] rc=$? $(jq -Rr 'fromjson?|select(.type=="result")|"err=\(.is_error) $\(.total_cost_usd)"' "$OUT/$REP.jsonl")"
