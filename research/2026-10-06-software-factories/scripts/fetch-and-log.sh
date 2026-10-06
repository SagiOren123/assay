#!/usr/bin/env bash
# Fetch each URL into ../sources with bin/fetch-url and append one fetch-log row per URL.
set -uo pipefail
run="$(cd "$(dirname "$0")/.." && pwd)"
n=$(rg -c '^\| [0-9]+ \|' "$run/fetch-log.md" || echo 0)
for u in "$@"; do
  n=$((n+1)); t=$(date -Iseconds)
  out=$("$run/../../bin/fetch-url" -o "$run/sources" "$u" 2>&1); rc=$?
  res=$(printf '%s' "$out" | tail -3 | tr '\n|' '  ' | cut -c1-300)
  printf '| %s | %s | %s | fetch-url | rc=%s %s |\n' "$n" "$t" "$u" "$rc" "$res" >> "$run/fetch-log.md"
  printf '%s rc=%s %s\n' "$n" "$rc" "$res"
done
