# Pre-web technical writing (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): the craft of technical writing before the web — IBM's style guides, Bell Labs' writing programs, and minimalism in manuals (Carroll, 1990) — aimed at docs and prompts. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**The practices that are still in the primary texts are already in the config, except one deferred edit. New `adopt` rows: 1.** Confidence: **medium**.

What is in a saved text at both an early date and a later one: write the user's task, not the product's internals (Carroll et al. 1987, lines 84–86 [P]; IBM Press chapter 2, 2004, lines 6–8 and 405–411 [P]; IBM z/OS task-topic rules, lines 74–81 [P], on a page whose rights meta says 2025); keep the step brief and imperative (chapter 2 [P]; z/OS lines 111–117 [P]); say why the information is there when it is not obvious (chapter 2 lines 228–233 [P]; z/OS "rationale (why)" [P]); keep a stable slot list, including a one-line name (Unix `cat(I)`, header 11/3/71 [P]; `man-pages(7)` line 189 and `mdoc(7)` lines 269–275 [P]). Error recognition and recovery is in the 1987 design (lines 84–86) and is the part Williams and Farkas still endorsed in 1992 (lines 550–559) [P]; the 2004 chapter and the z/OS page read here do not restate that phrase. The 1983 Bell Labs papers warn that a readability score can be raised by shortening words without making the text more comprehensible (MacDonald lines 281–285), and that a checker people rate as too verbose is abandoned within weeks (Gingrich lines 1352–1356) [P]. This run has no later primary that repeats those two warnings.

The one `adopt` is INTEGRATION 2.3, carried: a one-line reason the next time a rule is edited, no bulk rewrite. Skill descriptions already say when (2.6). One home per rule is already `single-source-of-truth` (2.5). Judging a change by task outcome stays a **test** (2.7). Staged rollout (2.8) is not a lesson of these sources; the carried decision remains skip.

Why medium: the comparison uses the 1987 paper (read), the 2004 sample chapter (read), the z/OS page (read), the two 1983 BSTJ papers (OCR), Williams and Farkas 1992 (read), and the man pages. Applying them to this config is inference. Assumption: a personal Claude Code setup, which is what the six rule files and two hooks are. What would change the verdict: a transcript of an agent failing because a skill never said how to recover (row 4 becomes adopt), or the unread 1990 book contradicting the 1987 design.

## Method

PROTOCOL.md written 2026-10-04T22:20:01+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 files and hashed them. Fetched with `bin/fetch-url`. `bin/totext` on the PDFs. The z/OS HTML was read as HTML after `totext` rejected the temporary name `3.1.0`.

**Selection.** Kept the 1987 Minimal Manual, the HICSS 1990 abstract, Williams and Farkas 1992, IBM Press chapter 2 plus the InformIT contents list, the z/OS task-topic page, both BSTJ papers, `wwb(1)`, Kincaid 1975, and the man pages. Dropped the 1990 book, the 1998 principles chapter, and the HICSS paper body because those files were not obtained. Did not fetch a full-book URL whose path marked it as a shadow-library copy. Kernighan and Plauger were in the old run and are not in this question; the book was not read, so those rules are not carried as findings.

Config check, read-only, hashed in the fetch log: the six files in `dotclaude/config/rules/`, all 49 `SKILL.md` files under `config/skills/`, both hooks, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no values copied).

## Evidence

**Minimalism, in Carroll's 1987 paper (the book was not obtained).** John M. Carroll (IBM Thomas J. Watson Research Center), Penny L. Smith-Kerker (IBM Austin Laboratory), James R. Ford (IBM Federal Systems Division), and Sandra A. Mazur-Rimetz [P: `carroll-minimal-manual-1987.txt` lines 15–17 and 63–74]. The Minimal Manual "is briefer; it helps learners to coordinate their attention between the system and the manual; it specifically trains error recognition and recovery; it better supports reference use after training" [P: lines 84–86]. Experiment 1, 19 subjects, under the heading "Time.": the extract reads that the Minimal Manual subjects "required 40% less learning them" than the commercial-manual subjects, t(17) = 3.06, p < .01, and the next sentence says the design objective is "to make learning faster" [P: lines 907–910]. They "accomplished 2.7 times as many performance subtasks", t(16) = 3.63, p < .01; on the basic tasks alone the margin was 50% [P: lines 924–937]. Experiment 2: Minimal Manual learners "successfully used recommended error recovery methods 60% more often" [P: line 1233]. An earlier guided-exploration study is described in the same paper as "half again as much in half the time", and the authors say learners still wanted a manual, which is why they built this one [P: lines 329–333]. The figure of about 58% more subtasks is not in this paper.

