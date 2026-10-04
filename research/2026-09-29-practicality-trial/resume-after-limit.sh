#!/usr/bin/env bash
# Run after Claude session limit resets (1:50am Asia/Jerusalem on 2026-09-29).
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
T="$(cd "$(dirname "$0")" && pwd)"
B="$HOME/gitClones/bench-corpus/trial-0929"
cd "$T"

echo "== probe =="
CLAUDE_CONFIG_DIR="$T/cfg" claude -p "Reply OK" --setting-sources "" --strict-mcp-config \
  --disable-slash-commands --no-session-persistence --model sonnet --tools "" \
  --output-format json < /dev/null | python3 -c 'import json,sys;d=json.load(sys.stdin);assert not d.get("is_error"), d.get("result"); print("ok", d.get("total_cost_usd"))'

echo "== deep research remaining =="
(cd deepres && ./run.sh hyper r1_sqlite_wal)
(cd deepres && ./run.sh research r2_pep703 && ./run.sh hyper r2_pep703)
(cd deepres && ./run.sh research r3_early_hints && ./run.sh hyper r3_early_hints)
python3 grade_facts.py deepres/questions.jsonl deepres/raw deepres/grades.jsonl

echo "== grepai status =="
(cd "$B/corpus-grepai" && "$B/bin/grepai" status) || true
if (cd "$B/corpus-grepai" && "$B/bin/grepai" status 2>/dev/null | grep -qiE '[1-9][0-9]* file'); then
  ./drive.sh grepai 3 free
  ./drive.sh grepai 2 first
  python3 grade_facts.py ../2026-09-03-graphify-vs-zg/questions.jsonl results/raw results/grades.jsonl
  python3 aggregate.py results/raw results/grades.jsonl
fi

echo "Next: index SocratiCode on corpus-socraticode, then drive.sh socraticode 3 free / 2 first"
echo "Optional: python3 sniff/grade.py to replace local sniff grades with Opus"
echo "done"
