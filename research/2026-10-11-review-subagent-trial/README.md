# Reviewer subagent in decision-review: does it earn its cost? (2026-10-11)

Status: done
Reviewed by: sagi, 2026-10-11
Date: 2026-10-11 (run); no web sources
Run by: claude-opus-5-5 (parent, inline, default effort); reviews by headless `claude -p --model claude-opus-5-5` (default effort), plain prompt in `src/prompt.txt`, decision-review at dotclaude `746e62e`
Contract: v0.2
Type: trial

## Question

See [PROTOCOL.md](PROTOCOL.md) (TASKS.md item verbatim, plus the planned deviation).

## Verdict

**Keep the reviewer subagent in `decision-review` l.59.** Confidence: low. On both inputs the subagent found a real defect the main session missed, which is the PROTOCOL's keep rule:
- input 1: one of the known bugs, `.replace()` filling only the first placeholder [P `grades.md`; fix `5fc7568`];
- input 2: a `~/` path that blocks plan++'s own save [P `grades.md`; `2f5b895:.outopencode/plugins/guard.js` l.88].

Its cost: ~~57% and 25%~~ 58% and 27% of each review's input tokens (amended, see below); it ran in parallel, so it added little wall time [P `out/usage.tsv`, transcript timestamps]. Low confidence because n = 1 review per input: a second inline review might have found the same things; and the grader was not blind.

The other branch of the question ("limit it to diffs this session didn't write") is not tested here: both diffs were written by other sessions.

## Method

Two past dotclaude commits over 200 lines, each with a bug that a later commit fixed (PROTOCOL.md, Inputs). One headless `decision-review` per commit (`scripts/run-review.sh N`), in a throwaway worktree at the commit, so the fix wasn't visible. The review tagged each candidate [main], [subagent] or [both] (`src/prompt.txt`). The parent graded unique findings and known-bug catches (`grades.md`) against the code at the commit or the later fix; findings not checked are marked ungraded. Token use from the transcripts (`scripts/usage.sh` → `out/usage.tsv`). Selection: no review dropped. Log: [`fetch-log.md`](fetch-log.md).

## Results

| Input | Known bugs caught (main / subagent) | Unique real (main / subagent) | Ungraded unique | Total cost | Subagent share of input tokens | Wall time |
|---|---|---|---|---|---|---|
| 1 `71747d8` | 2 of 3 / 3 of 3 | 1 / 2 (+2 nits) | 2 / 3 | $1.74 | 58% | 4 min 19 s |
| 2 `2f5b895` | 1 of 1 / 1 of 1 | 0 / 1 | 1 / 4 | $1.26 | 27% | 3 min 7 s |

All numbers from `grades.md`, `out/N.json` and `out/usage.tsv`; wall times from the main transcripts' first and last timestamps (`calls.log` brackets them: 4 min 20 s, 3 min 11 s). Most findings were [both]: the subagent mainly duplicates, and the main session re-checked the subagent's claims before merging (out/1.md and out/2.md, Checked).

## Lessons (inference)

- Inference: the subagent's value is the tail, a few defects the main pass misses, not the bulk; on the basis of the two catches above. That fits the playbook's "split the work and check each result" more than the Opus 5 guide's warning, but n is 2.
- Inference: the cost is mostly tokens, not time, because the subagent runs in parallel; on the basis of `out/usage.tsv` and `calls.log`.

## Unverified / caveats

- n = 1 review per input, no repeat: run-to-run noise in the main pass isn't known, so a subagent-only catch might be found by a rerun of the main pass alone.
- The grader (the parent session) saw the arm tags, so grading was not blind. 10 unique findings are ungraded.
- The [main]/[subagent] tags are the review session's own report, not checked against its transcript.
- The reviews ran probes that wrote files in their throwaway worktrees (out/2.md, Blocker 1: "A real `git diff --output=written.txt` … created the file"), although the prompt said read-only; the worktrees were removed after each review. `--allowedTools` did not stop it.
- The share above uses input tokens (cache reads + writes) only. `total_cost_usd` includes the subagent: the deduplicated transcript sums match `out/N.json` `modelUsage` (QA).
- Both diffs were written by other sessions, so "limit to diffs this session didn't write" is untested.

## Reproduce

