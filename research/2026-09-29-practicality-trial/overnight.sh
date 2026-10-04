#!/usr/bin/env bash
# Overnight resume: wait for Claude session limit, then finish every runnable arm.
# Usage: ./overnight.sh          # wait until ~01:50 then run
#        ./overnight.sh now      # skip wait (limit already clear)
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
T="$(cd "$(dirname "$0")" && pwd)"
B="$HOME/gitClones/bench-corpus/trial-0929"
LOG="$T/logs/overnight.log"
mkdir -p "$T/logs"
exec > >(tee -a "$LOG") 2>&1

probe() {
  CLAUDE_CONFIG_DIR="$T/cfg" claude -p "Reply OK" --setting-sources "" --strict-mcp-config \
    --disable-slash-commands --no-session-persistence --model sonnet --tools "" \
    --output-format json < /dev/null | python3 -c 'import json,sys;d=json.load(sys.stdin);raise SystemExit(0 if not d.get("is_error") else 1)'
}

if [ "${1:-}" != "now" ]; then
  echo "$(date -Is) waiting for session limit (target ~01:50 Asia/Jerusalem)"
  now=$(date +%s)
  target=$(date -d 'today 01:52' +%s 2>/dev/null || date -d '01:52' +%s)
  if [ "$target" -le "$now" ]; then target=$((target + 86400)); fi
  # Sleep until target without probing (each probe burns a request)
  while [ "$(date +%s)" -lt "$target" ]; do
    left=$((target - $(date +%s)))
    echo "$(date -Is) sleeping ${left}s until probe window"
    sleep $((left > 600 ? 600 : (left > 0 ? left : 1)))
  done
  while ! probe; do
    echo "$(date -Is) still limited, retrying in 60s"
    sleep 60
  done
fi
echo "$(date -Is) API clear"

cd "$T"

echo "== deep research =="
(cd deepres && ./run.sh hyper r1_sqlite_wal || true)
(cd deepres && ./run.sh research r2_pep703 || true)
(cd deepres && ./run.sh hyper r2_pep703 || true)
(cd deepres && ./run.sh research r3_early_hints || true)
(cd deepres && ./run.sh hyper r3_early_hints || true)
python3 grade_facts.py deepres/questions.jsonl deepres/raw deepres/grades.jsonl || true

echo "== grepai =="
# wait up to 90m for index
for i in $(seq 1 90); do
  if grep -q "Initial scan complete" "$B/grepai-watch2.log" 2>/dev/null; then break; fi
  st=$( (cd "$B/corpus-grepai" && "$B/bin/grepai" status 2>/dev/null) || true)
  echo "grepai wait $i: $st"
  echo "$st" | grep -qiE '[1-9][0-9]* (file|chunk)' && break
  sleep 60
done
if (cd "$B/corpus-grepai" && "$B/bin/grepai" status 2>/dev/null | grep -qiE '[1-9]'); then
  ./drive.sh grepai 3 free
  ./drive.sh grepai 2 first
else
  echo "grepai index not ready — skip drives"
fi

echo "== SocratiCode index + drive =="
# Index via a short Claude session with MCP
if [ -f "$T/mcp/socraticode.json" ]; then
  INDEX_PROMPT='Index this codebase for SocratiCode (call the index / codebase_index tool). Working directory is the corpus. When indexing finishes, reply DONE.'
  (cd "$B/corpus-socraticode" && CLAUDE_CONFIG_DIR="$T/cfg" claude -p "$INDEX_PROMPT" \
    --mcp-config "$T/mcp/socraticode.json" --strict-mcp-config \
    --disable-slash-commands --no-session-persistence --setting-sources "" \
    --model sonnet --permission-mode bypassPermissions --output-format stream-json --verbose --max-turns 30 \
    --tools "" < /dev/null > "$T/logs/socraticode-index.jsonl" 2> "$T/logs/socraticode-index.err" || true)
  ./drive.sh socraticode 3 free || true
  ./drive.sh socraticode 2 first || true
fi

echo "== regrade §1 + aggregate =="
python3 grade_facts.py ../2026-09-03-graphify-vs-zg/questions.jsonl results/raw results/grades.jsonl || true
python3 aggregate.py results/raw results/grades.jsonl | tee "$T/logs/aggregate-final.txt" || true

echo "== no-vibes fresh runs =="
chmod +x novibes/run.sh novibes/drive.sh
(cd novibes && ./drive.sh 2) || true

echo "== PR review: code-review on planted + real =="
chmod +x prrev/run.sh
(cd prrev && ./run.sh code-review d1_planted 0 && ./run.sh code-review d2_real 0) || true

echo "== history recall retrieval (synthetic; no Claude) =="
chmod +x hist/run.sh
(cd hist && ./run.sh) || true

echo "== optional Opus sniff regrade =="
# keep local grades; uncomment to replace:
# python3 sniff/grade.py

echo "$(date -Is) overnight done — update README manually or say continue"