**Carroll in 1990, abstract only.** IBM Research's record of "Overview of minimalist instruction", HICSS, 2 Jan 1990, quotes the abstract: support "what users themselves feel they need to do in order to learn, rather than trying to convince them that they need to do other things" [P: `overview-of-minimalist-instruction.html`, abstract paragraph]. The page's data has no PDF link. *The Nurnberg Funnel* (MIT Press, 1990) was not saved: the catalog URL returned 403, and an Archive advanced search returned `numFound` 0 [P: `advancedsearch.php`]. The 1998 MIT Press volume page, via Wayback, calls minimalism "an action- and task-oriented approach" defined in the 1990 book [P: `Minimalism-Beyond-the-Nurnberg-Funnel.html`, abstract]. That sentence is the catalog abstract, not the book.

**What the 1992 critique kept.** Williams and Farkas list Carroll's four characteristics as brevity, real tasks, error recognition and recovery, and guided exploration [P: `Williams-Farkas-MinimalismReconsidered.txt` lines 21–26]. Their conclusion: manuals "should be succinct, ... focus on real tasks and activities, and ... support error recognition and recovery." Guided exploration is "far less compelling", and they "can find little in the empirical research literature to support his claims for its efficacy" [P: lines 550–559].

**IBM, 2004 chapter and a 2025 docs page.** *Developing Quality Technical Information*, IBM Press, 6 Apr 2004, Gretchen Hargis, Michelle Carey, Ann Kilty Hernandez, Polly Hughes, Deirdre Longo, Shannon Rouiller, and Elizabeth Wilde [P: InformIT page lines 11, 116–119]. Chapter 2, the publisher's sample: "Task-oriented writing is writing in terms of how the user does the task." "Indicate a practical reason for information. ... They need to understand why you are giving it to them" [P: `0131477498_ch02.txt` lines 6–8 and 228–233]. "Focus on real tasks, not product functions" [P: lines 405–411]. The chapter names a completeness guideline, "Include only necessary information", and points it at page 84, which is not in the sample [P: lines 318–319]. The contents list on the store page also has "Cover all topics that support users' tasks, and only those topics" and a retrievability chapter [P: the store HTML, line 265]. Those are headings. The chapter bodies were not read.

IBM z/OS 3.1.0, "Developing panel help", rights meta © Copyright IBM Corporation 2025 [P: `ibm-zos-developing-panel-help.html` line 4]. A task topic gives steps for a goal, and "the context (where to perform a task and when), the rationale (why perform the task), prerequisites, and examples" [P: lines 74–81]. "Write the steps as brief imperative sentences." "Write one step for each significant user action." Split a task of more than nine steps [P: lines 96–120]. This page does not use the phrase "error recovery".

**Bell Labs Writer's Workbench, 1983.** MacDonald: readability formulas "can be fooled"; "the comprehensibility of the text is not necessarily improved, although the reading grade score is, by simply shortening words and sentences" [P: `bstj62-6-1891-macdonald-wwb-rationale.txt` lines 268 and 281–285]. Standards came from department heads naming their best technical writers, who named their best documents: twenty-eight documents, plus 34 training documents an editor judged well written; means and standard deviations of `style` became the standards [P: lines 713–720]. `wwb(1)` defaults `prose` to "good Bell Laboratories Technical Memoranda" (`-tm`), with `-t` for training documents and `-x` for a user standards file [P: `wwb.1.html` lines 129–142].

