# Formal methods that stayed cheap enough to keep (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): old formal-methods tools that became cheap again — model checking (SPIN, Alloy), property-based testing (QuickCheck, 1999) and Hoare-style contracts, with LLMs writing the specs. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**The practices with both an origin paper and a 2024 paper in hand are executable properties on generated inputs, and postconditions as assertions that are run. Adopt rows: 0.** Confidence: **medium**.

What the saved papers state. Claessen and Hughes (ICFP 2000) make the test an executable property and put the generator under the tester's control; a long run of passing tests can still be trivial cases [P: `quick.txt` lines 12–23, 402–440, 671–677]. Vikram, Lemieux, Sunshine, and Padhye (arXiv:2307.04346v2, 22 July 2024) still define property-based testing that way, and on 40 Python API methods their best setup produced a valid and sound test in 2.4 samples on average and covered 21% of the documented properties [P: `2307.04346.txt` lines 16–22, 455–479, 747]. Hoare (CACM, October 1969) defines `P{Q}R` as partial correctness and says the assertions before and after a subroutine are how you state its purpose [P: lines 93–100, 216–232, 296–308]. He also says a proof for a nontrivial program will not be easy [P: lines 257–263, 290–294]. Endres, Fakhoury, Chakraborty, and Lahiri (FSE 2024) generate those postconditions as ordinary assertions and, on Defects4J, discriminate 64 bugs (70 methods, 12.2% of the bugs they considered) [P: `2310.01831.txt` lines 83–86, 780–789]. Holzmann (IEEE TSE, May 1997) and Jackson (manuscript, 27 November 2001) state the model-checking half: write the design and the claim, search for a counterexample, and a miss inside a finite scope is not a proof [P: `ieee97.txt` lines 38–45, 768–810; `alloy-journal.txt` lines 188–202, 493–498].

Why zero rows, and why medium. The Python testing skill already tells the agent to reach for `hypothesis` where a property holds, and to keep an example test beside it. `INTEGRATION.md` already classed this topic as a per-project testing practice with nothing to integrate. The live rules, hooks, and settings contain no Promela, Alloy, or Hoare-proof switch. Assumption: the standing config is `~/gitClones/dotclaude` plus `~/.claude`, which is what was searched. What would change the verdict: a saved current SPIN or Alloy manual that dropped counterexample search or the finite scope (those two "still current" claims are not made here), or a rule that told every session to model-check (row 2 would then be a removal).

The question dates QuickCheck to 1999. The saved paper's copyright line is ICFP '00, Montreal [P: `quick.txt` line 58]. A search for a 1999 preprint returned this paper and nothing earlier was fetched.

## Method

PROTOCOL.md written 2026-10-04T22:39:37+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 `sources/` tree and hashed it. Fetched six PDFs with `bin/fetch-url` (all direct, no Wayback). `bin/totext` on each. The eight arXiv HTML abstracts, the Anthropic post, the AWS Dafny PDF, and the NVIDIA SPARK PDF were copied so the old bytes are here, and left unread. Dafny, Verus, TLA+, Frama-C, SPARK, and CBMC are outside the question as written.

**Selection.** Kept Hoare 1969, Holzmann 1997, the Jackson manuscript, Claessen and Hughes 2000, Vikram et al. 2024, and Endres et al. 2024. Dropped the Queensu `hoare69.pdf` hit because the snippet is a review note. Dropped `people.csail.mit.edu/.../alloy.pdf` because the snippet is a different, earlier paper ("A New Object Modelling Notation"). No 1999 QuickCheck file was found to keep.

Config check, read-only, hashed in the fetch log: `py-testing` (`SKILL.md`, `checklist.md`, `references/coverage-and-property.md`), `clean-code/SKILL.md`, `ask-matt/SKILL.md`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no values copied).

## Evidence

**Hoare, October 1969.** If assertion P is true before program Q, assertion R is true on completion [P: lines 93–100]. The iteration rule and the others "give no basis for a proof that a program successfully terminates"; `P{Q}R` means the result is described by R provided the program terminates [P: lines 216–222]. The programmer's usual method is to try particular cases [P: lines 266–273]. The rigorous way to state what a subroutine does, and when it may be called, is assertions about the variables before and after [P: lines 296–308]. Proofs of nontrivial programs wait on stronger techniques "and even then will not be easy," and may fit only simple designs [P: lines 257–263, 290–294].

**QuickCheck, ICFP 2000.** Properties are Haskell functions, written next to the code, and they are checkable documentation [P: lines 12–23]. Test data are random, and the tester writes the generator, including the distribution [P: lines 25–43]. In the unification study, more than 95% of the cases that satisfied the precondition were the trivial "one term is a variable" case, so a pass was a false sense of security; a custom generator brought the trivial share down to about 20–25%, and the paper says to inspect the distribution whenever a condition is used [P: lines 402–440]. "The major limitation" is that there is no coverage measure [P: lines 671–677]. The extract does not contain the word "shrink" [P: `rg` in the fetch log].

