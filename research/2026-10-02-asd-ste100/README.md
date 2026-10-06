# ASD-STE100 trial — 2026-10-02

Status: review — trial done; follow-up A/B tests open in `research/TASKS.md`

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
- **Splitting sentences can cut a causal link.** In r_findings, `skill` and `ste80` turned "use more tokens *because* they take more turns" into two sentences with no "because". The reader then answered "not stated". This is a real STE failure mode, and the upstream skill's keep-modality guard does not cover it.
- **Every gap is one item.** At n = 8, all the differences are within noise. Several reader misses are judge quibbles: in e_filing/none and r_desc/ste80, the answers are defensible. The `none` arm is already strong because these sources were edited for prose earlier, so the one-liners and the skill had little to fix.

## Caveats

- One Opus judge, one Sonnet writer and one sample per cell.
- The fact lists are hand-written. The high `added` counts in the explain set are elaborations that go beyond the listed facts, not errors.
- The repo texts were already clean. A trial on raw, unedited agent output could favour STE more.
