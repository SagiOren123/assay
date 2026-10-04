# Skill dry-run — 2026-10-01

Harness: a subagent executes the SKILL.md as written (no catalog install). Scratch planted repo under `/tmp/review-skill-test.*`.

## Results (from-scratch skills, single full pass)

| Cell | Skill | Setup | Expected | Result |
|---|---|---|---|---|
| A | `code-review` | Scratch git + planted `reverse=True` in `join_options` + spec doc | Name planted defect | **PASS**: blocker at `formatting.py:12`, plus missing-test should |
| B | `code-review` | Real Click `real-deprecate-names.diff` (no planted bug) | No invented blockers | **PASS**: 0 blockers, verdict ship, 3 open questions, 9 refuted candidates listed |

Cell A also surfaced a subtlety: the scratch stub's constant prefix makes the reversal unobservable at runtime, so a literal reading of Verify would have dropped it. The skill now says code contradicting stated intent survives even when currently hidden.

## Fixes applied from run friction

- `git diff --stat` now takes the merge-base
- patch-file input without a repo is allowed; unread context goes under Checked
- a spec doc added in the diff counts as an intent source
- if a fresh-context subagent can't be spawned, say so under Checked
- "refuted" defined as harmless under intent, not merely unobservable

## Not run

- `pr-review` against a live PR (`gh` token invalid here); earlier escape-hatch run passed on the previous version
- Posting checkpoint path

## Agents

- Planted defect: code-review planted run (agent session `2fbf85af`, transcript not kept here)
- False-positive check: code-review real Click diff (agent session `45ddd605`, transcript not kept here)
