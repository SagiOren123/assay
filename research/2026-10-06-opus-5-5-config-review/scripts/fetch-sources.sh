#!/usr/bin/env bash
# Fetch the official sources for this run as markdown (docs serve <url>.md) and log each attempt.
set -euo pipefail
run=$(cd "$(dirname "$0")/.." && pwd)
log="$run/fetch-log.md"
while read -r url; do
  [[ -z $url || $url == \#* ]] && continue
  t=$(date -Iseconds)
  out=$(~/gitClones/assay/bin/fetch-url -o "$run/sources" "$url" 2>&1) && res="saved $(basename "$(tail -1 <<<"$out")")" || res="failed: $(tail -1 <<<"$out")"
  printf '| %s | %s | bin/fetch-url | %s |\n' "$t" "$url" "$res" >> "$log"
  echo "$res  <- $url"
done
