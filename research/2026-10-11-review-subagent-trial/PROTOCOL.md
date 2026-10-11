Written: 2026-10-11T15:58:32+03:00

# PROTOCOL: does decision-review's reviewer subagent earn its cost?

Contract: v0.2. Type: trial. Run by: claude-opus-5-5 (parent session, inline); reviews by headless `claude -p`.

## Question (verbatim, research/TASKS.md P2)

> **[test] Reviewer subagent in `decision-review` (Opus 5.5 review S6).** `decision-review` l.59 adds a fresh-context reviewer subagent for diffs over ~200 lines; Anthropic's Opus 5 guide says not to use subagents to check your own work, while its Opus 5.5 playbook fans out reviews. On the next 2 large diffs, run the review with and without the subagent; count real findings each arm adds and the extra tokens/time. Keep it, drop it, or limit it to diffs this session didn't write. From `2026-10-06-opus-5-5-config-review` row S6.

Planned deviation from the item (user decision, 2026-10-11): past diffs whose bug a later commit fixed, instead of "the next 2 large diffs", so each input has a known bug; and one review per diff with findings tagged by source, instead of two separate reviews (user asked for few runs).

## Arms

- **main:** the candidates the parent review session finds itself.
- **subagent:** the candidates from the fresh-context reviewer subagent that `decision-review` l.59 spawns in the same review.

Both arms see the same diff, intent line, model and skill version. Skill: dotclaude `config/skills/decision-review/SKILL.md` at commit `746e62e` (clean). Prompt: `src/prompt.txt`.

## Inputs (`src/inputs.tsv`)

Repo: `~/gitClones/dotclaude`. Each review runs in a detached worktree at the commit, on `<commit>^..<commit>`; the fix commit is not visible from there.

| # | Commit reviewed | Size | Known bug, fixed later by |
|---|---|---|---|
| 1 | `71747d8` finish the remember port onto opencode's own SDK | 806+/12− | `5fc7568`: nonexistent SDK method (`session.message.list`) swallowed by a bare `catch {}`; wrong message shape parsed; `.replace()` fills only the first `{{TIME}}`/`{{BRANCH}}` |
| 2 | `2f5b895` make plan++ and review++ actually read-only | 839+/28− | `42e2724`: `git log --pretty=format:… --output=<file>` writes any file with no shell operator, bypassing the review++ allowlist |

Chosen by the parent from dotclaude `fix:` commits: diff over 200 lines, a fix commit whose message names the bug, code (not prose). Shown to the user before running.

## Metrics and grading rubric

Per input, per arm:
1. **Known bug caught:** yes / partly (names the code site but not the failure) / no, for each bug listed above.
2. **Unique real findings:** findings one arm reports that the other does not. Each finding graded by the parent against the code at the commit: **real** (a defect or a patch-vs-holds call the code supports), **false** (the code does not support it), **nit** (true but would not change the code).
3. **Cost:** total cost and wall time of the review (`--output-format json`); the subagent's share where the transcript gives it.

Grading is not blind (the parent knows the arm from the source tag); stated as a caveat.

## Repeats and decision rule

Repeats: 1 per input (2 reviews in total). Decision rule, fixed now:
- the subagent arm adds ≥1 real finding or a known-bug catch the main arm missed, on both inputs → **keep** l.59;
- on neither → **drop** l.59;
- on one → **keep**, verdict "unclear, n too small".
Cost is reported, not part of the rule.

## Outputs

`out/<n>.json` (raw `claude -p` output), `out/<n>.md` (the review text), `grades.md` (one row per finding). Harness: `scripts/run-review.sh`, rerunnable unchanged.
