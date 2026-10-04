# research skill vs plain prompt — 2026-10-03

Status: done

**Question.** Does the global `research` skill (mattpocock, 8 lines: background agent, primary sources, one cited Markdown file) answer better than a one-line prompt instruction? Is a deep-research pipeline needed?

**Verdict: the plain prompt is enough for answers.** It matched quality (mean 0.939 vs 0.914, n=1 per cell, inside judge noise) at **3.4× lower cost and 3.6× less wall time**. The skill earns its place only when you want the work **non-blocking** and **saved as a cited note**. No local research skill and no deep-research pipeline.

## Arms

| Arm | Prompt |
|---|---|
| `research` | "Use the research skill to answer this question. Wait for the research to finish, then reply with the full findings, citing sources inline." (skill copied into the run's project) |
| `prompt` | "Research this question against primary sources (official docs, source code, specs, first-party APIs), not secondary write-ups; follow every claim back to the source that owns it. Reply with the findings, citing each claim's source inline." (no skill) |

`claude -p`, `claude-sonnet-5-5`, isolated config (`../2026-09-29-practicality-trial/cfg`), `--setting-sources project`, $1.60 cap per run, one fresh git-init project per run. Harness: [`run.sh`](run.sh). Grading: [`../2026-09-29-practicality-trial/grade_facts.py`](../2026-09-29-practicality-trial/grade_facts.py) (blind Sonnet judge, covered=1, partial=0.5).

## Questions

[`questions.jsonl`](questions.jsonl): r1–r3 are copied from the 09-29 deepres set. r4 is new. Its gold facts come from the MCP spec **2026-07-28** transport pages (`docs/specification/2026-07-28/basic/transports/`), a revision published after the model's training data, so answering from memory fails it.

## Results

| Q | prompt | research |
|---|---:|---:|
| r1 SQLite WAL (8) | 0.875 | 0.938 |
| r2 PEP 703 (9) | 0.944 | 0.944 |
| r3 HTTP 103 (8) | 0.938 | 0.875 |
| r4 MCP transports 2026-07-28 (10) | **1.000** | 0.900 |
| **mean** | **0.939** | 0.914 |
| cost (4 runs) | **$0.64** | $2.19 |
| wall (4 runs) | **177 s** | 641 s |
| fetches per run | 3–5 WebFetch | 7–24 WebFetch (+ WebSearch, Bash) |
| unique URLs cited | 3–5 | 8–20 |

Raw runs are in `raw/<arm>/<qid>.jsonl`; verdicts with quotes are in [`grades.jsonl`](grades.jsonl).

- **Misses are mostly judge-level partials.** The answer had the fact but phrased it narrowly, e.g. "checkpoints run at 1000 pages" without saying they copy WAL into the db. Only one fact went fully missing: prompt/r1 left out that WAL mode persists across connections.
- **Neither arm fell back on stale memory for r4.** Both reported that sessions, the GET stream and `Last-Event-ID` were removed, and both described MRTR and `subscriptions/listen`.
- **The skill reads more** (2–5× the sources) but the extra reading didn't improve the graded answer. Its notes are saved in [`notes/`](notes/), 89–169 lines each with a full source list.
- **The skill wrote its note to `./research/<slug>.md`** because the scratch repo had no convention. In this repo, `CLAUDE.md` points it at `research/YYYY-MM-DD-<slug>/`.

## Caveats

- n=1 per cell. The 0.025 gap in means is noise. What the data does support is the cost and time gap.
- All 4 questions are bounded fact lookups. Synthesis and breadth questions, where a pipeline like hyperresearch claims its edge, were not tested. That arm was dropped by choice (budget: under $15 total). This run cost about $3 including grading.
- The grader prompt still says "answer about a codebase" (inherited from 09-29). Same rubric for both arms.

## Not tested, and why

| Candidate | Why not |
|---|---|
| `hyperresearch` | dropped by user. Its installer also writes `research/`, `CLAUDE.md` and `.claude/` hooks into the project, which would collide with this repo's `research/` |
| `199-biotechnologies/claude-deep-research-skill` | rated skip on 09-29 and 09-30 (a rigid report generator that writes to `~/Documents`) |
| `last30days` | social-recency signal (Reddit/X/HN), needs API keys. A different job |
| `gpt-researcher` | a standalone app. Its `SKILL.md` is for developing the app |
| `karpathy/autoresearch` | an LLM-training experiment loop, not research |

## Use

- **Quick answer:** ask in plain words with "use primary sources, cite inline".
- **Answer you want to keep, or to run while you work:** `/research`. It writes the cited note into `research/YYYY-MM-DD-<slug>/`.
