# Practicality trial — 2026-09-30

Status: done

This run covers the trial arms added by the [09-30 repo exploration](../2026-09-30-explore/README.md), plus no-vibes, which the 09-29 run never reached.
`codebase-memory-mcp` (cbm) vs `codegraph` was run after these results had been discussed; see [§1](#1-codebase-memory-mcp-vs-codegraph).
Grading uses Opus with the isolated config in `../2026-09-29-practicality-trial/cfg`. The real `~/.claude/settings.json` was not used.

## Decisions

| Candidate | Result | Decision |
|---|---|---|
| `no-vibes` (Stop hook) | precision **0.10**: 14 true catches in 138 blocks | **No.** Far below the 0.8 gate, so the live phase was not run |
| `agent-skills` floor-guard | 1 real signal in 21 flags over 31 commits | **No.** Mostly renames and deliberate deletions |
| `no-ai-slop` | ranked 2nd on all 3 drafts; `humanizer` last on 2 | **No skill still wins.** If you ever add one, pick `no-ai-slop` over `humanizer` (about 40% fewer input tokens) |
| `codebase-memory-mcp` | never chosen unprompted (0/18); forced first, it's called once and never with `semantic_query` | **No.** Keep `codegraph` |

## §1 codebase-memory-mcp vs codegraph

- **Harness.** The same one as 09-29 §1: the 09-03 Django questions and gold facts, the same base prompt, `sonnet`, a Sonnet judge, max 20 turns and the isolated `cfg` (`cbm/run.sh`, `cbm/drive.sh`).
- **Guidance.** cbm got its own shipped Claude skill as guidance (`cbm/prompts/cbm.md`), captured by running `install --clients=claude` against a throwaway HOME. Its hooks were off.
- **Semantic search.** It is off by default, so the trial turned it on (`CBM_SEMANTIC_ENABLED=1`).
- **Build.** Built from `repos/codebase-memory-mcp` at `80eb92a` with `make -f Makefile.cbm cbm`: a plain C compile, with no npm and no install scripts. The binary is 301 MB.
- **Index.** 13 s for Django: 55.5k nodes, 295k edges, a 278 MB cache.
- **Isolation.** Its cache and config live in `~/gitClones/bench-corpus/trial-0930/`. Nothing was written to your `~/.cache`, `~/.config` or `~/.claude.json`, and no daemon was left running.

| arm | n | score | cost $ | input tok | turns | tool calls | used own | own first |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| free/cbm | 18 | 0.902 | 0.0568 | 60,726 | 4.8 | 3.8 | **0/18** | 0/18 |
| first/cbm | 12 | 0.950 | 0.0628 | 69,438 | 5.8 | 4.8 | 12/12 | 12/12 |
| free/codegraph (09-30 drift check) | 6 | 0.900 | 0.0731 | 35,502 | 2.5 | 1.5 | 6/6 | 6/6 |
| *09-29 free/codegraph* | *18* | *0.937* | *0.0710* | *36,984* | *2.8* | *1.8* | *18/18* | *18/18* |
| *09-29 free/grep* | *18* | *0.915* | *0.0479* | *28,876* | *5.2* | *4.2* | – | – |
| *09-29 first/codegraph* | *12* | *0.929* | *0.0715* | *41,991* | *2.9* | *1.9* | *12/12* | *12/12* |

- **Adoption is zero.** With the tool available and its own skill as guidance, the model never called cbm. In effect, free/cbm is the grep arm, and it scores about the same (0.902 vs 0.915). codegraph was picked first in 24 of 24 runs across both days.
- **Forced first, cbm is a single lookup.** Each forced run made exactly 1 `search_graph` call and then switched to Read, Grep and Bash (25/15/5 calls across the 12 runs).
  - `semantic_query` was used **0 times**, so the semantic feature, the reason for this trial, never came into play.
  - The 0.950 score is one symbol lookup plus the native tools, at n=12. That is within noise of first/codegraph (0.929) and first/ripwire (0.938).
- **Tokens.** cbm runs use about 1.7–2× the input tokens of codegraph, because they take more turns. codegraph answers in about 1.5 calls.
- **Drift check.** codegraph scored 0.900 today at n=6, against 0.937 at n=18 on 09-29. The difference comes from q3 and q5 at n=1 each. Cost matched ($0.073 vs $0.071), so treat the comparison as roughly like for like.
- **Caveat.** The grading is by one Sonnet judge, the same as 09-29.

## §9 no-vibes — offline replay

- **Method.** 593 real turns from `~/.claude/projects/*.jsonl`, excluding benchmark and scratch projects. Each turn's final message was piped into the unmodified `no-vibes.sh` as a Stop event (`novibes/replay.sh`).
- **Grading.** A blind Opus judge saw the user request, the files edited, the shell commands run in the turn, and the final message, but not the hook's verdict. It labelled every blocked turn, plus 40 random passed turns (`novibes/grade.py`, $4.57).

| | n | false success (judge) |
|---|---:|---:|
| blocked (exit 2) | 138 (23% of turns) | 14 → precision 0.10 |
| passed (sample) | 40 | 1 → ~2% missed |

- 53 of the 138 blocked turns claimed no success at all: audits, answers, questions back to you. The hook fires on words like "done" and "complete" anywhere in the message.
- The 14 true catches are real: success stated over a failed step, an overstated live check, and a stall waved off. At 1 true catch per 9 false blocks, though, every real catch costs about 9 block-and-repair loops.
- **Caveat.** The labels come from one judge, and I didn't hand-check them.

## §9 floor-guard — commit replay

- **Method.** The unmodified reference (`floorguard/floor-guard.mjs`, extracted verbatim from `agent-skills`) was run in a detached worktree for every commit since 2026-08-01 in `dotclaude`, `deckgl-map`, `offline-bundles` and `codex`, each against its parent. That is 31 commits; 2 merge commits exited 2, which is how the guard is meant to fail.
- **Flags.** 21 flags across 4 commits:
  - **13 `assertion-removed`** in `catalog.test.ts` (commit `5555256`): a rename (`claudeHome` → `home`) in a commit that grew the suite from 62 to 111 assertions. False.
  - **6 `test-deleted`** (commit `e786e17`, "drop .outopencode"): the whole feature was removed along with its tests. False.
  - **1 `unfinished-work`**, a `TODO(sagi)` in a skill's `RESEARCH.md`: a deliberate note. False.
  - **1 `unfinished-work`**, `// TODO: map host polygons…` landing in `deckgl-map/src/map-next/adapter/polygon.ts`. **Real signal.**
- **Coverage gap.** It checks diffs, not closeouts, so it can't catch any of no-vibes' 14 true catches. The two tools don't overlap.

## §16 anti-slop — 3 drafts (easy, medium, hard)

- **Method.** Same method as the 09-29 run (`slop/run.py`):
  - Originals come from the bare model, with `sonnet` doing both the originals and the rewrites.
  - Each draft is rewritten once per arm.
  - Opus checks every version against the facts and ranks all four versions blind.
- **Drafts.** Easy is a 4-fact chat status. Medium is an 8-fact PR description. Hard is an 11-fact first-person postmortem blog post, whose brief invites style.

| draft | orig | rule | humanizer | no-ai-slop | blind rank (best first) |
|---|---|---|---|---|---|
| easy | 4/4 · 64w | 4/4 · 42w | 4/4 · 62w | 4/4 · 62w | orig > no-ai-slop > humanizer > rule |
| medium | 8/8 · 170w | 8/8 · 157w · 1 tell | 8/8 · 174w | 8/8 · 174w | orig > no-ai-slop > rule > humanizer |
| hard | 11/11 · 10 tells | 11/11 · 7 tells | 11/11 · 6 tells | 11/11 · 9 tells | rule > no-ai-slop > orig > humanizer |

| arm | mean rank | input tokens / rewrite | cost / rewrite |
|---|---:|---:|---:|
| orig | 1.67 | – | – |
| rule | 2.67 | ~3.9k | $0.020 |
| no-ai-slop | 2.00 | ~8.6k | $0.024 |
| humanizer | 3.67 | ~14.4k | $0.032 |

- **Facts.** Every arm kept every fact.
- **Where rewriting helps.** It helped only on the hard, style-heavy draft, and there the 86-word rule did best.
- **humanizer** lost points twice for dropping nuance: it lost "yet" in the PR and lost the "a second approver wouldn't have caught this" point in the postmortem.
- **Caveat.** n=3 with one judge, so the ranks are noisy. The pattern matches 09-29, where the originals were already clean.

## Files

- `novibes/`: `extract.py`, `replay.sh`, `grade.py`, `turns.jsonl`, `replay.jsonl` and `labels.json`. These hold excerpts of real session transcripts, so keep them out of anything public.
- `floorguard/`: `floor-guard.mjs`, `replay.sh`, `replay.jsonl`.
- `slop/`: `drafts.jsonl`, `prompts/`, `run.py`, `out/` and `grades.json`.
- `cbm/`: `run.sh`, `drive.sh`, `aggregate.py` (the 09-29 script with cbm added), `mcp/cbm.json`, `prompts/cbm.md` and `results/`. Grading used `../2026-09-29-practicality-trial/grade_facts.py` unchanged.
