# graphify vs zvec-grep — controlled benchmark on Django

Status: done

**Date:** 2026-09-04 · **Corpus:** `django/django` @ `026b005f3dc43a98557ce5a546b5e4938d06fed1` (shallow clone, 2,930 `.py` files)
**Model:** Sonnet 5, default effort · **Runs:** 4 arms × 6 questions × 3 reps = **72 runs**, all `is_error=false`, 0 parse errors
**Grading:** blind LLM judge (Sonnet, `--tools ""`) against 40 hand-written gold facts derived by reading Django source directly.

---

## Headline

| Arm | n | Score | Cache-read tok | Cache-create tok | Output tok | Wall s | Turns | Tool calls | Cost $ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| control | 18 | 0.918 | 135,777 | 10,439 | 3,340 | 38.2 | 9.9 | 8.9 | 1.860 |
| **graphify** | 18 | 0.916 | **126,777** | 9,307 | 3,209 | 39.2 | 10.4 | 9.4 | **1.472** |
| zg | 18 | 0.898 | 135,760 | 11,462 | **2,958** | **34.9** | **8.6** | **7.6** | 1.594 |
| both | 18 | 0.899 | 140,584 | 10,251 | 3,170 | 35.6 | 9.4 | 8.4 | 1.577 |

**Answer quality is flat.** All four arms land between 0.898 and 0.918 — a 2-point spread on a 40-fact rubric, well inside noise at n=18. On this workload, neither retrieval tool made the answers more correct. Sonnet 5 with plain Grep+Read already scores 0.918 on deep Django architecture questions.

---

## The finding that governs everything else: adoption

| Arm | Bash | Grep | Read | zg (MCP) | graphify |
|---|---:|---:|---:|---:|---:|
| control | 4 | 71 | 86 | — | — |
| graphify | 49 | 53 | 67 | — | **25** |
| zg | 4 | 59 | 70 | **4** | — |
| both | 10 | 59 | 80 | **3** | **0** |

- **graphify was adopted** — 25 calls across 18 runs, and it visibly displaced native search (Grep 71→53, Read 86→67).
- **zg was almost entirely ignored** — 4 calls across 18 runs. The MCP server was `connected` and `mcp__zvec_grep__zvec_grep_search` was in the exposed tool list on every run; the model simply preferred Grep/Read, despite the system prompt carrying zvec-grep's **own vendor guidance verbatim** instructing it to prefer `zvec_grep_search` for exactly these architecture/data-flow questions.
- **Offered both, the model used neither** — graphify dropped to **0 calls**. Adding a second retrieval tool did not combine their strengths; it appears to have induced choice paralysis and a fallback to native tools.

This reframes the zg column: with 4 invocations, the zg arm is **not a measurement of zg's retrieval quality**. It is approximately "control + MCP schema overhead." The near-identical cache-read tokens (135,760 vs control's 135,777 — a 17-token difference) is the fingerprint of that.

---

## What each number actually says

**graphify — the only real token saving.** −9,000 cache-read tokens/run (−6.6%) and −21% cost vs control, at identical quality (0.916 vs 0.918). But it cost *more* tool calls (9.4 vs 8.9) and slightly more wall time (39.2s vs 38.2s). graphify does not replace exploration; it adds a cheap orienting step that makes subsequent reads more targeted. The cost drop is larger than the token drop because it shifts work out of expensive cache-creation into cheap cache-read.

**zg — fastest, fewest calls, no token win.** Best wall time (34.9s), fewest tool calls (7.6), fewest turns (8.6), lowest output tokens (2,958). But cache-read is identical to control and cache-create is the *highest* of any arm (11,462) — the MCP tool schema is injected into every request whether used or not. Its speed advantage comes mostly from doing less, not from retrieving better.

**both — worst of both.** Highest cache-read of any arm (140,584, +3.5% over control) while scoring 0.899. Paying both tools' prompt overhead and using neither.

### Per-question scores

| Question | control | graphify | zg | both |
|---|---:|---:|---:|---:|
| q1 lazy eval → SQL | 0.92 | 0.88 | 0.88 | 0.88 |
| q2 select_related vs prefetch | 1.00 | 1.00 | 0.97 | 1.00 |
| q3 middleware exception | 0.81 | 0.81 | 0.78 | 0.69 |
| q4 save → INSERT/UPDATE | 0.90 | 0.95 | **1.00** | 0.93 |
| q5 atomic/autocommit | 0.88 | **0.98** | 0.90 | **0.98** |
| q6 username uniqueness *(vendor-authored)* | **1.00** | 0.89 | 0.86 | 0.92 |

q6 is zvec-grep's own published Django question. Control scored highest on it (1.00); zg scored lowest (0.86). No arm shows a consistent per-question advantage.