Gingrich, ten weeks, two groups: average helpfulness 3.8 on a scale of 1 to 5 [P: `bstj62-6-1909-gingrich-wwb-field-study.txt` lines 247–248]. "Participants thought they spent less time editing their documents ... although total time spent on writing and editing did not change" [P: lines 26–28]. The program that "locates and prints all acronyms" (the OCR reads "aero") scored 2.7 "because it gave them too much output", and "no one used it after the third week" [P: lines 1352–1356]. Use "was more strongly determined by individual needs than by our recommendations" [P: lines 1350–1352].

**The formula's own limit.** Kincaid, Fishburne, Rogers, and Chissom, Navy report 8-75, 1975: formulas derived from 531 Navy enlisted personnel and comprehension of 18 Rate Training Manual passages [P: `kincaid-1975-ucf.txt` lines 243–248]. New grade level = .39 (words/sentence) + 11.8 (syllables/word) − 15.59 [P: line 868]. "The three recalculated formulas ... are specifically for Navy use" [P: lines 254–255].

**Man pages, 1971 and a current page.** First Edition `cat(I)`, header date 11/3/71, already has NAME, SYNOPSIS, DESCRIPTION, FILES, SEE ALSO, DIAGNOSTICS, BUGS, OWNER [P: `unix-1st-cat.1.html` lines 161–186]. `man-pages(7)`: "Where a traditional heading would apply, please use it" [P: `man-pages.7.html` line 189]. DESCRIPTION: "Omit internals and implementation details unless they're critical" and describe the usual case [P: lines 244–246]. `mdoc(7)`: NAME is "a one line description"; DESCRIPTION "begins with an expansion of the brief, one line description" [P: `mdoc.7.html` lines 269–275 and 347–348].

## Lessons (inference)

Each one applies a [P] claim above to docs and prompts. None of these is something Carroll, IBM, or Bell Labs wrote about agents.

1. The part that matches a skill or a rule is the 1987 trio Williams and Farkas still accepted: be short, tie the text to a real task, and say how to recover. Guided exploration — leaving a needed step for the reader to invent — is the leg they rejected.
2. "Say why" in the 2004 chapter is one line about relevance, not a paragraph of background. That is the same shape as INTEGRATION 2.3.
3. A readability grade is a Navy-manual instrument (Kincaid) that Bell Labs already said can be gamed (MacDonald). It is not a target for a prompt.
4. Gingrich's acronym tool is the caution against a noisy hook. The same paper says writers' sense of time saved did not show up in the clock, so a skill change needs a task check, not a feeling.

## Fit with the user's config