1. Inputs: dotclaude at commits `71747d8`, `2f5b895` (reviewed), `5fc7568`, `42e2724` (their fixes); `decision-review` skill at dotclaude `746e62e`, installed as `~/.claude/skills/decision-review`; this run's `src/prompt.txt`, `src/inputs.tsv`, `scripts/run-review.sh`, `scripts/usage.sh`.
2. Copy `scripts/` and `src/` into a scratch folder (e.g. `/tmp/srtrial-repro/`), with empty `out/` beside them, so outputs never land in this run. Run `scripts/run-review.sh 1 /tmp/srtrial-repro/wt` and `… 2 …` (model claude-opus-5-5, default effort), then `scripts/usage.sh`.
3. For each review, list the [main]-only and [subagent]-only findings, and whether each known bug in PROTOCOL.md Inputs was caught and by which arm. Grade each unique finding real / false / nit against the code at the commit.
4. Apply the PROTOCOL.md decision rule and write your verdict before reading Same result.

## Same result

- Verdict: keep l.59 (the subagent adds a real finding the main arm missed on both inputs).
- Key claims: the known `--output` bug caught by both arms on input 2; on input 1 the subagent catches the `.replace` first-only bug.
- May drift: exact finding counts, cost and tokens (model sampling, pricing).

## Deviations and amendments

- 2026-10-11, deviation (planned, user decision before PROTOCOL.md): past diffs with a later fix instead of the next 2 large diffs; one review per diff with source tags instead of two separate reviews.
- 2026-10-11, deviation: grading covers only unique findings and known bugs; 10 unique findings left ungraded, since none of them could change the decision rule's outcome (each input already met it).

- 2026-10-11, amendment (after QA, by the parent): the subagent shares 57% / 25% were wrong; `scripts/usage.sh` counted each API message once per content block. Fixed to one row per message id; shares now 58% / 27%, matching `out/N.json` `modelUsage`. Verdict unchanged.

## Relation to earlier runs

Tests row S6 of `2026-10-06-opus-5-5-config-review`. It's the first v0.2 trial to reach `review` (`2026-10-06-precedence-line` was abandoned).

## QA statement
QA by: claude-opus-5-5 (fresh QA session), 2026-10-11. Checked: 4 [P] claims (all in Verdict) + 11 others (Results table: known-bug counts, unique real/nits, ungraded counts, cost, wall time; grades.md rows: input 1 Should 2, Should 6, Should 10, `||` nit, input 2 Should 1, input 2 known bug) against out/1.md, out/2.md, out/*.json (`modelUsage`, `subagent_stats`), out/usage.tsv, calls.log, the review transcripts, and dotclaude `71747d8`, `2f5b895`, `5fc7568`, `42e2724`.
Result: 14 ok / 1 wrong / 0 not found. Reproduce section followed: partly, outcome: not rerun.
Scope: the verdict answers the PROTOCOL.md question as asked: partly — the "limit it to diffs this session didn't write" option is untested (both diffs from other sessions), and arms are source tags in one review, not with/without runs, so the extra tokens/time of the subagent are a share of one run, not a measured difference.

- Verdict l.19 and Results "Subagent share" column: 57% / 25% is wrong. `scripts/usage.sh` sums usage over every transcript line, but each assistant message is logged once per content block with the same usage, so tokens are counted ~1.7–2x (usage.tsv `calls` 37/27/11/24 vs 22/15/6/12 distinct `message.id`). Deduped by `message.id`, cache read + write is 1,119,213 subagent / 807,401 main (input 1) and 241,314 / 666,582 (input 2), which sums exactly to `out/N.json` `modelUsage`. Fix: 58% and 27%; in `usage.sh` add `group_by(.message.id)|map(.[0])` before summing. Verdict unchanged.
- Results l.34 note (not counted wrong): wall times 4 min 19 s / 3 min 7 s match the main transcripts' first/last timestamps, not `calls.log` (4 min 20 s / 3 min 11 s) as cited. Fix: name the transcripts as the source, or use the calls.log values.
- Reproduce: scripts and paths are right and outputs land in the scratch copy (run-review.sh writes to its own parent's `out/` and `calls.log`); gaps: no command to install decision-review at `746e62e`, and `usage.sh` carries the overcount above.