---

## Build costs (one-time, excluded from query numbers)

| | graphify | zg |
|---|---|---|
| Build command | `graphify extract . --code-only` | `zg index --embedding local/potion-code-16m-v2` |
| Wall time | **71.7s** | 70.0s |
| On-disk | 60MB `graph.json` (+83MB AST cache) | **276MB** |
| LLM cost | **$0** (tree-sitter AST, fully local) | $0 (local Model2Vec embeddings) |
| Content | 51,193 nodes / 109,274 edges / 2,304 communities | 6,522 files indexed |

Both builds are cheap and local. Build time is a non-issue for either; zg's index is ~4.5x larger on disk.

---

## Methodology notes (and traps hit)

**Isolation.** Every arm ran with `CLAUDE_CONFIG_DIR` pointing at an empty config dir plus `--setting-sources ""`, `--disable-slash-commands`, `--strict-mcp-config`. Verified by probe: the model reports `NONE` when asked to name third-party search tools in its system prompt. Without this, all arms would inherit `/graphify` from `~/.claude/CLAUDE.md` and (post-install) zg's routing guidance — the control would not be a control.

- `--bare` is **unusable** for this: it refuses OAuth/keychain auth and demands `ANTHROPIC_API_KEY`.
- `--safe-mode` isolates correctly but forces `mcp: []`, so it cannot serve an MCP arm.

**Enforced arm boundaries.** `--disallowedTools "Bash(graphify:*)"` on the control and zg arms. graphify is installed globally on this machine, so a prompt-only control would have been one lucky guess away from contamination.

**Index contamination (caught).** An earlier attempt built graphify *inside* the corpus, then indexed with zg — zg swallowed graphify's 83MB AST cache (6,522→ inflated, index 855MB vs 276MB clean). Fixed by building graphify artifacts to `bench-corpus/graphify-artifacts/` outside the project and passing `--graph` explicitly, with a hard pre-index guard that aborts if any graphify artifact is found in the corpus.

**Write race (caught).** Two drivers for the same arm ran concurrently and produced interleaved JSON in 5 of 18 files. All 18 graphify runs were discarded and re-run rather than salvaging the 13 that happened to parse. Mitigations added: a `mkdir` lock per arm, and `fromjson?` in the extractors so a corrupt line is skipped loudly instead of silently dropping a run from the aggregate.

**Known asymmetry.** zg is delivered over MCP (schema in every request); graphify is a Bash CLI (free until called). This is a real deployment cost of the MCP path and is visible in zg's cache-create column — but it also means the two are not delivered identically.

---

## Verdict

For this workload — deep cross-file architecture questions on a large, well-known Python repo, with Sonnet 5:

1. **Neither tool improves answer quality.** The baseline is already strong; there was no headroom to buy.
2. **graphify earns its keep on cost** (−21%) at equal quality, and it's the only tool the model actually chose to use. If you want one, it's this one.
3. **zg's value went untested** because the agent wouldn't invoke it. That's a genuine product finding — vendor guidance in the system prompt was not sufficient to change tool selection — but it is *not* evidence that zg retrieves poorly.
4. **Do not run both.** Strictly worse than either alone here.

**Caveats.** n=18/arm; the quality differences are noise. One model, one repo, one domain. A fair test of zg's retrieval would need to *force* tool use (e.g. deny Grep/Read for a discovery phase) rather than leave selection to the model — that is the obvious next experiment.

---

## Reproducing

```bash
./run.sh <arm> <qid> <rep>      # one run; arms: control|graphify|zg|both
./drive.sh <arm> 3              # full arm, lock-protected
./aggregate.sh && ./answers.sh  # -> results/results.csv, results/answers.jsonl
./finish2.sh                    # waits, aggregates, grades 8-way parallel
./report.sh                     # final tables
```

`results/results.csv` (72 rows), `results/grades.jsonl` (72 verdicts with verbatim quotes) and `results/raw/` are the primary evidence. zg was uninstalled after the run; `~/.claude/CLAUDE.md`, `settings.json` and `.claude.json` were verified free of `zvec` references afterward.

---

# Addendum — forced-tool mini test: grep-only vs zg-only

The main run could not measure zg's retrieval because the model wouldn't invoke it (4 calls in 18 runs). This follow-up removes tool choice entirely.

**Design.** Two arms, 3 questions (q1, q4, q5), 1 rep, same corpus/model/prompts/isolation as above. Neither arm has `Bash`, so neither can escape into the other's retrieval path.

| Arm | Tools allowed |
|---|---|
| `greponly` | `Grep`, `Glob`, `Read` |
| `zgonly` | `mcp__zvec_grep__zvec_grep_search` **only** — no Grep, no Read, no Glob, no `zvec_grep_rg` |