**SPIN, May 1997.** The tool is for asynchronous process interaction, abstracted from sequential computation [P: lines 19–27]. It aims at an unambiguous design notation, a notation for correctness requirements, and a mechanical consistency check [P: lines 38–45]. An acceptance cycle is a counterexample the user can inspect [P: lines 206–210]. The conclusion's method is: specify behavior and requirements in PROMELA, verify with SPIN, revise until the critical claims hold, and only then refine toward an implementation [P: lines 768–810]. The paper says the sources had been free since early 1991 and installed on several thousand machines [P: lines 781–784]. That sentence is the paper's, as of 1997.

**Alloy, manuscript 27 November 2001.** The language is for structural properties, with automatic analysis [P: lines 8–13, 30–33]. Simulation shows an instance; checking tries to generate a counterexample. Overconstraint and underconstraint are the two risks [P: lines 188–202]. Because the kernel is undecidable, analysis bounds each carrier set to a finite scope. An instance proves consistency for that formula. Failure to find an instance inside the scope does not prove inconsistency [P: lines 493–498]. The same limit is stated on the file-system example: no counterexample in a scope of 3 does not mean the assertion holds [P: lines 272–275].

**LLMs writing the specs, 2024.** Vikram et al. cite QuickCheck as the start of the technique they measure, and they evaluate generated tests for validity (the test runs) and soundness (the assertion holds of the implementation), on 40 API methods [P: lines 16–22, 29–36, 407–479]. The 2.4-sample and 21% figures are for GPT-4 with two-stage prompting, not for every model in the table [P: lines 455–479, 747]. Endres et al. define a postcondition as an assertion in the programming language, not as a discharged Hoare proof [P: lines 83–88]. The Defects4J result is 64 unique bugs out of those considered, via 70 methods, at 12.2% [P: lines 780–789].

## Lessons (inference)

Each one applies a [P] claim above to this setup. None of these is a theorem.

1. The practice that is in the 2000 paper and still the quantity Vikram et al. measure is: write a property that can be executed, generate inputs, and read a failing case. The 2000 paper's own warning sits next to that: a green run with a biased generator is a weak result (lines 402–440, 671–677). The Python skill already says to use `hypothesis` for a property and to keep a concrete example.
2. Hoare's piece that the 2024 postcondition paper still uses is the assertion, checked by running it. The deduction that would discharge `P{Q}R` is the part he said would stay hard (lines 257–263). Endres et al. do not claim a proof; they claim assertions that failed on real bugs.
3. SPIN and Alloy are about one artifact: a concurrent design, or a structural model with a declared scope. Jackson's limit (a miss inside the scope is not a proof) is the sentence that keeps a bounded check honest. A standing rule for every session would flatten that into a ritual.

## Fit with the user's config

`INTEGRATION.md` lists this topic under "Not about your config" as a per-project testing practice: "These stay as research; nothing to integrate." That decision is carried. The live files were checked anyway. Decision cells are empty for the user.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | For a pure function, state a property and generate inputs; keep an example; inspect a pass when the generator can trivialize it. | QuickCheck lines 12–23, 402–440, 671–677 [P]. Vikram et al. still measure that method: 2.4 samples, 21% of documented properties, GPT-4 two-stage, 40 APIs [P]. | `py-testing/SKILL.md:37–38` "`hypothesis` for the space you can't enumerate. Property-based tests find the edge cases parametrize misses." `checklist.md:11` "`hypothesis` used where a property holds across an input space." `references/coverage-and-property.md:28–29` "generates hundreds and searches for a counterexample, then shrinks it"; lines 51–52 "complements example-based tests; it doesn't replace them." | skip — already the per-project practice. INTEGRATION carried. The skill's shrink step is Hypothesis; the 2000 paper does not describe shrinking, and this run does not edit the skill for that. | 0 | |
| 2 | Use a Promela model, an Alloy scope, or a Hoare proof on the artifact that needs it, in that project. | SPIN lines 38–45 and 768–810 [P]. Alloy lines 493–498 [P]. Hoare lines 257–263 [P]. | Not present. `rg -n -i 'promela\|model checker\|\balloy\b\|quickcheck\|\bhoare\b\|property-based\|hypothesis'` over `~/gitClones/dotclaude/config/rules`, `skills`, `hooks`, and `~/.claude/CLAUDE.md` (fetch log, 2026-10-04T22:44:35+03:00). Hits are `hypothesis` in `py-testing` and the ordinary word "hypothesis" in `improve-codebase-architecture`. | skip — INTEGRATION: nothing to integrate. These three are per artifact, and no live file states them as a session rule that this evidence would rewrite. | 0 | |