`INTEGRATION.md` cluster 2 is carried. 2.3, 2.5, 2.6, and 2.8 are not re-litigated. Decision cells are empty for the user.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | When next editing a rule, add one line of reason where the point is not obvious. No bulk rewrite. | Users need to understand why they are being told something [P: `0131477498_ch02.txt` 228–233]. A task topic includes "the rationale (why perform the task)" [P: z/OS HTML 79–80] | `delegation.md:11` has one "Why:" for the whole file. `single-source-of-truth.md:8` "say why in one line" only for an intentional restatement. `rg -c -i 'why\|because' ~/gitClones/dotclaude/config/rules`: no hits in `git-workflow.md`, `information-report.md`, or `failure-evidence.md` | adopt — when next editing a rule, no bulk rewrite. Carried from INTEGRATION 2.3 | a few lines, loaded every session | |
| 2 | Skill description is one line: what it does and when to use it. The body expands that line and does not contradict it. | `mdoc(7)` NAME is "a one line description"; DESCRIPTION expands it [P: lines 269–275, 347–348]. `man-pages(7)` says to reuse a traditional heading [P: line 189] | 49 `SKILL.md` files under `config/skills`. 33 are model-invoked and all 33 match `when` / `before` / `use to` / `use for` / `load before` in the description (fetch log, 2026-10-04T22:26:21). Example: `research/SKILL.md:3` "Use when the user wants a topic researched…". 16 have `disable-model-invocation: true` (`writing-amazing-skills/SKILL.md:4`) | skip — already true. Carried from INTEGRATION 2.6, no change | 0 | |
| 3 | One home per fact. Point at it; do not restate it. | The 2004 chapter names "Include only necessary information" and points at page 84 instead of repeating the section [P: ch. 2 lines 318–319]. `man-pages(7)` prefers an existing heading [P: line 189] | `single-source-of-truth.md:1–5` "locate its single authoritative home and change only there" and "Prefer a pointer/link" | skip — already the rule. Carried from INTEGRATION 2.5 | 0 | |
| 4 | State the recovery for a failure. Do not leave a needed step to be inferred. | 1987 design trains error recognition and recovery [P: lines 84–86]; Experiment 2, recommended recovery used 60% more often [P: line 1233]. Williams and Farkas keep recovery and reject guided exploration [P: lines 550–559] | `failure-evidence.md:10` "Next: one recovery step, or stop and ask." `engineering-discipline.md:10` "Don't assume. Don't hide confusion." `writing-amazing-skills/SKILL.md:27–29` "A rule with no transcript behind it legislates for a problem you do not have" | skip — the recovery line is already standing, and a second global line would be a rule with no transcript | 0 | |
| 5 | Do not add a readability-score target for rules or skills. | Formulas "can be fooled"; shortening raises the score without necessarily improving comprehensibility [P: MacDonald lines 268, 281–285]. Kincaid's grade level is "specifically for Navy use" [P: lines 254–255] | Not a target. `rg -n -i 'flesch\|readability\|grade level' ~/gitClones/dotclaude/config ~/.claude/CLAUDE.md` hits the word "readability" in `writing-amazing-skills/VOICE.md:41` and `ts-generics-and-transforms/references/mapped-and-conditional.md:36`, neither of which is a formula | skip — nothing to add; the 1983 paper is the warning against adding it | 0 | |
| 6 | If a hook prints advice, keep it short. A long dump gets ignored. | The acronym tool scored 2.7 "because it gave them too much output"; nobody used it after the third week [P: Gingrich lines 1352–1356] | `feedback-surface.sh:4–6` "prints at most 5 lines and only when candidates are open; with none open it prints nothing". `skill-telemetry.sh:4–6` logs a row and does not print advice | skip — the hook that speaks already caps itself | 0 | |
| 7 | Judge a skill or rule change by task outcome, not by whether it feels shorter. | Writers thought editing time fell; total time did not change [P: Gingrich lines 26–28]. Carroll measured learning time and subtasks, not a style score [P: lines 907–925] | `skill-telemetry.sh` records skill name and a short args field. No eval harness in the rules or hooks (`rg` in the fetch log) | test — carried from INTEGRATION 2.7. Telemetry is use, not task success; it needs a small eval set first | an eval harness | |

Under the table, practices that do not belong in a rule loaded every session: one mandatory heading order for every `SKILL.md` (the man-page rule is "use the traditional heading where it applies", and a bulk rename is the rewrite row 1 already refuses); a prose linter calibrated on exemplar skills (MacDonald's method, and Gingrich's field study is also the reason not to add a noisy one); staged rollout of prompt changes (INTEGRATION 2.8, skip for a personal setup, not re-litigated — these sources do not discuss rollout).

