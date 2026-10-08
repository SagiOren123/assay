Written: 2026-10-08

# Bake-off: which model reads books for digests

Question: can a cheaper model (Sonnet, Haiku) do the *extraction* part of a digest (full read, guidelines with quote + page + evidence type, raw candidate ideas) with recall close to Opus, at lower token cost?

Books: `gamma-design-patterns` (13 chunks, 649 KB text) and `fowler-poeaa` (22 chunks, 1.34 MB). Both already have an Opus digest written inline in the main session (`digests/<slug>.md`), the reference.

Arms (each a fresh subagent, same reader brief below, blind to the reference digests):

| Arm | Model | Books |
|---|---|---|
| S | sonnet | both |
| H | haiku | both |
| O | opus | gamma only: noise floor (Opus vs Opus) and a fresh-context token baseline |

Scoring (by Opus, main session, after all arms finish):
1. Precision: every quoted fragment grepped in `sources/<slug>.txt` (whitespace-normalised), page/line checked on a sample.
2. Recall: each reference guideline (G-row) and each reference agent candidate is matched to the arm's digest: found / partial / missed. Items the arm found that the reference lacks are listed and judged (real / noise).
3. Cost: total tokens, tool calls, wall time per arm, from the task notifications.

Decision rule (set before results): an arm is fit to be the reader if its guideline recall is within ~10 points of arm O's recall against the reference, with no misquotes after the script check. The judge steps (candidate test against dotclaude, effects, aged badly, merge, ranking) stay with Opus in every case.

Out of scope: CANDIDATES.md, README, fetch-log edits by the readers; dotclaude coverage checks; INDEX.md checks.

## Reader brief (given verbatim to each arm, with MODEL and SLUG filled in)

```
You are reading one book in full and writing the extraction part of a digest.

Book: SLUG. Text is pre-chunked: ~/.cache/assay/chunks/SLUG/NNN.txt (read every chunk, in order, with the Read tool; files over ~20KB: read in ranges with offset/limit until the whole file is covered). The full text is also at research/2026-10-07-programming-books/sources/SLUG.txt (use rg on it to find line numbers / confirm quotes). Chunks carry page markers "=== [pdf pN] ===" (PDF) or [Lnnn] line anchors (EPUB).

Working dir: /home/sagi/gitClones/assay. Read research/2026-10-07-programming-books/PROTOCOL.md first (Question, Side questions Q1–Q8, Judging method) for context.

DO NOT read anything under research/2026-10-07-programming-books/digests/, bakeoff/ (other than writing your own file), CANDIDATES.md, README.md, qa-claims.md or fetch-log.md. This is a blind test.

Read the whole book: front matter, index, bibliography skimmed; everything else read. Do not skip chunks or sample.

Write ONE file: research/2026-10-07-programming-books/bakeoff/MODEL/SLUG.md with these sections:
1. Identity: authors, title, publisher, year, edition (as the book states it, with page/line).
2. Pages read: ranges covered, and any gap with its reason.
3. Patterns and guidelines: a table | # | Name | What it says (with 1–2 short exact quotes, in "quotes") | Where (printed page, pdf page in brackets if different; or section + [Lnnn] for EPUB) | Evidence type (data / cited study / experience report / author opinion / procedure / worked example) |. Aim for every distinct guideline a working engineer or a coding agent could act on, including the authors' warnings, liabilities and "when not to" conditions. Quotes must be exact text from the .txt (verify with rg).
4. Raw candidate ideas: items that could become an agent skill (procedure on demand), rule (always-on constraint) or agent (separate role/context). For each: the idea, proposed form, a "use when", and the G-rows it comes from. Do NOT check against any existing config; that is done later.
5. Side questions Q1–Q8: answer only those this book is a source for, with exact quote + page; otherwise "not in this book".
6. Chapter map: one line per chapter/part: what you took from it (G-row numbers) or "nothing actionable" with a few words why.

Copyright: quotes 1–2 sentences max each.

Hand-back (your final message): first line "Result: done | partial | blocked", then: chunks read (list), output path, number of G-rows, anything you did not do.
```
