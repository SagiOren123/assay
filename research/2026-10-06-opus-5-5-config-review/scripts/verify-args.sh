#!/usr/bin/env bash
# Print the args of each `verify` skill call from the skill-telemetry log.
# Its output was appended to skill-counts.out on 2026-10-06 (see README amendment A5).
set -euo pipefail
log=${1:-$HOME/.claude/logs/skill-usage.jsonl}
jq -c 'select(.skill=="verify") | {ts, args, cwd}' "$log"
