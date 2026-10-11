#!/usr/bin/env bash
# Run one decision-review on input N (src/inputs.tsv) in a throwaway worktree; write out/N.json and log times to calls.log.
set -euo pipefail
run=$(cd "$(dirname "$0")/.." && pwd)
n=$1; repo=~/gitClones/dotclaude; scratch=${2:-/tmp/srtrial}
read -r _ c _ < <(awk -v n="$n" '$1==n' "$run/src/inputs.tsv")
subject=$(git -C "$repo" log -1 --format=%s "$c")
wt="$scratch/wt-$n"
mkdir -p "$scratch"
[[ -d $wt ]] || git -C "$repo" worktree add --detach "$wt" "$c" >/dev/null
prompt=$(sed -e "s/{{C}}/$c/g" -e "s|{{SUBJECT}}|$subject|" "$run/src/prompt.txt")
echo "$(date -Iseconds) start input=$n commit=$c" >> "$run/calls.log"
(cd "$wt" && claude -p "$prompt" --model claude-opus-5-5 --output-format json \
  --allowedTools 'Read' 'Grep' 'Glob' 'Skill' 'Agent' 'Bash(git diff:*)' 'Bash(git show:*)' 'Bash(git log:*)' 'Bash(rg:*)' 'Bash(fd:*)' \
  --disallowedTools 'Edit' 'Write' 'NotebookEdit') > "$run/out/$n.json"
echo "$(date -Iseconds) end input=$n" >> "$run/calls.log"
git -C "$repo" worktree remove --force "$wt"
