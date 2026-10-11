# ASD-STE100 trial — 2026-10-02

Status: abandoned
Abandoned: 2026-10-09, by the user, before review. The trial and Amendment 1 (Issue 9 re-test) are complete; their findings stand as unreviewed (no A4 QA). Follow-up A/B tests in `research/TASKS.md` are not pursued from this run.

Does the [asd-ste100 skill](https://github.com/danyuchn/asd-ste100-skill) (MIT, v0.4.0, `7d4a135`) earn a place over the one-line prompt in [karpathy's tweet](https://x.com/karpathy/status/2105819303471976479) ("explain in ASD-STE100", softened to "80% of the way")? The trial ran on 8 real texts from this repo, under `src/`:
- 4 **explain** items (the tweet's use): catalog sync, the slop trial harness, codegraph/graphify routing, and the custom-row filing rule.
- 4 **rewrite** items (the skill's use): the static-performance description, the checkpoint rule, the 09-29 status line, and the 09-30 cbm findings.

**Harness:** adapted from `../2026-09-30-trial/slop/run.py`. It uses the isolated `cfg/` from 09-29. Sonnet writes; Opus does the fact check, grades the reader answers and ranks the versions blind. A fresh Sonnet "reader" answers 2–3 gold questions per item from the output text alone. The upstream `scripts/ste-lint.py` counts hard violations. Run it with `python3 run.py`; all outputs are cached in `out/` and the raw data is in `grades.json`.

## Decision

**No skill.** Gate 1 holds: the `ste100` one-liner matches or beats the skill on every metric, at a third of the input tokens. If you want STE-style output, add "Write in ASD-STE100." (or the 80% variant) to the prompt. Phase B (writing our own skill) does not run.

## Results (n = 8 items per arm)

| arm | facts kept | distorted | reader | mean rank (1 = best) | firsts | lint hard / item | words | input tok | cost / item |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| none | 57/57 | 0 | 0.96 | 2.25 | 2 | 1.8 | 293 | 4.1k | $0.018 |
| ste100 | 56/57 | 1 | **1.00** | **2.12** | **3** | 0.4 | 323 | 4.1k | $0.024 |
| ste80 | 56/57 | 1 | 0.90 | 2.88 | 1 | 0.2 | 298 | 4.1k | $0.022 |
| skill | 56/57 | 1 | 0.96 | 2.75 | 2 | **0.1** | **268** | 11.4k | $0.035 |

Split by set, reader score: explain 0.92 / 1.00 / 1.00 / 1.00 and rewrite 1.00 / 1.00 / 0.79 / 0.92 (in arm order none / ste100 / ste80 / skill).

## What the numbers say

- **Lint compliance is the only thing the skill wins.** It has the fewest violations and the shortest text, but neither turned into better reader scores or ranks. In other words, a lower lint count does not mean a reader understands the text better.
- **Every STE arm made exactly one distortion.** No arm got the hedges right every time:
  - `skill` attached "high-confidence" to the analysis instead of the findings (r_desc).
  - `ste100` turned "look up facts that can be found" into "look up each fact" (r_rule).
  - `ste80` dropped "roughly" from "roughly like for like" (r_findings).
- **Splitting sentences can cut a causal link.** In r_findings, `skill` and `ste80` turned "use more tokens *because* they take more turns" into two sentences with no "because". The reader then answered "not stated". The upstream skill's keep-modality guard does not cover it. *Corrected 2026-10-06:* this is not an STE failure mode but a breach of it. Issue 9 Rule 4.4 says "Use connecting words and connecting phrases to connect sentences that contain related topics" (p. 1-4-7), and BECAUSE is an approved word. Likewise the dropped "roughly": APPROXIMATELY is approved, so STE never required losing the hedge.
- **Every gap is one item.** At n = 8, all the differences are within noise. Several reader misses are judge quibbles: in e_filing/none and r_desc/ste80, the answers are defensible. The `none` arm is already strong because these sources were edited for prose earlier, so the one-liners and the skill had little to fix.

## Caveats

- One Opus judge, one Sonnet writer and one sample per cell.
- The fact lists are hand-written. The high `added` counts in the explain set are elaborations that go beyond the listed facts, not errors.
- The repo texts were already clean. A trial on raw, unedited agent output could favour STE more.

## Amendment 1 — Issue 9 re-test (2026-10-06)

The 10-02 trial had no copy of the standard: its idea of STE came from the upstream skill's own paraphrase and lint. The user supplied ASD-STE100 Issue 9 (2025-01-15; `sources/INDEX.md`). The user's question: the one-line prompt "80% of the way to ASD-STE100" vs the skill vs no prompt, measured against the real standard. The design and decision rule were fixed before any model call in `issue9-protocol.md`. Run with `python3 -I issue9.py UPSTREAM_DIR` (upstream re-cloned at `7d4a135`). Outputs are in `out-issue9/`, raw data in `grades-issue9.json`, and the printed report in `report-issue9.txt`.

**Setup.** Three arms: `none`; `ste80x` (system prompt "Write 80% of the way to ASD-STE100.", the user's wording; 10-02's `ste80` said "about 80%"); and `skill` (same files as 10-02). All three were regenerated so they share one writer, `claude-sonnet-5-5`. The judges were `claude-opus-5-5`. Same 8 items, and the same fact check, reader and upstream lint as `run.py`. Two Issue 9 metrics were added:
- **dict:** words that the Issue 9 dictionary lists only as not approved. This check is deterministic.
- **i9:** violations of the Part 1 rules found by Opus, given the nine rule summaries.

A 3-way blind rank was also added.

| arm | facts kept | distorted | reader | mean rank (1 = best) | firsts | lint hard / item | dict / 100 w | **i9 / 100 w** | words | input tok | cost / item |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| none | 56/57 | 1 | 1.00 | **1.75** | **4** | 1.9 | 11.0 | 7.1 | 268 | 4.6k | $0.020 |
| ste80x | 55/57 | 2 | 1.00 | 2.25 | 1 | 0.2 | **9.9** | **3.2** | 325 | 4.7k | $0.027 |
| skill | 56/57 | 1 | 0.96 | 2.00 | 3 | **0.1** | 10.7 | 4.4 | 259 | 11.9k | $0.038 |

**Decision: unchanged, no skill.** The protocol's rule needed the skill to have fewer Issue 9 violations per word than `ste80x` on at least 6 of 8 items. It did on 1 of 8.

- **Against the real standard, the one-liner is the most compliant.** `ste80x` has 27% fewer rule violations per word than `skill` (3.2 vs 4.4 per 100 words) and 55% fewer than `none` (7.1). The skill's lint win from 10-02 does not carry over: the lint scores `skill` and `ste80x` as a tie (0.1 vs 0.2), while Issue 9 favours `ste80x`.
- **Compliance still does not buy reader preference.** Every arm scored 0.96–1.00 on the reader test. The blind ranker put `none` first most often (4 of 8 items), and `ste80x`, the most compliant arm, ranked last. This repeats 10-02's finding that a lower violation count is not easier reading.
- **The hedge "roughly" was lost again.** In r_findings, `none` and `ste80x` both dropped "roughly", as `ste80` did on 10-02. Only `skill` kept it this time. STE has an approved word for it (APPROXIMATELY), so this is a writer habit and not a rule effect.
- **The dictionary metric barely separates the arms** (9.9–11.0 per 100 words). Its hits are mostly software technical nouns that STE allows under Rules 1.5 and 1.12 (`run`, `file`, `call`, `prompt`), and the check cannot see part of speech. Read it as a candidate count only.

**What the skill gets right and wrong about Issue 9** (from reading `references/writing-rules.md` and `scripts/ste-lint.py` against the PDF):
- **Correct:** 53 rules in 9 sections (Issue 9 removed Rule 2.3; it became Rule 4.5). Its dictionary sizes (~900 approved / ~1200 not approved; actual 875 / 1274) are close. Also correct: verb forms (3.2), the semicolon ban (8.1, quoted verbatim), sentence caps (5.1 = 20, 6.3 = 25), noun clusters of at most 3 words (2.1), and at most 6 sentences per paragraph (6.6).
- **Looser than the standard:** it allows the passive when the actor is "unknown or irrelevant". Rule 3.6 says "only if the agent is unknown" (p. 1-3-5).
- **Missing:** the dictionary itself, so Rules 1.1–1.4 can't be applied. Also 4.4 (connecting words, which is the causal-link miss above), 4.5 (articles), 6.1–6.2, the word-count rules 8.4–8.7, and 9.1, 9.2 and 9.4.
- **Lint "hard" checks:**
  - Map to real rules: the semicolon (8.1), seven phrasal idioms (9.3), one nominalization pattern (3.7), and a 25-word cap (6.3, but counted naively, ignoring 8.5–8.6).
  - Not STE rules: marketing adjectives, a trailing "and/or" in a list item, and synonym rotation (only loosely 1.11/9.4).
  - The lint has no dictionary check.

**Caveats and deviations.**
- n = 8 with one sample per cell, one Opus judge, and the rank and i9 judges are the same model family as the writer. Differences of one item are noise. The i9 gap (3.2 vs 4.4 vs 7.1 per 100 words) is the only one that is consistent across items, and it is still a single judge.
- The judge sometimes cited Issue 9's General Recommendations (GR-x), which sit in the Section 9 summary. It was not asked to, and they are counted.
- *Deviation:* the dictionary parser at first missed headwords whose part of speech wraps to the next line (e.g. APPROXIMATELY). It was fixed after the model calls and before any result was read. `--report` recomputes this deterministic metric. No model call depends on it.

