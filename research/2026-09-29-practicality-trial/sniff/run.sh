#!/usr/bin/env bash
# §10 waste signal: sniff-detective alone vs + jscpd report. ARM in {plain,jscpd} -> out/<arm>/<rep>.jsonl
set -uo pipefail
S="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; T="$S/.."
B="$HOME/gitClones/bench-corpus/trial-0929"
ARM="$1"; REP="$2"
AGENT="$(awk '/^---$/ && c<2 {c++; next} c>=2' "$HOME/gitClones/dotclaude/custom/agents/sniff-detective.md")"
FILES="graphify/extractors/go.py, rust.py, zig.py, julia.py, powershell.py and elixir.py"
Q="Sniff these six files for waste: $FILES. Scope is the whole content of these files (not a diff); cross-file duplication among them is in scope."
[ "$ARM" = jscpd ] && Q="$Q

Deterministic duplication report for the same files (input to weigh, not a verdict):
$(cat "$S/jscpd.txt")"
mkdir -p "$S/out/$ARM"; cd "$B/sniff-target" || exit 70
CLAUDE_CONFIG_DIR="$T/cfg" claude -p "$Q" --disable-slash-commands --strict-mcp-config --no-session-persistence \
  --setting-sources "" --model sonnet --permission-mode bypassPermissions --output-format stream-json --verbose \
  --max-turns 40 --system-prompt "$AGENT" --tools Read,Grep,Glob,Bash < /dev/null > "$S/out/$ARM/$REP.jsonl" 2> "$S/out/$ARM/$REP.err"
echo "[$ARM/$REP] $(jq -Rr 'fromjson?|select(.type=="result")|"err=\(.is_error) $\(.total_cost_usd) turns=\(.num_turns)"' "$S/out/$ARM/$REP.jsonl")"
