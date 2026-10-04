#!/usr/bin/env bash
# Generate the original drafts: bare model, default voice, no skills.
set -uo pipefail
S="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; CFG="$S/../cfg"; mkdir -p "$S/out/orig"
while IFS= read -r l; do
  id=$(jq -r .id <<<"$l"); [ -s "$S/out/orig/$id.md" ] && continue
  p="$(jq -r '.brief + "\n\nFacts to include:\n" + (.facts|map("- "+.)|join("\n")) + "\n\nReturn only the text."' <<<"$l")"
  (cd "$S" && CLAUDE_CONFIG_DIR="$CFG" claude -p "$p" --model sonnet --tools "" --setting-sources "" --strict-mcp-config \
     --disable-slash-commands --no-session-persistence --output-format json | jq -r .result > "$S/out/orig/$id.md") &
done < "$S/drafts.jsonl"; wait; wc -w "$S"/out/orig/*.md
