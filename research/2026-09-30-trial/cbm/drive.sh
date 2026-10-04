#!/usr/bin/env bash
# All §1 runs for 09-30: cbm free x3, cbm first x2, codegraph free x1 (drift check). 3 in parallel; skips finished runs.
set -uo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
QS=$(jq -r .id "$C/../../2026-09-03-graphify-vs-zg/questions.jsonl")
{ for r in 0 1 2; do for q in $QS; do echo "cbm $q $r free"; done; done
  for r in 0 1; do for q in $QS; do echo "cbm $q $r first"; done; done
  for q in $QS; do echo "codegraph $q 0 free"; done; } |
while read -r a q r p; do
  f="$C/results/raw/$p/$a/$q/$r.jsonl"
  [ -s "$f" ] && [ "$(jq -Rr 'fromjson?|select(.type=="result")|.is_error' "$f" | tail -1)" = false ] && continue
  echo "$a $q $r $p"
done | xargs -P 3 -L 1 "$C/run.sh"
echo "=== DRIVE COMPLETE ==="
