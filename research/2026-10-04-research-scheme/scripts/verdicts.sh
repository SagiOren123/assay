#!/usr/bin/env bash
# Per 2026-10-03 run: words in the "## Verdict" section, [P]/[U] markers in it, crude hedge-word count.
# Usage: scripts/verdicts.sh RESEARCH_DIR
set -euo pipefail
cd "$1"
for d in 2026-10-03-*/; do
  v=$(sed -n '/^## Verdict/,/^## /p' "$d/README.md")
  echo "| ${d%/} | $(echo "$v"|wc -w) | $(echo "$v"|grep -o '\[P'|wc -l) | $(echo "$v"|grep -o '\[U'|wc -l) | $(echo "$v"|grep -o -i -E '\b(likely|probably|may|might|unclear|mixed|weak|unverified|not verified)\b'|wc -l) |"
done
