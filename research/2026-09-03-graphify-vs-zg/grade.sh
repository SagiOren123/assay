#!/usr/bin/env bash
# Blind LLM-judge over results/answers.jsonl -> results/grades.jsonl
set -uo pipefail
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$BENCH/results/grades.jsonl"; : > "$OUT"
SCHEMA='{"type":"object","properties":{"covered":{"type":"integer"},"partial":{"type":"integer"},"missing":{"type":"integer"},"verdicts":{"type":"array","items":{"type":"object","properties":{"fact":{"type":"string"},"status":{"type":"string","enum":["covered","partial","missing"]},"quote":{"type":"string"}},"required":["fact","status","quote"]}}},"required":["covered","partial","missing","verdicts"]}'
while IFS= read -r line; do
  arm=$(jq -r .arm <<<"$line"); qid=$(jq -r .qid <<<"$line"); rep=$(jq -r .rep <<<"$line")
  answer=$(jq -r .answer <<<"$line")
  [ -z "$answer" ] && { echo "WARN empty answer $arm/$qid/$rep" >&2; continue; }
  q=$(jq -r --arg id "$qid" 'select(.id==$id)|.question' "$BENCH/questions.jsonl")
  facts=$(jq -r --arg id "$qid" 'select(.id==$id)|.gold_facts|to_entries|map("\(.key+1). \(.value)")|join("\n")' "$BENCH/questions.jsonl")
  total=$(jq -r --arg id "$qid" 'select(.id==$id)|.gold_facts|length' "$BENCH/questions.jsonl")
  prompt="You are grading an answer about the Django codebase against a gold list of atomic facts.

QUESTION:
$q

GOLD FACTS (judge each independently):
$facts

ANSWER TO GRADE:
$answer

For each gold fact decide: covered (the answer states it), partial (gestures at it but is vague or names the wrong object), or missing.
For every verdict include a VERBATIM quote from the answer justifying it (empty string if missing).
Do not reward fluent prose that lacks the specific named objects. Return only JSON."
  g=$(CLAUDE_CONFIG_DIR="$BENCH/cfg" claude -p "$prompt" --model sonnet --no-session-persistence \
        --setting-sources "" --strict-mcp-config --disable-slash-commands \
        --output-format json --json-schema "$SCHEMA" --tools "" 2>/dev/null | jq -r '.result // empty')
  [ -z "$g" ] && { echo "WARN judge failed: $arm/$qid/$rep" >&2; continue; }
  jq -c --arg a "$arm" --arg q "$qid" --argjson r "$rep" --argjson t "$total" \
     '{arm:$a,qid:$q,rep:$r,total:$t,covered:.covered,partial:.partial,missing:.missing,
       score:(((.covered + 0.5*.partial)/$t)*1000|round/1000),verdicts:.verdicts}' <<<"$g" >> "$OUT"
  echo "graded $arm/$qid/$rep score=$(jq -r '.score' <<<"$(tail -1 "$OUT")")"
done < "$BENCH/results/answers.jsonl"
echo "wrote $OUT"
