# QA claim checks (A4, layer 3)

Date: 2026-10-07. QA by claude-opus-5-5 (subagent session; not the run's author). Checked against `sources/` only (no web).

## How claims were selected

- **Verdict (all):** every [P] in the README Verdict table, "Idea (source)" cells, rows 1–10: 15 claims (V1–V15). Row 4's "two hats; test list" carries no [P] and no page, so it was not checked.
- **Random (22):** a script collected every literal `[P]` in `digests/*.md` and `CANDIDATES.md` (1014 occurrences after dropping 2 meta lines in `source-checks.md` that only describe the column layout). `random.seed(20261007)`, `random.shuffle` of the list, then the first 15, plus later draws in shuffle order until each of Winters, Kernighan & Pike, Fowler 2e and Clausen had at least one: 19 claims (R1–R19). `source-checks.md` has only 3 literal `[P]` (its table marks [P] in the header "Source says [P]"), so its table rows were sampled separately: `random.seed(20261007); random.sample(range(1,12),3)` gave rows 2, 4, 6 (S1–S3). With R16, `source-checks.md` has 4 sampled claims.
- **Method:** a page finder that splits the `.txt` on form feeds and searches with whitespace normalised (and a letter-by-letter fuzzy mode for the Parnas OCR), plus `pdftotext -raw/-layout -f N -l N` to read the printed page number. Page offsets: the digest headers' stated offsets.
- **Classes:** ok (at or ±1 page of the cite); ok, page wrong (>1 off but recoverable); wrong; not found.

## Results

| # | Where (file + row/ID) | Claim (short) | Source + page checked | Result | Note |
|---|---|---|---|---|---|
| V1 | README Verdict #1 (C35) | Agans Chs 3–11: reproduce, look before guessing, divide and conquer, one change at a time, audit trail, fix toggle | agans-debugging TOC pdf p3–5; chapter starts pdf p23 (Ch 4), p33 (Ch 5), p46 (Ch 6), p54 (Ch 7), p61 (Ch 8); fix toggle pdf p78 ("take the fix out. Make sure it's broken again. Put the fix back in") | ok | Ch 3 is "Understand the System", Ch 4 "Make it Fail"; Ch 11 has the fix toggle |
| V2 | README Verdict #1 (C35) | Cheng 2025: agent-written repro tests gave 30% more plausible fixes | cheng-2025-agentic-bug-repro pdf p1 abstract | ok | "providing BRTs to the APR system results in 30% more bugs with plausible fixes" |
| V3 | README Verdict #2 (C15) | "Run all tests and see the new one fail" | beck-tdd pdf p19 | ok | exact |
| V4 | README Verdict #2 (C15) | Saboteurs, Tip 92 | hunt-thomas-pragprog-20th pdf p457 | ok | "Tip 92 Use Saboteurs to Test Your Testing" |
| V5 | README Verdict #2 (C15) | fail-then-pass repro tests used to pick agent fixes | cheng-2025 pdf p1 | ok | EPR "leverages the generated BRTs to select the most promising fixes"; top-1 picks a plausible fix in 70% of cases |
| V6 | README Verdict #3 (C16) | "Go back to your last known good configuration", Fowler 1999 Ch 15 (Beck) | fowler-refactoring-1999 pdf p334; Ch 15 "Putting It All Together by Kent Beck" starts in pdf p329–334 | ok | exact |
| V7 | README Verdict #3 (C16) | Rollback over fixing forward, Winters p494 | winters pdf p522 (= printed 494) | ok | "rolled back (the preferred solution) or can be fixed going forward (a riskier proposition)" |
| V8 | README Verdict #4 (C9) | "Programming is the art of doing one thing at a time", Feathers p312 | feathers-welc pdf p335 (= printed 312) | ok | exact |
| V9 | README Verdict #5 (C24) | Hard-to-write tests point to design problems, GOOS Ch 20 | freeman-pryce-goos pdf p254 (Ch 20 intro, printed 229) | ok | "difficult to write a test ... usually means that our design can be improved" |
| V10 | README Verdict #6 (C14) | Named catalog steps, tests after each, behavior unchanged, Fowler 2e Chs 1–12 | fowler-refactoring-2e pdf p13 ("test after every refactoring"), p56 (definition "without changing its observable behavior"), Ch 12 at pdf p389 | ok | broad cite (12 chapters), but each part is in the text |
| V11 | README Verdict #7 (C36) | "After you fix a bug, ask whether you might have made the same mistake somewhere else", K&P p121 | kernighan-pike-tpop pdf p130 (running head "SECTION 5.2 ... 121") | ok | see K&P offset note below |
| V12 | README Verdict #8 (C26) | Turning off failing tests "is as bad as pretending your credit cards are free money", Martin CC G4 | martin-clean-code-collection.txt l.3213 (G4 Overridden Safeties) | ok | exact |
| V13 | README Verdict #9 (C20) | cost(tidy) + cost(change after) < cost(change without), within bounds, Tidy First Ch 27 p73 | beck-tidy-first pdf p97 (= printed 73) | ok | inequality exact; "set and maintain boundaries for how far you'll go" |
| V14 | README Verdict #10 (C34) | Reversible changes cheap to get wrong; care on irreversible ones, Tidy First pp75–76 | beck-tidy-first pdf p99–100 (= printed 75–76), Ch 28 | ok | "treat reversible decisions differently than irreversible decisions" |
| V15 | README Verdict #10 (C34) | Same idea, Winters p103 | winters pdf p131 (= printed 103) | ok | "It's easy to say 'yes' to something that's easy to undo" |
| R1 | digests/beck-xp-explained-2e.md:80 | proxy customer → "tests that don't reflect the real acceptance criteria" (pdf p136) | beck-xp pdf p136 | ok | |
| R2 | digests/hunt-thomas-pragprog-20th.md:29 (P18) | "DBC and testing are different approaches ..."; TDD "happy path" (T23 sidebar, pdf p196) | hunt-thomas pdf p196 | ok | both quotes on p196 |
| R3 | digests/beck-xp-explained-2e.md:22 (X6) | self-similarity; 1st-ed weekly cycle "much more like a waterfall"; system-level tests first (Ch 5, pdf p75) | beck-xp pdf p75 | ok | |
| R4 | digests/fowler-refactoring-1999.md:25 (F99-13) | "If it is difficult to make the decision, it probably does not matter that much" (Ch 7 Move Method, pdf p116) | fowler-1999 pdf p116 | ok | |
| R5 | digests/beck-tidy-first.md:18 (TF7) | "You know what to tidy and how"; "Bias away from speculation." (Ch 21, p51–54) | beck-tidy-first pdf p78 (= printed 54) | ok | |
| R6 | digests/ousterhout-posd.md:38 (O27) | increments "should be abstractions, not features"; TDD "tactical programming pure and simple" (§19.2–19.4, pdf p161–163) | ousterhout pdf p162–163 | ok | failing-test-for-bugs part not separately checked |
| R7 | digests/freeman-pryce-goos.md:27 (G16) | No And's, Or's, or But's; split test class whose slices share nothing (Ch 6 p51–52; Ch 20 p240–241) | goos pdf p76 (= p51), pdf p266 (= p241) | ok | |
| R8 | digests/freeman-pryce-goos.md:28 (G17) | Peer stereotypes: dependencies via constructor, notifications/adjustments set later (Ch 6 p52–53) | goos pdf p77 (= p52) | ok | Ch 20 p241–242 part not checked |
| R9 | digests/beck-tdd.md:19 (T8) | "not about taking teeny-tiny steps ..."; "There is no right step size"; "shifted to a lower gear" (pdf p26, p55) | beck-tdd pdf p26, p55 | ok | pdf p99 xUnit quote not checked |
| R10 | digests/beck-xp-explained-2e.md:34 (X18) | "I try to have only one broken test at a time." (Ch 13, pdf p198) | beck-xp pdf p198 | ok | |
| R11 | digests/kanat-code-simplicity.md:6 | laws "eternal, unchanging, and fundamentally true" (p9) | kanat pdf p19 (= p9); repeated pdf p85 | ok | |
| R12 | digests/freeman-pryce-goos.md:29 (G18) | spike: "the second time won't take as long"; "If this worked, who would know?" (Ch 7, p59–62) | goos pdf p85–86 (= p60–61) | ok | |
| R13 | digests/feathers-welc.md:26 (F15) | "If we need to test a private method, we should make it public ..."; "design that isn't testable is bad" (p138–141) | feathers pdf p161–162 (= p138–139) | ok | reflection-test part not checked |
| R14 | digests/winters-swe-at-google.md:17 (W6) | "We should only measure a software process when a concrete decision will be made based on the outcome" (Ch 7, p125–131) | winters pdf p156 (= p128) | ok | |
| R15 | digests/feathers-welc.md:21 (F10) | Sprout/Wrap; old code left "in limbo" (p59–76) | feathers pdf p85 (= p62) | ok | steps not checked one by one |
| R16 | digests/source-checks.md:37 | Hunt & Thomas P17 backed by Meyer: caller owns preconditions (p9), violations are bugs (p15) | meyer-dbc-chapter pdf p9, p15 (printed = pdf) | ok | p9 "must be guaranteed by the client"; p15 "an assertion violation is always ... a bug" |
| R17 | digests/kernighan-pike-tpop.md:30 (KP19) | "Don't keep on implementing new features ... if there are known bugs" (§6.6, p159) | kernighan-pike pdf p167 (running head "SECTION 6.7 ... 159") | ok | page right; quote is in the tips list before §6.7 begins |
| R18 | digests/fowler-refactoring-2e.md:15 (R4 row) | refactoring definition; "broken for a couple of days ... not refactoring"; bugs noticed stay until after (Ch 2, pdf p56–57) | fowler-2e pdf p56–57 | ok | "Any bugs that I notice during refactoring should still be present after refactoring" (p57) |
| R19 | digests/clausen-five-lines.md:29 (CL18) | Strangler fig with a logging gate; migrate most-called, delete least-called (§9.4.1–9.4.2) | clausen-five-lines.txt l.11358–11470 | ok | "the most-called parts should almost certainly be migrated, and the least-called parts can almost certainly be deleted" |
| S1 | digests/source-checks.md table row 2 (Parnas) | "characterized by its knowledge of a design decision which it hides" (p1056); hide difficult/likely-to-change decisions (p1058); "Received August 1971" (p1058); "information hiding" 0 hits | parnas-1972-criteria pdf p4 (= 1056), pdf p6 (= 1058) | ok | .txt OCR has spaced letters; fuzzy search finds both; "information hiding" 0 hits confirmed |
| S2 | digests/source-checks.md table row 4 (Hsee) | Set H 40 pieces/31 intact/9 broken, Set L 24; WTP $23.25/$32.69 separate, $32.03/$29.70 joint; reversal quote (p107) | hsee-1998 pdf p10 (= 116), p11 (= 117), p1 (= 107) | ok | 9 broken = 2 cups + 7 saucers; Clausen side l.11250 matches the book quote |
| S3 | digests/source-checks.md table row 6 (Sadowski 2018) | median review "under 4 hours"; "over 35% ... single file", "about 90% ... fewer than 10 files"; "fewer than 25% ... more than one reviewer", median 1 | sadowski-2018-code-review pdf p6 (= 186), p7 (= 187) | ok | Winters side ("within about a day", fn 7) at winters pdf p206 (= 178) |

## Reproduce

Followed the README "Reproduce" section for Kanat: copied `sources/kanat-code-simplicity.pdf` to the scratchpad and ran `bin/prep-read -o <scratch>` there (so the run's `.txt` was not overwritten). sha256 `ec49d870…2fad`, 90 pages, `.txt` 194461 bytes: same as fetch-log.md rows 18 and 103; the new `.txt` is byte-identical to `sources/kanat-code-simplicity.txt`; 4 chunks. Re-derived R11 ("eternal, unchanging, and fundamentally true", pdf p19 = p9) with `rg` on the new extract: same. Not done: the third step (re-running the coverage `rg` rows against `~/gitClones/dotclaude` @13b8bb2), which is outside this repo.

## Observations (not errors in any checked claim)

- K&P digest header says "printed page = pdf page − 11". That holds only at the front: pdf p13 = p2 (−11), pdf p130 = p121 (−9), pdf p167 = p159 (−8), pdf p200 = p193 (−7), pdf p260 = p255 (−5). The digest's cited printed pages that were checked (p121, p159) are right, so the claims are fine, but a reader using the header offset to find a page will land up to 6 pages early.
- Verdict row 4 (C9) lists "two hats; test list" without a [P] or page in that cell; they are sourced elsewhere (e.g. beck-tdd T4), not in the Verdict cell.
