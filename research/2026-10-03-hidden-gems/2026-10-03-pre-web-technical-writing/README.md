# Pre-web technical writing craft: lessons for AI-era docs — 2026-10-03

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

What did technical writing learn before the web: Carroll's minimalism, IBM's *Developing Quality Technical Information* (DQTI), Bell Labs Writer's Workbench (WWB), Kernighan & Plauger's *Elements of Programming Style*, Unix man page conventions, task-oriented docs, readability formulas (Flesch 1948, Kincaid 1975) and their critics? Which lessons carry over to prompts, skills, CLAUDE.md and docs that both LLMs and humans act on?

Out of scope (covered elsewhere): plain language, BLUF, Information Mapping, DITA → [`../2026-10-03-proven-legacy-standards/`](../../2026-10-03-proven-legacy-standards/README.md); controlled English → [`../2026-10-02-asd-ste100/`](../../2026-10-02-asd-ste100/README.md).

## Method

- Desk research, 2026-10-04. Primary docs fetched where reachable; saved in [`sources/`](sources/).
- Primary read: Kincaid et al. 1975 Navy report (full scan, UCF STARS); MacDonald 1983 and Gingrich 1983 BSTJ WWB papers (archive.org OCR); WWB `wwb(1)` manual page; 1971 First Edition Unix `cat(I)` page; Linux `man-pages(7)`; OpenBSD `mdoc(7)`; Williams & Farkas 1992 (author page PDF).
- Not reachable / not read in full: Carroll et al. 1987 HCI paper (paywalled; abstract only via PSU/IBM Research pages); *The Nurnberg Funnel* (book); DQTI (book; publisher TOC only); Flesch 1948 (paywalled); MacDonald et al. 1982 IEEE (paywalled; Semantic Scholar 403); Redish 2000 (abstract via search only); *Elements of Programming Style* (rules via a mirror of the book's appendix).
- Markers: **[P]** read at primary; **[S]** secondary/search-snippet/mirror only; **[U]** from memory, unverified. "→ AI" lines are my inference; none of these sources measured LLMs.

## Verdict

- **Most transferable: minimalism + man-page structure.** Both are task-first, fixed-slot, short, and error-aware. They map almost 1:1 onto skills (trigger line = `NAME`/`Nd`; procedure = task card; failure modes = error recovery / `BUGS`).
- **Writer's Workbench is the design ancestor of prompt linters** — and its own field study already shows the failure mode: noisy checks get ignored (acronym tool rated 2.7/5, abandoned by week 3) [P: Gingrich 1983]. Calibrate norms on *your best exemplars*, as WWB did [P: MacDonald 1983].
- **Readability formulas: useful as a smoke alarm, harmful as a target.** Even WWB's authors wrote that shortening words/sentences raises the score without improving comprehension [P: MacDonald 1983]. Kincaid's grade formula was calibrated on 531 Navy trainees reading training manuals [P] — not on adults reading reference docs, and certainly not on LLMs.
- **Minimalism's weakest leg is "guided exploration"** (let the learner infer); the other three legs (brevity, real tasks, error recovery) hold up [P: Williams & Farkas 1992]. For agents, drop inference-by-design: be explicit, but brief.
- Net: the pre-web canon converges on **task orientation, fixed structure, brevity with completeness, error handling, test with real users**. All five apply to LLM-facing text; "test with real readers" becomes "eval with real runs".

## Comparison table

| Source | Year | Core idea | Evidence type | Transfer to AI-era text | Marker |
|---|---|---|---|---|---|
| Carroll et al., "The Minimal Manual" (HCI 3(2):123–153) | 1987 | Brevity, attention coordination, error recognition/recovery, post-training reference | 2 experiments vs commercial manual; MM "superior in the specific areas predicted" | Skill = task cards + recovery steps, not tutorial prose | [P abstract] |
| Carroll, *The Nurnberg Funnel* (MIT Press) | 1990 | "Prescribe less"; design for active learners | Book; case studies | Don't pour knowledge in; give the agent the action + check | [S] |
| Williams & Farkas, "Minimalism Reconsidered" (SIGCHI Bull. 24(2)) | 1992 | Critique: guided exploration unsupported | Literature review | Keep brevity/task/error; skip "let it infer" | [P] |
| IBM DQTI (Hargis et al.; 3rd ed. Carey et al. 2014) | 1998/2004/2014 | 9 quality characteristics: task orientation, accuracy, completeness, clarity, concreteness, style, organization, retrievability, visual effectiveness | Practitioner handbook, checklists | Review rubric for skills/CLAUDE.md | [S] (publisher TOC) |
| Writer's Workbench (MacDonald et al. IEEE TCOM 30(1); BSTJ 62(6)) | 1982–83 | Automated proofreading + style stats vs exemplar norms | 10-week field study, 2 writer groups | Prompt/skill linters; norms from best examples; low-noise output | [P] BSTJ, [S] IEEE |
| Kernighan & Plauger, *Elements of Programming Style* | 1974 (2nd ed. 1978) | Rules from rewriting real code; "Write clearly — don't be too clever" | Worked before/after examples | Clarity > cleverness in prompts; comments must agree with code | [S] |
| Unix man pages (1971 → man-pages(7), mdoc(7)) | 1971– | Fixed section order; one-line NAME description; BUGS/CAVEATS; SEE ALSO | Convention, 50+ yr survival | Skill frontmatter + fixed sections; description = one-line trigger | [P] |
| Flesch Reading Ease | 1948 | 206.835 − 1.015·(words/sentence) − 84.6·(syllables/word) | Regression on graded school passages | Cheap smoke alarm only | [S] formula; [P] as quoted by Kincaid |
| Kincaid et al. (Navy RBR 8-75) | 1975 | GL = .39·(w/s) + 11.8·(syl/w) − 15.59 | 531 Navy enlisted, 18 manual passages, cloze criterion | Shows formulas are population-calibrated | [P] |
| Redish 2000 (ACM JCD 24(3):132–137); Klare 2000 same issue | 2000 | Formulas ignore reader differences, content, layout, retrieval aids; test with users instead | Critique | Measure task success (evals), not surface stats | [S] |

## 1. Minimalism (Carroll, IBM Watson)

- Minimal Manual: designed against problems people had with "state-of-the-art self-instruction manuals"; features: **brevity, better coordination of attention between system and manual, specific error recognition and recovery training, enhanced post-training reference support**; two experiments vs a commercially developed self-instruction manual; MM gave "more efficient learning progress" and was "superior in the specific areas predicted by its design" [P abstract: [PSU Pure](https://pure.psu.edu/en/publications/the-minimal-manual/), DOI 10.1207/s15327051hci0302_2; [IBM Research](https://research.ibm.com/publications/the-minimal-manual)].
- Specific effect sizes commonly cited (≈40% less learning time, ≈58% more subtasks completed) — **[U]**, from memory; not in any page I could read. Guided-exploration cards: 25 cards replacing a 94-page manual, learning in "about half the time" [S: [instructionaldesign.org](https://www.instructionaldesign.org/theories/minimalism/) summarising Carroll 1990 ch. 5].
- Williams & Farkas list the four characteristics as (1) brevity, (2) focus on real tasks, (3) error recognition/recovery, (4) guided exploration; note practitioners often misread minimalism "simply as a prescription for brevity" [P: [Williams & Farkas 1992, SIGCHI Bulletin 24(2)](https://faculty.washington.edu/farkas/dfpubs/Williams-Farkas-MinimalismReconsidered.pdf)].
- Their verdict: agree manuals "should be succinct, ... focus on real tasks and activities, and ... support error recognition and recovery"; guided exploration "far less compelling", "little in the empirical research literature to support" it [P: same]. They also flag a confound in Black, Carroll & McGuigan 1987: the "lengthy" manual (~50% longer) was only tested in one pedagogical condition, so brevity's effect wasn't isolated [P: same].
- Later codification: van der Meij & Carroll 1995, "Principles and heuristics for designing minimalist instruction", *Technical Communication* 42(2):243–261 — principles incl. action-oriented approach, anchor in task domain, error recognition/recovery, support reading-to-do/study/locate [S: search snippets; text not read].
- → AI: an agent is the ideal "active user" — it acts immediately. Give real-task procedures and explicit failure/recovery branches. Don't rely on the model to infer unstated steps (the guided-exploration weakness bites harder for agents than humans).

## 2. IBM *Developing Quality Technical Information*

- Nine quality characteristics; 3rd-edition chapters: Task orientation, Accuracy, Completeness, Clarity, Concreteness, Style, Organization, Retrievability, Visual effectiveness, then "Applying more than one quality characteristic" and "Reviewing, testing, and evaluating technical information" [S: [InformIT publisher page](https://www.informit.com/store/developing-quality-technical-information-a-handbook-9780133119008); [Pearson](https://www.pearson.com/store/en-us/p/developing-quality-technical-information-a-handbook-for-writers-and-editors/P200000000159/9780133118971)].
- Definitions (search snippet): completeness = "inclusion of all necessary parts—and only those parts"; clarity = understood "the first time"; retrievability = find specific items "quickly and easily" [S].
- 1st edition 1998 (Hargis et al., Prentice Hall), 2nd 2004 (IBM Press) — **[U]** dates from memory. Book itself not read.
- → AI: "all necessary parts and only those" is the right completeness bar for a skill. Use the 9 characteristics as a review checklist for CLAUDE.md/skills; retrievability = can the agent grep/locate the rule.

## 3. Bell Labs Writer's Workbench

- WWB = programs for "evaluation and editing": proofread, analyze style, reformat, and give information about English [P: [MacDonald 1983, BSTJ 62(6)](https://archive.org/details/bstj62-6-1891); saved `sources/bstj62-6-1891-macdonald-wwb-rationale.txt`]. IEEE paper: MacDonald, Frase, Gingrich, Keenan, "The Writer's Workbench: Computer Aids for Text Analysis", IEEE Trans. Commun. 30(1):105–110, 1982; detects split infinitives, spelling/punctuation errors, long sentences, wordy phrases, passives [S: [Semantic Scholar](https://www.semanticscholar.org/paper/1c32eb336cc4e8b900f33789553ceae3108940a4) via search].
- `wwb` runs `proofr` (spelling, punctuation, doubled words, wordy/misused phrases, split infinitives) and `prose` (readability + sentence stats, suggestions); `prose -tm` compares against "good Bell Laboratories Technical Memoranda", `-t` training docs, `-x` user standards file [P: [wwb(1)](https://man.cat-v.org/unix_WWB/1/wwb)].
- **Norms from exemplars:** department heads named their best technical writers; those writers named their best documents → 28 docs; a training editor picked 34; `style` stats' means and SDs became the standards [P: MacDonald 1983].
- **Own caveat on readability:** formulas "can be fooled"; same score with sentences reversed; "comprehensibility ... is not necessarily improved, although the reading grade score is, by simply shortening words and sentences"; principles "are not absolutes" — variation needed [P: MacDonald 1983].
- **Field study:** 10 weeks, two groups (full-time writers vs writing-as-part-of-job); mean helpfulness 3.8/5; writers found more errors under time pressure with WWB output; *perceived* less editing time but total writing+editing time unchanged; `acro` (lists all acronyms) rated 2.7 "because it gave them too much output", nobody used it after week 3; use driven "more strongly ... by individual needs than by our recommendations" [P: [Gingrich 1983, BSTJ 62(6)](https://archive.org/details/bstj62-6-1909)].
- → AI: lint prompts/skills against stats of your *best* skills, not abstract rules; keep checker output short or it gets ignored (same for hook output fed to agents); measure real outcome (time, errors), not perceived benefit.

## 4. Kernighan & Plauger, *The Elements of Programming Style*

- Rules (appendix "Summary of Rules", 2nd ed.): "Write clearly — don't be too clever."; "Say what you mean, simply and directly."; "Don't comment bad code — rewrite it."; "Make sure comments and code agree."; "Don't over-comment."; "Use variable names that mean something."; "Don't patch bad code — rewrite it."; "Make it right before you make it faster."; "Test programs at their boundary values." [S: [mirror of appendix](https://www.miketaylor.org.uk/tmp/eops-rules.html)].
- Method: rules drawn from critiquing and rewriting code taken from published programming textbooks — **[U]** (memory; book not read). 1st ed. 1974, 2nd 1978, McGraw-Hill — [S]/[U] for 1978.
- → AI: "say what you mean, simply and directly" beats clever prompt tricks; "comments and code agree" = docs/CLAUDE.md must match the live config (stale rules mislead agents silently); "don't patch bad prompt — rewrite it" when a skill accrues exception clauses.

## 5. Unix man page conventions

- 1971 First Edition `cat(I)` already has NAME / SYNOPSIS / DESCRIPTION / FILES / SEE ALSO / DIAGNOSTICS / BUGS / OWNER ("ken, dmr"); DESCRIPTION gives use-case examples ("about the easiest way to print a file") [P: [unix-1st cat](https://man.cat-v.org/unix-1st/1/cat)].
- Linux `man-pages(7)`: fixed order NAME, LIBRARY, SYNOPSIS, CONFIGURATION, DESCRIPTION, OPTIONS, …, EXIT STATUS, RETURN VALUE, ERRORS, ENVIRONMENT, FILES, …, NOTES, CAVEATS, BUGS, EXAMPLES, …, SEE ALSO. "Where a traditional heading would apply, please use it; this kind of consistency can make the information easier to understand." DESCRIPTION: "Omit internals and implementation details unless they're critical for understanding the interface. Describe the usual case" [P: [man-pages(7)](https://man7.org/linux/man-pages/man7/man-pages.7.html)].
- `mdoc(7)`: NAME = `.Nm` names + `.Nd` "a one line description"; DESCRIPTION "begins with an expansion of the brief, one line description in NAME"; BUGS = "Known bugs, limitations, and work-arounds" [P: [mdoc(7)](https://man.openbsd.org/mdoc.7)]. mdoc is semantic markup (`Nm`, `Fl`, `Ar`) vs `man`'s presentational macros — [S]/[U], not re-checked in text.
- → AI: SKILL.md `description` ≈ `.Nd` (one line, what it does + when) — the only part always loaded; body ≈ DESCRIPTION expanding it; add explicit CAVEATS/ERRORS sections; SEE ALSO = pointers instead of duplicated content; fixed order lets both humans and agents jump to a slot.

## 6. Task-oriented documentation

- Task orientation is DQTI's first quality characteristic [S] and "focus on real tasks" is a minimalism pillar [P: Williams & Farkas]. IBM's corporate shift from feature/command-oriented manuals to task-oriented libraries in the 1980s, partly driven by Carroll's work at Watson — **[U]**.
- → AI: organize skills by user goal ("cut a release"), not by tool ("git flags"); one task per skill; prerequisites and success check inside the task.

## 7. Readability formulas and critique

- Flesch 1948, "A new readability yardstick", *J. Applied Psych.* 32(3):221–233; RE = 206.835 − 1.015·ASL − 84.6·ASW [S: search snippets]. Kincaid report quotes the old Flesch RE with the syllable term per 100 words [P; OCR of coefficient garbled].
- Kincaid et al. 1975, Naval Technical Training Command Research Branch Report 8-75: ARI, Fog Count, Flesch recalculated "for Navy use"; 531 enlisted personnel, four technical schools; reading level by Gates-MacGinitie comprehension; comprehension of 18 Rate Training Manual passages by cloze (every 5th word deleted); passage grade = level at which 50% of readers score ≥35% cloze; new Flesch-derived GL = .39(w/s) + 11.8(syl/w) − 15.59; formulas "are specifically for Navy use" [P: [UCF STARS scan](https://stars.library.ucf.edu/istlibrary/56); saved `sources/kincaid-1975-ucf.pdf`; also [DTIC ADA006655](https://apps.dtic.mil/sti/pdfs/ADA006655.pdf), blocked to script].
- Critique: Redish 2000 — formulas built for children's school books, not adult technical docs; ignore reader differences and effects of content, layout, retrieval aids; overweight countable features; usability testing better [S: abstract via search; [jcd.bib entry](https://ftp.math.utah.edu/pub/tex/bib/idx/jcd/24/3/132_137.html)]. Same issue: Klare 2000 and Schriver 2000 commentaries [S]. Redish & Selzer 1985, "The place of readability formulas in technical communication", *Technical Communication* 32(4) — **[U]** citation from memory.
- WWB authors' own warning: shortening raises score, not comprehension [P: MacDonald 1983].
- → AI: grade-level scores say nothing about whether an agent executes a skill correctly; they're tuned to a 1970s human population. Use them only to flag outliers; the real test is a run/eval (the LLM analogue of Redish's usability test).

## Top lessons for AI-era work

1. **Skill `description` = man `.Nd`:** one line, what + when; body expands it, never contradicts it.
2. **Fixed section order** (man-pages(7)) for every SKILL.md/CLAUDE.md: purpose → usage → steps → errors/caveats → see also; reuse headings before inventing new ones.
3. **Task cards, not tutorials** (Carroll): each skill/procedure = one real task, imperative steps, explicit "if X fails, do Y" recovery.
4. **Don't make the agent infer** (Williams & Farkas vs guided exploration): brief, but every needed step stated.
5. **Completeness = all needed parts and only those** (DQTI): cut background the agent can look up; keep the unwritten "why" in one line.
6. **Norms from exemplars** (WWB `prose`): lint new prompts/skills against measured stats of your best ones, not generic style rules.
7. **Low-noise feedback** (WWB `acro`): hook/linter output fed to agents or humans must be short, or it gets ignored.
8. **Comments and code agree** (K&P): CLAUDE.md/docs that drift from live config are worse than none — point to the source of truth.
9. **Rewrite, don't patch** (K&P): when a prompt accretes exception clauses, rewrite it.
10. **Readability score ≠ quality** (MacDonald, Redish): never optimise prompts for Flesch/FKGL; evaluate by task success on real runs.
11. **Measure outcomes, not impressions** (Gingrich: perceived time saved, total time unchanged): judge a skill by eval results, not by how it feels.
12. **Retrievability** (DQTI): one rule, one greppable place, predictable heading — agents locate by search too.

## Unverified / caveats

- Carroll MM effect sizes (≈40% less time, ≈58% more subtasks) — [U]; only abstract read. Need HCI 3(2) full text or *Nurnberg Funnel* ch. 5–6.
- "25 cards vs 94-page manual, half the time" — [S] secondary summary only.
- DQTI: book not read; 9 characteristics from publisher TOC [S]; 1998/2004 edition dates [U].
- K&P rules via an online appendix mirror [S]; "examples from textbooks" method [U]; 2nd-ed year 1978 [U].
- MacDonald et al. 1982 IEEE abstract content [S] (Semantic Scholar 403, IEEE paywalled); BSTJ 1983 papers read via archive.org OCR (minor OCR noise possible).
- Flesch 1948 original not read; formula [S]. Kincaid's quoted old-Flesch coefficient is OCR-garbled ("836").
- Redish 2000 content [S] from abstract; Redish & Selzer 1985 citation [U].
- IBM 1980s shift to task orientation driven by Carroll [U].
- mdoc semantic-vs-presentational claim [U]/[S].
- All "→ AI" mappings are inference; none of these sources tested LLM readers.
- Blocked: DTIC PDF (script fetch failed; UCF copy used), Nokia Bell Labs pubs page (403), tandfonline (paywall), stc.org (maintenance page).
