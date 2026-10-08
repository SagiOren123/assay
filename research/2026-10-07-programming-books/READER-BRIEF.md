Written: 2026-10-08. Applies from Batch 2's 7th book on (see README "Deviations and amendments", 2026-10-08). Why per-book readers: [bakeoff/RESULTS.md](bakeoff/RESULTS.md).

# Per-book reader brief and judge steps

Each remaining book is read by a fresh **Opus** subagent (the *reader*). The main session (the *judge*) never holds the book text, only the digests. The reader does what needs the book; the judge does what needs the config and the other books.

## Judge steps per book (main session)

1. **Intake** (books not yet in `sources/`, i.e. Batch 3): `bin/intake research/2026-10-07-programming-books "<input-table heading>" "programming_books/<file>:<slug>" ...`. One call per batch is fine.
2. **Launch the reader:** Agent tool, `subagent_type: general-purpose`, `model: opus`, prompt = the reader brief below with SLUG filled in. One reader at a time unless the user asks for parallel runs (parallel uses up the limit faster).
3. **Re-check the hand-back** (delegation rule: a report is a claim):
   - Run `bin/quotecheck digests/SLUG.md sources/SLUG.txt` yourself.
   - Hand-check each `missing` / `moved` line with `rg` and fix the digest.
   - `uncited` quotes are fine only on lines that are not G-rows.
4. **Recall check:** compare the reader's chapter map with the book's TOC. For each chapter marked "nothing actionable" or with a thin yield that the TOC suggests should have guidance, read it with `bin/prep-read --pages START END sources/SLUG.pdf` (or a `.txt` line range). Add any missed G-rows, and mark them "added by judge".
5. **Judge:** fill the digest's `## Agent candidates (judged against the Candidate test)` and `## Exemplar trace` sections (PROTOCOL "Judging method"):
   - Candidate test against dotclaude with `rg`. Log every query in fetch-log "Searches".
   - Confirm or reject each `matches C<n>?` tag the reader left.
   - Merge into CANDIDATES.md with `bin/mdtable` (new rows, or `append-cell` for another author on an existing row).
6. **Log** in fetch-log.md:
   - the reading row: from the hand-back's pages read, plus `wc -c` of the .txt;
   - the quotecheck summary line.

   Then add the `sources/INDEX.md` row (from the digest's Identity and Main points).
7. **After the batch:** re-rank the README Verdict, write the progress note in fetch-log, report to the user, and **stop** (PROTOCOL stop rule).

## Reader brief (verbatim to the subagent; fill SLUG)

```
You read one book in full and write its digest for the run research/2026-10-07-programming-books. A separate judge (the main session) will test your candidates against the user's agent config and merge them; write for that judge.

Working dir: /home/sagi/gitClones/assay. First read research/2026-10-07-programming-books/PROTOCOL.md (Question, Q1–Q8, Judging method), then one finished digest as the house style: research/2026-10-07-programming-books/digests/fowler-poeaa.md.

Book: SLUG. Text pre-chunked at ~/.cache/assay/chunks/SLUG/NNN.txt: read every chunk in order with Read (in offset/limit ranges where a file is large) until each is fully covered. Index and bibliography: skim. Full text for rg: research/2026-10-07-programming-books/sources/SLUG.txt. Chunks carry "=== [pdf pN] ===" page markers (PDF) or [Lnnn] line anchors (EPUB). If the .txt is empty or garbled, stop and report "blocked".

Read-only for you: CANDIDATES.md (only the ID and Candidate columns, and only AFTER you have finished reading and drafted section 3, so it does not steer what you notice), programming_books/INDEX.md (this book's row). Do not open other digests besides the style example, README.md, qa-claims.md or fetch-log.md. Write ONE file: research/2026-10-07-programming-books/digests/SLUG.md. Do not edit any other file.

Digest sections, in this order:
1. Identity: authors, title, publisher, year, edition/printing as the book states it (with page). Pages read (ranges; any gap and why). Citation note: how pages are cited, and the offset if printed page = pdf page − N (say where it drifts, e.g. roman front matter). Evidence type overall.
2. Patterns and guidelines: table | # | Name | What it says | Where | Evidence type |.
   - One row per distinct idea an engineer or coding agent could act on, including warnings, liabilities and "when not to" conditions. Merge restatements of one idea into one row with several cites.
   - Pure catalog/vocabulary detail (per-pattern mechanics with nothing to act on) goes into ONE closing line "Background knowledge (fails the test as rules, kept as vocabulary): ...", not into rows.
   - Every row's Where cell has a cite bin/quotecheck can parse, on the same line as the quote: printed page "p21" or "pp. 21–22", PDF page "pdf p46", or line "[L459]" for EPUB. Prefer printed pages when the book has them.
   - Quote marks ONLY around the book's exact words (1–2 sentences max per quote), marked [P]. Your own summaries go without quote marks. Studies the book cites: [S via book].
   - Evidence type per row: data (measured, with source) / cited study / experience report / author opinion / procedure / worked example.
3. Agent candidates (raw, for the judge): table | Idea (the book's underlying principle, not only its surface practice) | Proposed form (skill / rule / agent / review flag / strengthens existing) | Use when | Effect on agent (Inference) | Effect on user (Inference) | G-rows | Existing match |.
   - Be ambitious (PROTOCOL "Ambition"): new skills, agent roles, workflows combining ideas.
   - Existing match column: after drafting, read CANDIDATES.md IDs and names; write "matches C<n>?" or "new". The judge decides; a "?" is expected.
   - Do NOT check against the dotclaude config; the judge does that.
4. Disagreements: where this book contradicts or qualifies another author or a C-row (as far as you can tell from CANDIDATES.md names); quote both sides with cites. "none seen" is fine.
5. Aged badly or does not transfer (Inference): name the item and why.
6. Side-question answers Q1–Q8: only where this book is the source, exact quote + page; else "not in this book".
7. INDEX.md check: each "Main points" item in this book's programming_books/INDEX.md row: confirmed / corrected (with page) / not found.
8. Chapter map: one line per chapter: G-rows taken from it, or "nothing actionable: <few words why>". The judge uses this for a recall check, so be honest about thin chapters.
Leave two empty headings at the end for the judge: "## Agent candidates (judged against the Candidate test)" and "## Exemplar trace (Pocock-derived skills)".

Before hand-back, run: bin/quotecheck research/2026-10-07-programming-books/digests/SLUG.md research/2026-10-07-programming-books/sources/SLUG.txt
Fix every "missing" (a misquote, or your own words in quote marks) and "moved" (wrong cite) line, or explain it in the hand-back.

Hand-back (final message), facts apart from assumptions:
- First line: "Result: done | partial | blocked".
- Chunks read (ranges), and pages read for the fetch-log reading row.
- The quotecheck summary line, plus any missing/moved left and why.
- Counts: G-rows and candidates; the 3 strongest candidates in one line each.
- Not verified / not done.
```
