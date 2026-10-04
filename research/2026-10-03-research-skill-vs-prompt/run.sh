#!/usr/bin/env bash
# research skill vs plain prompt: one headless run = ARM x QID -> raw/<arm>/<qid>.jsonl
# Harness pattern and isolated config from ../2026-09-29-practicality-trial/deepres/run.sh.
set -euo pipefail

usage() {
    cat <<'EOF'
Usage: run.sh ARM QID
  ARM  research | prompt
  QID  an id from questions.jsonl
Env: MODEL (default sonnet), BUDGET_USD (default 2), WORK (scratch dir for per-run projects)
EOF
}
[[ "${1:-}" == -h || "${1:-}" == --help ]] && { usage; exit 0; }
(($# == 2)) || { usage >&2; exit 64; }

D="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CFG="$D/../2026-09-29-practicality-trial/cfg"
SKILL="$HOME/.claude/skills/research"
MODEL="${MODEL:-sonnet}"
BUDGET="${BUDGET_USD:-2}"
WORK="${WORK:?set WORK to a scratch directory}"
ARM="$1" QID="$2"

Q="$(jq -r --arg id "$QID" 'select(.id==$id)|.question' "$D/questions.jsonl")"
[[ -n "$Q" ]] || { echo "unknown question id: $QID" >&2; exit 64; }

P="$WORK/proj-$ARM-$QID"
rm -rf "$P" && mkdir -p "$P" && git -C "$P" init -q
case "$ARM" in
research)
    mkdir -p "$P/.claude/skills" && cp -rL "$SKILL" "$P/.claude/skills/research"
    PROMPT="Use the research skill to answer this question. Wait for the research to finish, then reply with the full findings, citing sources inline.

$Q"
    ;;
prompt)
    PROMPT="Research this question against primary sources (official docs, source code, specs, first-party APIs), not secondary write-ups; follow every claim back to the source that owns it. Reply with the findings, citing each claim's source inline.

$Q"
    ;;
*) echo "unknown arm: $ARM" >&2; exit 64 ;;
esac

OUT="$D/raw/$ARM"
mkdir -p "$OUT"
start=$(date +%s)
rc=0
(cd "$P" && CLAUDE_CONFIG_DIR="$CFG" timeout 1800 claude -p "$PROMPT" --no-session-persistence \
    --setting-sources project --strict-mcp-config --model "$MODEL" --permission-mode bypassPermissions \
    --output-format stream-json --verbose --max-budget-usd "$BUDGET" \
    </dev/null >"$OUT/$QID.jsonl" 2>"$OUT/$QID.err") || rc=$?
printf '{"arm":"%s","qid":"%s","exit":%d,"wall_s":%d}\n' "$ARM" "$QID" "$rc" "$(($(date +%s) - start))" >"$OUT/$QID.meta.json"
echo "[$ARM/$QID] exit=$rc $(jq -Rr 'fromjson? | select(.type=="result") | "err=\(.is_error) $\(.total_cost_usd) turns=\(.num_turns)"' "$OUT/$QID.jsonl")"