Under the table, for other audiences: a protocol designer still specifies behavior and requirements separately and replays the counterexample (Holzmann's conclusion); a data-model author still treats a quiet Alloy scope as unfinished (Jackson §3.3); a verification group still budgets for the proof Hoare said would not be easy. `clean-code/SKILL.md:19` uses "preconditions" and "postconditions" for Liskov substitutability. `ask-matt/SKILL.md:93` uses "Precondition" as the heading for a setup skill. Neither is a Hoare proof. `~/.claude/settings.json` keys include `permissions`, `hooks`, `statusLine`, `enabledPlugins`; `sandbox` is absent. Hook names are `PostToolUse`, `SessionStart`, `UserPromptSubmit`. Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`. None of these hold a model checker or a property-test switch.

## Unverified / caveats

- [U] A 1999 QuickCheck preprint. The search returned the ICFP 2000 paper. The question's year and the copyright line disagree, and this run did not resolve it with an earlier document.
- [U] That `alloy-journal.pdf` is byte-for-byte the TOSEM 11(2), April 2002, typeset article. The saved file is the author manuscript dated 27 November 2001 and does not name the journal. The ACM record was a search hit and was not saved. Quotes are from the manuscript.
- [U] That the current SPIN or Alloy manual still uses the 1997 and 2001 wording. No post-2001 manual was fetched, so "still the manual" is not claimed. The practices above are what those two documents say.
- [U] Vikram et al.'s proceedings venue. The PDF is arXiv:2307.04346v2 (22 July 2024). Its footer is the acmart placeholder "Conference'17, July 2017".
- [U] Shrinking. Absent from the QuickCheck extract. The skill attributes shrinking to Hypothesis and cites `hypothesis.readthedocs.io`, which this run did not save. That citation in the skill is [S] here.
- The Hoare PDF is a journal scan. Page 583 continues the article after an unrelated item. Claims are taken from Hoare's text. The UMD URL is a course copy; this run did not re-download the ACM PDF.
- The 2.4-sample and 21% figures are one model and one prompting style on 40 library methods [P]. They are not a result about every codebase.
- The Defects4J 64 is 12.2% of the bugs considered in that study [P: line 783]. The abstract's "generally correct" is the authors' summary [P: lines 25–28].
- The copied arXiv abstracts, the Anthropic post, the AWS PDF, and the NVIDIA PDF were not re-read. The 2026-10-03 adopt-now list for Dafny, TLA+, CBMC, SPARK, and Frama-C is not confirmed here.
- `file(1)` reported 2 pages for `2307.04346.pdf`. `pdfinfo` reports 12, and the extract includes section 8. Citations use the extract.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy `research/2026-10-03-hidden-gems/2026-10-03-formal-methods-revival/sources/` into the new `sources/`, or fetch the URLs in `sources/INDEX.md` with `bin/fetch-url -o <run>/sources`. The six PDFs that this verdict uses are the Hoare, SPIN, Alloy, QuickCheck, `2307.04346`, and `2310.01831` rows.
3. `bin/totext` on those six. Confirm: Hoare lines 93–100 and 216–232; QuickCheck lines 402–440 and the absence of "shrink"; Holzmann lines 38–45 and the conclusion's three steps; Jackson lines 493–498; Vikram lines 455–479 and 747; Endres lines 780–789.
4. Re-read `~/gitClones/dotclaude/config/skills/python-engineering/py-testing/SKILL.md` lines 37–38 and `checklist.md` line 11. Same result means: (a) the 2000 method is an executable property plus a generator, with an explicit warning about trivial passes; (b) the 2024 papers still use that method for properties and use assertions for postconditions; (c) Alloy's finite scope is not a proof; (d) zero `adopt` rows, because `hypothesis` is already in the Python testing skill and INTEGRATION already left the rest as per-project work. Wording can differ.

## Deviations

- Planned the published QuickCheck paper, and a 1999 preprint only if a search found one. The search returned the 2000 paper. No 1999 file was fetched. Recorded in the question section above.
- Planned the TOSEM 2002 Alloy article. The open PDF at the author's URL is a manuscript dated 27 November 2001. It was kept and labeled as that manuscript. The typeset TOSEM PDF was not fetched.
- The four origin-paper WebSearch calls were logged together at 2026-10-04T22:40:21+03:00 after they returned. The 1999-preprint search was logged at 2026-10-04T22:45:43+03:00 the same way.
- The six `fetch-url` calls ran in one process (22:40:21 to 22:41:09). Per-URL `date` stamps were not taken.
- The copy loop included the old `sources/INDEX.md` (sha256 `32464574…` in the fetch log). This run replaced that file with its own index.
- `file(1)` undercounted pages on `2307.04346.pdf`. `pdfinfo` and the extract were used instead.

## Amendments

None.

## Relation to earlier runs

Corrects `../../2026-10-03-hidden-gems/2026-10-03-formal-methods-revival/`: that run ranked property-based testing, contracts, TLA+, Dafny, and CBMC as adopt-now, and it marked the origin papers (Hoare 1969, QuickCheck, Alloy 2002, SPIN) as unread. This run read those four and the two 2024 papers on generated properties and postconditions, and it did not re-review Dafny, TLA+, CBMC, SPARK, or Frama-C. Agrees with `INTEGRATION.md`: this topic stays a per-project testing practice, and the Python skill already contains the part that fits the config. New `adopt` rows: 0.
