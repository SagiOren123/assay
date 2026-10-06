#!/usr/bin/env bash
# Count the explicit state fields the current config actually holds (aggregates only).
# Usage: scripts/state-inventory.sh   (run from the assay repo root)
set -uo pipefail
ASSAY=${ASSAY:-$HOME/gitClones/assay}
DOT=${DOT:-$HOME/gitClones/dotclaude}
ALLOWED='^(protocol|wip|review|done|abandoned)$'  # CONTRACT.md status set as of 2026-10-06 (was: protocol|wip|done|amended|abandoned)

echo "## Research runs: Status values (README header, first 15 lines)"
fd -t f -d 3 '^README.md$' "$ASSAY/research" -x sh -c 'head -15 "$1" | sed -n "s/^\**Status:\**:* *\**\([a-z]*\).*/\1/p" | head -1' _ {} \
  | sort | uniq -c
echo "values outside the CONTRACT set: $(fd -t f -d 3 '^README.md$' "$ASSAY/research" -x sh -c 'head -15 "$1" | sed -n "s/^\**Status:\**:* *\**\([a-z]*\).*/\1/p" | head -1' _ {} | rg -vc "$ALLOWED" || echo 0)"

echo; echo "## Contract runs (Contract: v0.1) and check-run result"
for r in $(rg -l '^Contract: v0.1' "$ASSAY"/research/*/README.md "$ASSAY"/research/*/*/README.md 2>/dev/null); do
  d=$(dirname "$r"); s=$(sed -n 's/^Status: *\([a-z]*\).*/\1/p' "$r" | head -1)
  "$ASSAY/bin/check-run" "$d" >/dev/null 2>&1; echo "$(basename "$d") status=$s check-run-exit=$?"
done

echo; echo "## TASKS.md checkbox states"
echo "open: $(rg -c '^- \[ \]' "$ASSAY/research/TASKS.md")  done: $(rg -c '^- \[x\]' "$ASSAY/research/TASKS.md")"
echo "open items under '## Done': $(sed -n '/^## Done/,$p' "$ASSAY/research/TASKS.md" | rg -c '^- \[ \]' || echo 0)"
echo "done items above '## Done': $(sed -n '1,/^## Done/p' "$ASSAY/research/TASKS.md" | rg -c '^- \[x\]' || echo 0)"

echo; echo "## Feedback ledger rows (decisions)"
rg -c '^\| 20[0-9][0-9]-' "$DOT/feedback/LEDGER.md" || echo 0

echo; echo "## Skill invocations logged by skill-telemetry (counts by skill name only)"
LOG=$HOME/.claude/logs/skill-usage.jsonl
[[ -f $LOG ]] && jq -r '.skill // .tool_input.skill // empty' "$LOG" 2>/dev/null | sort | uniq -c | sort -rn | head -15
echo "rows: $( [[ -f $LOG ]] && wc -l < "$LOG")"

echo; echo "## Skills with explicit step exit criteria ('Done when')"
rg -c 'Done when' "$DOT"/config/skills/*/SKILL.md | sed "s#$DOT/config/skills/##"
echo "skills total: $(fd -t f '^SKILL.md$' "$DOT/config/skills" -d 2 | wc -l)"
