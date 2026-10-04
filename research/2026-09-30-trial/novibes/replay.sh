#!/usr/bin/env bash
# Pipe each real turn's final message into no-vibes.sh as a Stop event; record exit code + reason.
set -uo pipefail
NV="$HOME/gitClones/dotclaude/repos/no-vibes/no-vibes.sh"
i=0
jq -c 'select(.proj | startswith("-tmp-") | not)' turns.jsonl | while IFS= read -r t; do
  payload=$(jq -c '{hook_event_name:"Stop", stop_hook_active:false, last_assistant_message:.final}' <<<"$t")
  err=$(printf '%s' "$payload" | bash "$NV" 2>&1 >/dev/null); rc=$?
  jq -c --argjson i "$i" --argjson rc "$rc" --arg err "$(head -1 <<<"$err")" '{i:$i, rc:$rc, reason:$err, proj, prompt, final, cmds, edits:(.edits//0)}' <<<"$t"
  i=$((i+1))
done > replay.jsonl
jq -r '.rc' replay.jsonl | sort | uniq -c
jq -r 'select(.rc==2) | .reason' replay.jsonl | sort | uniq -c