The zg arm must answer from search results alone; it cannot open a single file.

## Results (n=3/arm, mean)

| Arm | Score | Cache-read | Cache-create | Output | Wall s | Turns | Tool calls | Cost $ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| greponly | 0.911 | 135,864 | 17,046 | 3,033 | 36.7 | 10.0 | 27 (13 Grep + 14 Read) | 0.127 |
| **zgonly** | **0.929** | **131,375** | 36,995 | 3,633 | 72.3 | **6.3** | **16** (all zg) | 0.212 |

Per-question: q1 0.875 → **1.000**, q4 0.929 → 0.929, q5 0.929 → 0.857.

**Adoption was total when forced:** 16/16 tool calls in the zg arm were `zvec_grep_search`. Compare 4/72 when the model was free to choose.

## What this changes

1. **zg's retrieval is competitive — the main run's zg column was never a measurement of it.** Forced to use only hybrid search, with no ability to read a file, the agent matched or beat grep+read on answer quality (0.929 vs 0.911) using **41% fewer tool calls** and **37% fewer turns**. On q1 (lazy queryset → SQL compilation) it scored a perfect 1.000 where grep+read scored 0.875.
2. **The cost is latency and prompt weight, not correctness.** zg-only took ~2x the wall time (72.3s vs 36.7s) and 2.2x the cache-creation tokens (36,995 vs 17,046) — each search returns large result payloads that enter the context, and the MCP schema is in every request. Dollar cost was 1.7x.
3. **The real problem stays a selection problem.** zg retrieves well; the agent just won't pick it. Any deployment has to solve adoption (routing, or removing the alternatives) before the retrieval quality matters.

**Caveats.** n=3 per arm, three questions, one model. The score difference (0.018) is inside noise — the load-bearing results are the tool-call/turn reduction and the fact that a read-nothing arm stayed competitive at all. zg was uninstalled immediately after (`npm uninstall`, daemon killed, `~/.zvec-grep` removed, 0 `zvec` refs in configs).

Raw: `results/mini/`, `results/mini_grades.jsonl`.

## Addendum 2 — the vendor-intended pattern (zg discovery → grep follow-up)

zvec-grep's docs specify the pattern: *"start with `zvec_grep_search`, then use native grep or rg for focused follow-up."* Neither earlier arm tested it — the main run let the model choose (it chose grep), the forced run denied grep entirely. This arm mandates zg as the **first** tool call, then unlocks Grep/Glob/Read. Same potion index, same 3 questions, n=1 each.

| Arm | Score | Cache-read | Cache-create | Wall s | Turns | Tool calls | Cost $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| greponly | 0.911 | 135,864 | 17,046 | 36.7 | 10.0 | 27 | 0.127 |
| zgonly | 0.929 | 131,375 | 36,995 | 72.3 | 6.3 | 16 | 0.212 |
| **zgfirst** | 0.911 | 187,181 | 30,629 | 39.0 | 10.7 | 29 (3 zg + 14 Grep + 12 Read) | 0.195 |

**zg was called exactly once per run — the mandated first call — and never again.** Every arm-level average hides this; per-run it is unambiguous (1 zg call in each of the three runs, then 26 native-tool calls between them).

Per-question, the spread is the story:

| Question | zgfirst score | Tool calls | Wall s | Cost $ |
|---|---:|---:|---:|---:|
| q4 save→INSERT/UPDATE | **1.000** | **3** (1 zg + 2 Read) | 27 | 0.136 |
| q5 atomic/autocommit | 0.857 | 6 | 31 | 0.162 |
| q1 lazy eval → SQL | 0.875 | 20 | 59 | 0.286 |

q4 is the pattern working exactly as designed: one semantic search located the code, two reads confirmed it, perfect score in 3 tool calls — cheaper and better than greponly's 6 calls at 0.929. q1 is the pattern failing: the opening search didn't land, and the agent fell back to 19 native calls and ran to the turn cap (21 turns, 387k cache-read tokens), producing the most expensive run in the whole study at a worse score than plain grep.

**Conclusion.** The intended pattern is real but unreliable at this index quality: when the first search hits, it is the best configuration measured anywhere here; when it misses, the agent abandons zg permanently and pays the MCP overhead on top of a normal grep session. Mean quality is identical to grep-only (0.911) while costing 54% more cache-read tokens — the average is a mix of one excellent outcome and one bad one, not a middling one.

**Not tested:** `local/jina-embeddings-v2-base-code` (8,192-token context vs potion's 1,024). The q1 failure is exactly the profile a truncating embedder would produce, so the better model is the obvious next variable — that run was started and abandoned for time. n=1 per cell; treat all of this as directional.
