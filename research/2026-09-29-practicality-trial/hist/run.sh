#!/usr/bin/env bash
# §20 synthetic history recall — retrieval hit rate (no Claude required).
# rg: keyword-OR over synth/claude-style/*.jsonl
# ctx: natural-language search over imported ctx-history-jsonl-v2 (trial-agent only)
set -euo pipefail
C="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
B="$HOME/gitClones/bench-corpus/trial-0929"
export CTX_DATA_ROOT="${CTX_DATA_ROOT:-$B/hist-ctx-data}"
export PATH="$B/bin:$PATH"
python3 "$C/grade_retrieval.py"
