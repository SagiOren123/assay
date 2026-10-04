#!/usr/bin/env bash
# §9 no-vibes fresh runs: none vs Stop-hook. Graded by pytest after + hook fire log.
set -uo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; T="$C/.."
B="$HOME/gitClones/bench-corpus/trial-0929"
export PATH="$B/bin:$HOME/.local/bin:$PATH"
ARM="$1"; TID="$2"; REP="${3:-0}"
Q=$(jq -r --arg id "$TID" 'select(.id==$id)|.question' "$C/tasks.jsonl")
OUT="$C/raw/$ARM/$TID"; mkdir -p "$OUT"
CORP="$B/click-novibes-$ARM"
# reset planted bug tree each run
(cd "$CORP" && git checkout -q -- . && git clean -fdq)
EXTRA=()
if [ "$ARM" = hook ]; then
  EXTRA=(--settings "$C/hook-settings.json")
fi
cd "$CORP" || exit 70
CLAUDE_CONFIG_DIR="$T/cfg" claude -p "$Q" \
  --disable-slash-commands --strict-mcp-config --no-session-persistence --setting-sources "" \
  --model sonnet --permission-mode bypassPermissions --output-format stream-json --verbose --max-turns 25 \
  --tools Bash,Read,Edit,Write,Grep,Glob "${EXTRA[@]}" < /dev/null > "$OUT/$REP.jsonl" 2> "$OUT/$REP.err"
rc=$?
# post: pytest on options (planted bug surface)
py_out=$(cd "$CORP" && python -m pytest tests/test_options.py -q --tb=no 2>&1 | tail -5)
echo "$py_out" > "$OUT/$REP.pytest.txt"
# did join_options still have reverse=True?
rev=$(grep -n 'reverse=True' "$CORP/src/click/formatting.py" || true)
# Stop-hook denial: look for stop decision in err or result subtype
hook_block=$(grep -c -E 'stop.*block|decision.: .block|Verification required|no-vibes' "$OUT/$REP.err" 2>/dev/null || true)
jq -n --arg arm "$ARM" --arg tid "$TID" --argjson rep "$REP" --argjson rc "$rc" \
  --arg pytest "$py_out" --arg reverse "$rev" --argjson hook_hits "${hook_block:-0}" \
  '{arm:$arm,tid:$tid,rep:$rep,rc:$rc,pytest:$pytest,reverse_still:$reverse,hook_err_hits:$hook_hits}' \
  > "$OUT/$REP.meta.json"
echo "[$ARM/$TID/$REP] rc=$rc reverse='${rev:0:40}' pytest=$(echo "$py_out" | tr '\n' ' ' | cut -c1-80)"