`~/.claude/CLAUDE.md` has no task-orientation, readability, or skill-description rules (`rg` in the fetch log). `~/.claude/settings.json` has no `sandbox` key. Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`.

## Unverified / caveats

- [U] The words of Carroll's 1990 book. The MIT catalog page returned 403. Archive search `numFound` was 0. The HICSS 1990 file is the abstract on IBM Research, not the paper. IEEE returned an empty body and Wayback 418.
- [U] van der Meij and Carroll's principles chapter (1995 article and 1998 book chapter). The MIT chapter PDF returned 403, and Wayback returned 404. Guided exploration's rejection here rests on Williams and Farkas 1992, not on that chapter.
- [U] DQTI chapters other than 2. Completeness and retrievability are headings on the store page. The sentence "Include only necessary information" is a cross-reference inside chapter 2, not the page-84 section.
- [U] That the z/OS 3.1.0 topic is IBM's style guide. It is IBM's own current instructions for task topics in one product's help. *The IBM Style Guide* (DeRespinis et al.) was not obtained. A full-book URL for DQTI was not fetched because the path marked it as a shadow-library copy.
- [U] Fidelity of the BSTJ OCR. Gingrich's acronym tool is printed "aero"; the surrounding sentence says it locates and prints all acronyms. MacDonald's "twenty-eight" and "34" were read in that OCR.
- [U] That the copied man pages and the Kincaid PDF still match the live URLs. They were reused from the 2026-10-03 run and not re-downloaded. The paragraphs above were read in those copies. Kincaid is 49 pages in `pdfinfo` of the copy.
- [U] Redish 2000 and Flesch 1948. Not fetched. The "do not chase the score" claim stops at MacDonald 1983 and Kincaid's "specifically for Navy use". It is not a later restatement.
- The 1987 PDF is the journal article as posted by Software Carpentry, with a download stamp from the University of Bristol in the extract. It is [P] for the words in that file.
- The old run's "about 58% more subtasks" and "25 cards versus a 94-page manual" are not in any file read here. The 40% learning-time figure is.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the eight files named in `fetch-log.md` "Local copies" from `research/2026-10-03-hidden-gems/2026-10-03-pre-web-technical-writing/sources/`, or fetch the URLs in `sources/INDEX.md` with `bin/fetch-url -o <run>/sources`. For the 1987 paper, the Software Carpentry URL is the one that saved. A 403 on mitpress.mit.edu and `numFound` 0 on the Archive query are the expected misses for the 1990 book.
3. `bin/totext` on `carroll-minimal-manual-1987.pdf`, `0131477498_ch02.pdf`, `Williams-Farkas-MinimalismReconsidered.pdf`, and `kincaid-1975-ucf.pdf`. Confirm: Carroll lines 84–86 and 907–937; chapter 2 lines 228–233 and 405–411; Williams lines 550–559; MacDonald lines 268 and 713–720; Gingrich lines 26–28 and 1352–1356; z/OS HTML lines 74–120.
4. Re-read `~/gitClones/dotclaude/config/rules/{delegation,single-source-of-truth,failure-evidence,information-report}.md` and the description lines of `config/skills/**/SKILL.md` (recursive; 49 files). Same result means: (a) task, brief imperative steps, a stated reason, and a one-line description are the practices with both an early and a later primary; (b) the 1990 book was not read; (c) one `adopt` row, and it is the deferred one-line reason from INTEGRATION 2.3, with no bulk rewrite. Wording can differ. The Experiment 1 extract says "40% less learning them" under the heading "Time."

## Deviations

- Planned a legal copy of Carroll 1990. Done: the 1987 paper in full, the 1990 HICSS abstract, and a recorded miss for the book (MIT 403, Archive `numFound` 0).
- Planned the van der Meij and Carroll principles PDF if open. The chapter link from the Wayback book page failed (403, then Wayback 404).
- Planned an IBM style guide or DQTI. Done: the 2004 sample of chapter 2 and the z/OS task-topic page. The rest of DQTI was not read. A shadow-library URL for the whole book was not fetched.
- The z/OS URL was saved as `3.1.0` because `fetch-url` uses the last path segment. Renamed to `ibm-zos-developing-panel-help.html` before the index was written. `totext` could not read the old name.
- WebSearch call times were logged in one batch at 2026-10-04T22:29:11+03:00, not with a `date` stamp on each call.
- A first count of skill files used a non-recursive glob (29). The recount the same hour, recursive, is 49, which is the figure in the table.
- The session prompt said to set `Status: done` after `check-run` passed. The contract, as it stands at the end of this run, says an agent that finishes sets `review`, and `done` needs a `Reviewed by:` line that this run does not have. Header is `review`.

## Amendments

None.

## Relation to earlier runs

Corrects `../../2026-10-03-hidden-gems/2026-10-03-pre-web-technical-writing/`: that run had the Minimal Manual as an abstract and DQTI as a publisher contents list. This run read the 1987 paper and IBM Press chapter 2. The 40% learning-time result is in the paper. The "about 58% more subtasks" figure is not; the paper says 2.7 times as many subtasks overall and 50% more on the basic tasks. The 1990 book is still unread. Agrees with `INTEGRATION.md` rows 2.3, 2.5, and 2.6: descriptions already say when, one home is already `single-source-of-truth`, and the one-line reason stays a next-edit adopt with no bulk rewrite. Row 2.7 stays a test. Row 2.8 is outside this literature and was not reopened.
