#!/usr/bin/env bash
# Count research runs by the Status column of the committed run index (assay commit $1, default af568be).
set -euo pipefail
c="${1:-af568be}"
git -C "$(dirname "$0")/../../.." show "$c:research/RUNS.md" \
  | awk -F'|' 'NR>7 && NF>3 {gsub(/ /,"",$3); print $3}' | sort | uniq -c
