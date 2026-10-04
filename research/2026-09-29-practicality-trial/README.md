# Practicality trial — 2026-09-29 (final)

Status: done

Stopped early at user request (session limit + kill-all). Model: `sonnet` → `claude-sonnet-5-5`. Do not compare with the 09-03 Sonnet 5 numbers. Isolated harness under `cfg/`; real `~/.claude/settings.json` was never modified. Corpora/binaries: `~/gitClones/bench-corpus/trial-0929/`. All trial daemons killed (ollama, qdrant, grepai, headroom, cost-xray mitmdump, ctx daemon, overnight waiter). `~/.local/share/rtk/history.db` removed.

## Install decisions

| Decision | Action |
|---|---|
| Keep `codegraph` | Yes — always adopted; slight quality edge over plain grep |
| Add `ripwire` | Optional only — forced-first matches codegraph cheaper; unprompted adoption 9/18 |
| Add `grepai` / SocratiCode | **No data** — index never finished / never started |
| Add `rtk` or `headroom` | **No** — ≤3% token savings, quality already maxed |
| Keep `cost-xray` | Tokens only; dollar bill 22–27% low (1h cache priced as 5m) |
| Add prose skill (`sharpening` / `humanizer`) | **No** — n=16, drafts already clean |
| Add `ponytail` | **No** — writes ~26% fewer lines than baseline; rule already safe/correct; +cost |
| Keep `sniff-detective` alone | **Yes** — jscpd narrowed findings and missed the julia bug |
| Deep research pick | **Inconclusive** — only `research` r1 finished (score 1.0); hyper died on limit |
| Add `no-vibes` | **Not run** — harness ready (`novibes/`) |
| PR platforms | **Not run** — `code-review` harness ready; others need external API (`prrev/setup.md`) |
| Prefer `ctx` over `rg` for paraphrased recall | Soft yes on synthetic n=5 (5/5 vs 2/5); delete `hist-ctx-data/` if you don't want auto-discovered real-session metadata |
| SkillSpector | All 22 installed skills SAFE |

## §1 Code intelligence

| arm | n | score | cost $ | input tok | cache-write | output | turns | calls | wall s | used own | own first |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| free/grep | 18 | 0.915 | 0.0479 | 28,876 | 5,360 | 2,170 | 5.2 | 4.2 | 18 | – | – |
| free/codegraph | 18 | 0.937 | 0.0710 | 36,984 | 11,635 | 1,935 | 2.8 | 1.8 | 19 | 18/18 | 18/18 |
| free/ripwire | 18 | 0.908 | 0.0441 | 31,648 | 4,756 | 1,965 | 4.0 | 3.0 | 17 | 9/18 | 5/18 |
| first/codegraph | 12 | 0.929 | 0.0715 | 41,991 | 11,781 | 1,834 | 2.9 | 1.9 | 19 | 12/12 | 12/12 |
| first/ripwire | 12 | 0.938 | 0.0540 | 40,563 | 6,995 | 1,933 | 4.7 | 3.7 | 21 | 12/12 | 12/12 |

grepai stopped mid-index (~51% of 4,228 embeddings). SocratiCode never indexed.

## §3 Compression

| arm | n | score | cost $ | input tok | cache-write | output | turns | calls | wall s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| none | 15 | 1.000 | 0.0223 | 21,771 | 3,131 | 599 | 2.7 | 1.7 | 13 |
| rtk | 15 | 1.000 | 0.0201 | 20,943 | 2,718 | 554 | 2.6 | 1.6 | 11 |
| headroom | 15 | 1.000 | 0.0235 | 19,749 | 3,676 | 556 | 2.5 | 1.5 | 11 |

headroom own stats: 2.7% avg compression ($0.23→$0.22).

## §21 cost-xray

Tokens match harness exactly. Dollars: grep −22%, codegraph −27%, ripwire −22%. Bug: 1h cache writes priced as 5m.

## §16 Anti-slop

| arm | facts kept | added claims | AI tells | words | mean rank | ranked 1st | cost |
|---|---:|---:|---:|---:|---:|---:|---:|
| orig | 49/49 | 2.38 | 2.25 | 108 | 2.81 | 0/16 | – |
| rule | 98/98 | 2.62 | 0.94 | 96 | 2.75 | 3/16 | $0.11 |
| sharpening | 98/98 | 2.56 | 1.56 | 108 | 2.12 | 7/16 | $0.16 |
| humanizer | 98/98 | 2.00 | 0.56 | 106 | 2.31 | 6/16 | $0.23 |

## §10 Write-less-code (ponytail)

72/72 correct+safe. Mean src lines: baseline 26.0 · rule 23.0 · ponytail 19.3. Cost/cell: $0.041 / $0.040 / $0.047.

## §10 Waste signal (sniff ± jscpd)

| arm | mean confirmed | mean FP | mean bug | cost $ |
|---|---:|---:|---:|---|
| plain | 5.3 | 0.0 | 1.3 | 0.18–0.28 |
| jscpd | 4.0 | 0.3 | 0.0 | 0.06–0.12 |

Local source-check grades (`sniff/grades.jsonl`). Plain caught julia dangling-edge bug; jscpd arm did not.

## §13 Deep research

| arm | q | score | notes |
|---|---|---:|---|
| research | r1 WAL | 1.000 | $0.51, 159s |
| hyperresearch | r1 WAL | – | limit at turn 26, $1.25, no answer |
| both | r2, r3 | – | not started |

## §20 History recall (synthetic)

Paraphrased n=5: **rg 2/5 · ctx 5/5**. No real `~/.claude/projects` read for Q&A. `ctx` auto-discovery may still have indexed real sessions into `trial-0929/hist-ctx-data/` — delete that dir if unwanted.

## SkillSpector

22 installed skills → SAFE (4 static FPs cleared by LLM stage).

## Not run (harnesses only)

- `novibes/` — no-vibes Stop hook vs none (fresh click runs)
- `prrev/` — planted + real diffs; only `code-review` is runnable without extra keys
- `grepai` / `socraticode` arms
- deepres r2/r3 and hyper r1 retry

To finish later (after a session reset): `./overnight.sh now` from this directory. Overnight waiter is **not** left running.
