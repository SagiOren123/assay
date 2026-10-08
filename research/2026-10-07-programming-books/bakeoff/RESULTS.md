Written: 2026-10-08. Setup and decision rule: [BRIEF.md](BRIEF.md). Scored by claude-opus-5-5 (main session).

# Bake-off results: which model reads books for digests

## Verdict

- **Sonnet passes the decision rule as the reader.** Reference recall was 94% on GoF and 100% on PoEAA, against 100% for the Opus control. No misquotes.
- **Haiku is borderline.** PoEAA recall was 100%, but GoF recall was 87%, 13 points under the control and so outside the ~10-point rule. Its GoF misses are all meta-level ideas (see Recall). Its digests are 2–4× longer than the others, which raises the cost of the Opus judge step.
- **Opus is consistent with itself.** A fresh Opus subagent found all 26 reference GoF guidelines, so the noise floor is low and the gaps above are real gaps.
- Judge steps stay with Opus in every case.
- Token counts are about the same across models. The saving comes from the per-token weight of each model, not from fewer tokens.

## Cost (from task notifications)

| Arm | Book | Tokens | Tool calls | Wall time | G-rows | Digest size |
|---|---|---|---|---|---|---|
| Sonnet | GoF | 280k | 27 | 4.9 min | 64 | 47 KB |
| Haiku | GoF | 366k | 62 | 6.6 min | 138 | 46 KB |
| Opus (control) | GoF | 319k | 33 | 7.4 min | 126 | 52 KB |
| Sonnet | PoEAA | 571k | 36 | 10.3 min | 137 | 65 KB |
| Haiku | PoEAA | 623k | 91 | 9.3 min | 350 | 93 KB |
| Reference (Opus inline) | GoF / PoEAA | not measured (inline session) | — | — | 26 / 27 | 20 / 22 KB |

"Tokens" is the harness's `subagent_tokens`. Not measured here: how cache reads count, and how each model weighs against the plan's session limits. Haiku used 2–3× the tool calls because it read in small ranges.

## Precision (quotes)

Method: `quotecheck.py` (job tmp, not kept). Every quoted fragment in the arm's digest was searched in `sources/<slug>.txt`, with NFKC, quote, dash and whitespace normalised, line-end hyphens joined and the book's "(116)" cross-refs dropped. The misses were then put through a letters-only fuzzy pass that tolerates a page break. The rest were checked by hand with `rg`.

| Digest | Fragments | Unresolved after fuzzy pass | Hand check |
|---|---|---|---|
| Reference GoF | 85 | 10 | config text, file names, own phrases |
| Sonnet GoF | 167 | 4 | own phrases in quote marks |
| Haiku GoF | 197 | 1 | own phrase |
| Opus GoF | 184 | 8 | own phrases / proposed rule text |
| Reference PoEAA | 102 | 10 | config text, own phrases |
| Sonnet PoEAA | 293 | 13 | 4 real (margin labels / page breaks); 9 own paraphrases in quote marks |
| Haiku PoEAA | 447 | 8 | all 8 real: margin pattern labels (`Service Layer`, `Optimistic Offline Lock`) inline in the PDF text, or a line break |

No arm made up a quote. Sonnet puts its own paraphrases in quote marks more often than the others, e.g. "If locked anywhere, locked everywhere" (C5) and "stateless is faster" (row 150). These could be taken for book quotes. A reader brief should forbid quote marks around anything that isn't the book's own words.

## Recall against the reference guidelines

Method: one key phrase per reference row, matched by regex in each arm. Every miss and every broad match was then checked by hand. Y = found, ½ = part of it, — = missed.

**GoF (26 rows):** Opus 26, Sonnet 24.5, Haiku 22.5.

| Row | Opus | Sonnet | Haiku |
|---|---|---|---|
| G1 Four elements of a pattern | Y | Y | — |
| G9 Lexi: problem first; Abstract Factory rejected | Y | ½ (Lexi, not the rejection) | ½ (Lexi, not the rejection) |
| G14 Degenerate forms are fine | Y | Y | — |
| G24 "When it applies" is the hard part | Y | Y | — |
| G26 Language dependence | Y | — | Y |
| all other 21 rows | Y | Y | Y |

**PoEAA (27 rows):** Sonnet 27, Haiku 27. The F8 keyword missed in Sonnet, but by hand it is there ("You probably don't need a Service Layer if…", "if you even need one", plus Separated Interface). No Opus control on PoEAA.

**Pattern in the misses:** Haiku's GoF misses are the book's meta-level, judgment-shaped advice: what a pattern is, its degenerate forms, and that "when" is the hard part. That is the material the strongest gate-style candidates come from (C48 pattern fit). It keeps the per-pattern detail.

## Candidates

- **Reference candidates:** all three arms raised every GoF reference candidate (pattern-fit gate, narrow interface, refactoring targets, notify after consistent state, fail loudly). Both PoEAA arms raised the reference set: when-not-to / assume no layer, concurrency as a domain decision, gateway + stub, implicit lock, money, the N+1 / leak / SQL red flags, measure first, revalidate.
- **Ideas not in the reference:** each arm has some, and they are inputs for the Opus judge. Examples:
  - Sonnet: Special Case instead of null (PoEAA C18), design archaeologist agent (GoF C7);
  - Haiku: test without the database (PoEAA K17);
  - Opus control: GoF template as the template for skills (GoF C12).

  Not judged here.
- **Granularity:** the arms have 3–13× the reference's rows, a finer split of the same ideas plus per-pattern catalog detail. The reference compresses that detail into a "Background knowledge" line. Haiku is the most granular, at 350 PoEAA rows.

## Recommendation for Batches 2–3

1. **Reader:** a Sonnet subagent per book, with this brief plus one added line: quote marks only for the book's own words.
2. **Mechanical quote check:** a kept script (this one belongs in `bin/`, not job tmp).
3. **Recall check (Opus):** compare the reader's chapter map with the TOC. Re-read only the chapters with thin yield, and check for meta-level advice (definitions, "when not to", trade-off discussion) in the introduction and conclusion chapters.
4. **Judge (Opus):** candidate test against dotclaude, form, effects, aged badly, merge into CANDIDATES.md, rank.
5. **Haiku:** only if limits still bind after this change. Try it on Batch 3 books with low expected yield, and keep step 3 mandatory.

## Limits

- n = 2 books, one run per arm per book. There is no Opus control on PoEAA.
- The reference digests were written inline with run context (earlier candidates, C-IDs). The arms were blind, so some reference framing ("strengthens C48") can't be expected from them.
- Recall here is recall of the reference's rows. Rows the reference missed are not scored as a gain.
- Keyword matching was checked by hand for misses and broad keys only, not for every hit.
