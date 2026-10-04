#!/usr/bin/env bash
# Grade a single answer line (arg $1 = one answers.jsonl object). Prints one grades.jsonl line.
set -uo pipefail
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
line="$1"
arm=$(jq -r .arm <<<"$line"); qid=$(jq -r .qid <<<"$line"); rep=$(jq -r .rep <<<"$line")
answer=$(jq -r .answer <<<"$line")
[ -z "$answer" ] && exit 0
q=$(jq -r --arg id "$qid" 'select(.id==$id)|.question' "$BENCH/questions.jsonl")
facts=$(jq -r --arg id "$qid" 'select(.id==$id)|.gold_facts|to_entries|map("\(.key+1). \(.value)")|join("\n")' "$BENCH/questions.jsonl")
total=$(jq -r --arg id "$qid" 'select(.id==$id)|.gold_facts|length' "$BENCH/questions.jsonl")

SCHEMA='{"type":"object","properties":{"covered":{"type":"integer"},"partial":{"type":"integer"},"missing":{"type":"integer"},"verdicts":{"type":"array","items":{"type":"object","properties":{"fact":{"type":"string"},"status":{"type":"string","enum":["covered","partial","missing"]},"quote":{"type":"string"}},"required":["fact","status","quote"]}}},"required":["covered","partial","missing","verdicts"]}'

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
[ -z "$g" ] && { echo "JUDGE_FAIL $arm/$qid/$rep" >&2; exit 0; }
jq -c --arg a "$arm" --arg q "$qid" --argjson r "$rep" --argjson t "$total" \
   '{arm:$a,qid:$q,rep:$r,total:$t,covered:.covered,partial:.partial,missing:.missing,
     score:(((.covered + 0.5*.partial)/$t)*1000|round/1000),verdicts:.verdicts}' <<<"$g"
