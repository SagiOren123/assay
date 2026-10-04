#!/usr/bin/env bash
# §10 PR-platform review: same diffs through code-review skill / ocr / pr-agent notes.
# Arms that need extra API keys record setup cost and skip the model call.
set -uo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; T="$C/.."
B="$HOME/gitClones/bench-corpus/trial-0929"
export PATH="$B/bin:$HOME/.local/bin:$PATH"
ARM="$1"; DID="$2"; REP="${3:-0}"
DIFF=$(jq -r --arg id "$DID" 'select(.id==$id)|.diff' "$C/diffs.jsonl")
OUT="$C/raw/$ARM/$DID"; mkdir -p "$OUT"
CORP="$B/click-src"
PROMPT="Review this git diff for real defects. Be specific (file:line). Ignore style nits.

DIFF:
$(cat "$C/$DIFF")
"
case "$ARM" in
  code-review)
    # mattpocock skill as system prompt body
    SKILL="$HOME/gitClones/dotclaude/repos/skills/skills/engineering/code-review/SKILL.md"
    BODY=$(awk '/^---$/ && c<2 {c++; next} c>=2' "$SKILL")
    cd "$CORP"
    CLAUDE_CONFIG_DIR="$T/cfg" claude -p "$PROMPT" \
      --system-prompt "$BODY" \
      --disable-slash-commands --strict-mcp-config --no-session-persistence --setting-sources "" \
      --model sonnet --permission-mode bypassPermissions --output-format stream-json --verbose --max-turns 15 \
      --tools Read,Grep,Glob,Bash < /dev/null > "$OUT/$REP.jsonl" 2> "$OUT/$REP.err"
    ;;
  ocr)
    # open-code-review CLI if installed; else note setup
    if command -v ocr >/dev/null 2>&1 || [ -x "$B/ext/open-code-review/bin/ocr" ]; then
      OCR_BIN=$(command -v ocr || echo "$B/ext/open-code-review/bin/ocr")
      cd "$CORP"
      # review the planted commit range
      "$OCR_BIN" review --commit 511366e 2> "$OUT/$REP.err" | tee "$OUT/$REP.txt" >/dev/null || true
      # also keep a jsonl stub for cost if ocr used claude underneath — usually separate API
      printf '{"type":"result","is_error":false,"result":%s,"total_cost_usd":null,"num_turns":null}\n' \
        "$(python3 -c 'import json,sys; print(json.dumps(open(sys.argv[1]).read()))' "$OUT/$REP.txt")" > "$OUT/$REP.jsonl"
    else
      echo "ocr not installed; setup notes in setup.md" > "$OUT/$REP.err"
      printf '{"type":"result","is_error":true,"result":"ocr not installed","total_cost_usd":0,"num_turns":0}\n' > "$OUT/$REP.jsonl"
    fi
    ;;
  pr-agent|repowise|sentrux)
    echo "$ARM needs cloud/API setup — see setup.md" > "$OUT/$REP.err"
    printf '{"type":"result","is_error":true,"result":"skipped: needs external API","total_cost_usd":0,"num_turns":0}\n' > "$OUT/$REP.jsonl"
    ;;
  *) echo "unknown arm $ARM"; exit 2 ;;
esac
echo "[$ARM/$DID/$REP] $(jq -Rr 'fromjson?|select(.type=="result")|"err=\(.is_error) $\(.total_cost_usd)"' "$OUT/$REP.jsonl" | tail -1)"
