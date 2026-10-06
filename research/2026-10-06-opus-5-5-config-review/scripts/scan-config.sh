#!/usr/bin/env bash
# Scan dotclaude config at a given commit for lines that match guidance points in this run.
# Usage: scan-config.sh [DOTCLAUDE_DIR] [COMMIT]   (defaults: ~/gitClones/dotclaude, HEAD)
set -euo pipefail
repo=${1:-$HOME/gitClones/dotclaude}; rev=${2:-HEAD}
declare -A pat=(
  [G1-think-instructions]='think (carefully|hard|harder|step[- ]by[- ]step|deeply)|ultrathink|take a deep breath'
  [G2-verify-instructions]='double[- ]check|re-?verify|re-?check|final verification|verify (your|the) (work|answer|result)|subagent to verify'
  [G3-caps-emphasis]='\b(CRITICAL|IMPORTANT|MUST|NEVER|ALWAYS|MANDATORY|REQUIRED)\b'
  [G4-overtrigger]='(?i)if in doubt|proactively|always use|use this (skill|tool) (whenever|for any|for every)|before doing anything else|any (question|time)'
  [G5-reasoning-out]='(?i)(show|write out|explain|output|print) (your|its|the) (reasoning|thinking|thought)|chain[- ]of[- ]thought|<thinking>'
  [G6-subagent-push]='(?i)sub-?agents?|spawn|fan[- ]out|in parallel|Agent tool|Task tool'
  [G7-conservative-review]='(?i)only report|high[- ]confidence|be conservative|few(er)? findings|high-severity only|only (flag|list) '
  [G8-role-line]='(?i)^\s*(you are (a|an|the)|act as|as a senior)|senior engineer|world[- ]class'
  [G9-progress-scaffold]='(?i)after every \d+|summari[sz]e progress|status update every'
)
for k in $(printf '%s\n' "${!pat[@]}" | sort); do
  n=0
  while IFS= read -r f; do
    git -C "$repo" show "$rev:$f" | rg -n --pcre2 "${pat[$k]}" | sed "s|^|$k\t$f:|" || true
  done < <(git -C "$repo" ls-tree -r --name-only "$rev" config/CLAUDE.md config/rules config/agents config/hooks config/skills | rg '(\.md|\.sh)$' | rg -v '/(references?|reference-docs|examples?)/' || true)
done
