#!/usr/bin/env bash
# Run the unmodified floor-guard reference on each recent commit vs its parent, in a detached worktree.
set -uo pipefail
FG="$(pwd)/floor-guard.mjs"; W="${CLAUDE_JOB_DIR:-/tmp}/tmp/fg-wt"
for repo in ~/gitClones/dotclaude ~/vscode-projects/deckgl-map ~/gitClones/offline-bundles ~/gitClones/codex; do
  for c in $(git -C "$repo" log --since=2026-08-01 --format=%h); do
    git -C "$repo" rev-parse -q --verify "$c^" >/dev/null || continue
    rm -rf "$W"; git -C "$repo" worktree add -q --detach "$W" "$c" 2>/dev/null || continue
    out=$(cd "$W" && node "$FG" --base "$c^" 2>&1); rc=$?
    files=$(git -C "$repo" diff --name-only "$c^" "$c" | wc -l)
    jq -nc --arg repo "$(basename "$repo")" --arg c "$c" --arg subj "$(git -C "$repo" log -1 --format=%s "$c")" \
      --argjson rc "$rc" --argjson files "$files" --arg out "$out" '{repo:$repo,commit:$c,subject:$subj,files:$files,rc:$rc,out:$out}'
    git -C "$repo" worktree remove --force "$W"
  done
done > replay.jsonl
jq -r '"\(.rc) \(.repo) \(.commit) files=\(.files) \(.subject[:50])"' replay.jsonl
