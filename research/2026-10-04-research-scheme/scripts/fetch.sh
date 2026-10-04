#!/usr/bin/env bash
# Fetch each URL with assay's bin/fetch-url into sources/, append one row per URL to fetch-log.md.
# Usage: scripts/fetch.sh URL...   (run from anywhere; paths are relative to this run folder)
set -uo pipefail
RUN="$(cd "$(dirname "$0")/.." && pwd)"
FETCH="${FETCH_URL:-$HOME/gitClones/assay/bin/fetch-url}"
for url in "$@"; do
  ts=$(date -Iseconds)
  out=$("$FETCH" -o "$RUN/sources" -- "$url" 2>"$RUN/scripts/.last-stderr"); rc=$?
  if [ $rc -eq 0 ]; then res="saved \`$(basename "$out")\`"; else res="FAILED exit $rc: $(tail -n1 "$RUN/scripts/.last-stderr" | tr '|' '/')"; fi
  n=$(( $(grep -c '^| [0-9]' "$RUN/fetch-log.md") + 1 ))
  echo "| $n | $ts | $url | fetch-url | $res |" >> "$RUN/fetch-log.md"
  echo "$rc $url -> $out"; cat "$RUN/scripts/.last-stderr" | tail -n3
done
