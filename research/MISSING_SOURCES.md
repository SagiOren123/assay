# Missing sources

Primary sources that neither `bin/fetch-url` nor a manual browser download has produced yet. Get one, drop it into the listed `sources/` folder, and ask Claude to check the claim and move it to [P] in the note. Tick the box when it's done.

Why each claim is still open is recorded in the note's "Unverified / caveats" section. This file is only the to-get list.

Last updated: 2026-10-07.

## proven-legacy-standards → `2026-10-03-proven-legacy-standards/sources/`

### Paywalled: needs a library, a purchase or institutional access
- [ ] **Haynes et al. 2009, WHO surgical checklist**, NEJM 360:491–9. Your file was only the 2-page supplementary appendix. https://www.nejm.org/doi/full/10.1056/NEJMsa0810119 (would verify: study design and full results; the headline numbers are already [P] from the abstract) NEJM slide set obtained (design confirmed); full paper still needed for the result tables.
- [ ] **Starmer et al. 2014, I-PASS**, NEJM 371:1803–12. https://www.nejm.org/doi/full/10.1056/NEJMsa1405556 (same: the abstract is already [P])
- [ ] **DO-178C** (RTCA, 2011). The standard itself, not the vendor ebook. RTCA store: https://www.rtca.org/ (would verify: Annex A tables, Level A objective counts, MC/DC by level)
- [ ] **ISO/IEC/IEEE 29148:2018**. https://www.iso.org/standard/72089.html (would verify: the list of characteristics of good requirements)

### Bot-walled: try in a browser
- [ ] **ICAO Annex 11** (ATS), §3.7.3 readback. Low priority: Doc 4444 already covers it [P].

### Not tracked down yet: find any primary copy
- [ ] **Ohno, *Toyota Production System: Beyond Large-Scale Production*** (1978 JP; Productivity Press 1988 EN). Book. (would verify: kanban, heijunka, genchi genbutsu wording; TPS 1948–70s dates; the seven wastes in Ohno's own words)
- [ ] **DO-178 (1982) and DO-178B (1992) release dates.** RTCA or FAA history page.
- [ ] **S1000D 1984/1989 origin dates.** https://www.s-series.org/s1000d/about-s1000d/ didn't state them. The Issue 6.0 file you got was only Chapter 8.2.5. Look for Chapter 1 (Introduction) or the S1000D history page.
- [ ] **Auftragstaktik history** (Prussian mission-type orders). Primary military-history source.
- [ ] Most Tier 2 appendix rows: see the note.

## foundational-software → `2026-10-03-foundational-software/sources/`

### Paywalled
- [ ] **Teitelbaum & Reps 1981, Cornell Program Synthesizer**, CACM 24(9). ACM DL. Abstract: https://research.cs.wisc.edu/wpis/abstracts/cacm81.abs.html The Wisconsin page has the abstract only, with no PDF link.

### Not fetched yet: likely free, try `bin/fetch-url`
- [ ] **COBOL scale figures** (220B lines, 95% of ATM swipes): the Reuters 2017 graphic, and its own source. The Reuters graphic page is JavaScript-only and fetches no text, so open it in a browser: http://fingfx.thomsonreuters.com/gfx/rngs/USA-BANKS-COBOL/010040KH18J/index.html
- [ ] **Burroughs B5000** (Barton 1961, "A new approach to the functional design of a digital computer"); **HyperCard**; **Xanadu** (Nelson). Only abstracts or snippets read. (Forth: done.)

## completed-staff-work → `2026-10-03-hidden-gems/2026-10-03-completed-staff-work/sources/`

- [ ] **FM 5-0, *Planning and Orders Production* (current edition, 2022 or 2024).** armypubs blocked it and Wayback returned 404, so the note uses FM 5-0 (2005). Search "FM 5-0" on https://armypubs.army.mil/. (would verify: current MDMP steps, the 1/3–2/3 rule paragraph, and confirmation/backbrief wording)
- [ ] **"Completed Staff Work", 1942 original** (*Army and Navy Journal*, 29 Jan 1942), or any scan earlier than the 1943 First Canadian Army reissue. (would verify: Lerch attribution)

## agent-communication → `2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/`

### Bot-walled: try in a browser
- [ ] **FIPA SC00037J** Communicative Act Library. http://www.fipa.org/specs/fipa00037/SC00037J.pdf (would verify: act count, inform/request FP+RE)
- [ ] **FIPA SC00061G** ACL Message Structure. http://www.fipa.org/specs/fipa00061/SC00061G.pdf (would verify: mandatory performative, conversation-id/reply-with/in-reply-to)
- [ ] **FIPA SC00026H** Request Interaction Protocol. http://www.fipa.org/specs/fipa00026/SC00026H.pdf (would verify: agree/refuse/failure sequence)

### Paywalled / books
- [ ] **Grice 1975** "Logic and Conversation", Syntax and Semantics 3 (or *Studies in the Way of Words*, 1989). Currently [S] via lecture handout.
- [ ] **Austin 1962** *How to Do Things with Words*; **Searle 1969** *Speech Acts*. Currently [U].

## programming-books (Batch 1) → `2026-10-07-programming-books/sources/`

Studies that the books cite but don't reprint. They are [S] via the book (PROTOCOL: no web fetches). No candidate rests on one of them alone.

### Papers and books
- [ ] **van der Hoek & Petre (eds.) 2013, *Software Designers in Action*** (CRC Press), plus the research behind Petre & van der Hoek's 66 items. (would verify: the expert behaviors the book states without citations; Petre digest) Sought 2026-10-07: no free PDF/EPUB (CRC/Routledge/O'Reilly paywall; archive.org 0 hits). Adjacent only: `sources/shaw-petre-design-spaces.pdf`.
- [x] **Nagappan, Maximilien, Bhat & Williams 2008**, "Realizing quality improvement through test driven development", *Empirical Software Engineering* 13. (would verify: the TDD defect-reduction numbers that Martin quotes in *Clean Coder* Ch 5) Got 2026-10-07: `sources/nagappan-2008-tdd.pdf` (MSR author PDF). Not this: `sources/nagappan-2008-org-structure.pdf` is Nagappan, Murphy & Basili 2008 org-structure TR. Checked: partly, 40–90% fewer defects vs Martin's "2X–10X" (digests/source-checks.md).
- [ ] **Poole & Huisman 2001**, "Using Extreme Programming in a Maintenance Environment", *IEEE Software* 18(6). (would verify: the 60% cost and 66% fix-time numbers Beck quotes in *XP Explained*)
- [x] **Parnas 1972**, "On the Criteria To Be Used in Decomposing Systems into Modules", CACM 15(12). (would verify: the information-hiding origin Ousterhout §5.1–5.2 gives) Got 2026-10-07: `sources/parnas-1972-criteria.pdf`, plus the 1971 CMU tech report version `sources/parnas-1971-criteria-tr.pdf`. Checked: confirmed (digests/source-checks.md).
- [x] **Yuan et al. 2014**, "Simple Testing Can Prevent Most Critical Failures", OSDI. (would verify: the error-handling failure statistic Ousterhout §10.1 cites) Got 2026-10-07: `sources/yuan-2014-simple-testing.pdf`. Checked: confirmed, 92% (digests/source-checks.md).
- [ ] **Mitchell & McKim 2002, *Design by Contract, by Example***. (would verify: the CQS wording Clausen §5.3.2 uses; Q1-adjacent) Ch 1 sample (Pearson) fetched and checked 2026-10-07: no CQS statement, so it was deleted. The CQS chapter is still needed; the full book is paywalled.
- [x] **Sadowski et al. 2018**, "Modern Code Review: A Case Study at Google", ICSE-SEIP; **Sadowski et al. 2015**, "Tricorder", ICSE; **Sadowski, Stolee & Elbaum 2015**, "How Developers Search for Code", FSE. (would verify: the review-size, false-positive and search-intent numbers in Winters Chs 9, 17, 20) Got 2026-10-07: code review 2018 as `sources/sadowski-2018-code-review.pdf` (+ `sadowski-2018-code-review-4476.pdf`), code search 2015 as `sources/sadowski-2015-code-search.pdf`, Tricorder as `sources/sadowski-2015-tricorder.pdf`. Checked: confirmed, with one overstatement in Winters ("almost all" single-reviewer); see digests/source-checks.md.
- [ ] **The IBM code-inspection study** cited in Winters Ch 9 p171, and Google's **EPR readability study** (internal; Ch 3 p66). (would verify: the review-benefit claims; the EPR study may not be public) Winters footnote 5 = Fagan, "Advances in Software Inspection", IEEE TSE SE-12(7):744–751, July 1986 — closed / no OA PDF found 2026-10-07 (unpaywall empty). Got related classic: `sources/fagan-1976-inspections.pdf` (IBM SJ 1976). EPR-adjacent public: `sources/jaspan-2020-insession.pdf` (InSession + readability case study); not the internal EPR write-up Ch 3 summarizes. Checked against Winters p65–66: partly; C++ review time −4.5%, Java not significant (digests/source-checks.md). Fagan 1976 checked: makes the same claim, adjacent only (digests/source-checks.md).
- [x] **Forsgren, Humble & Kim 2018, *Accelerate*** (DORA). (would verify: trunk-based development as a predictor of performance, Winters Chs 16 and 23) Already in `programming_books/` (your download is the same sha256); Batch 3 reads it in full, and the claim is checked then.
- [x] **Hsee 1998**, "Less Is Better", *J. Behavioral Decision Making* 11:107–121. Low priority, not load-bearing (Clausen Ch 9 intro). Got 2026-10-07: `sources/hsee-1998-less-is-better.pdf`. Checked: partly (digests/source-checks.md).

### Got, not on the list above (your downloads, 2026-10-07; copied to `sources/`, not read yet)
- [x] **Meyer, "Design by Contract"** (book chapter, 50 pp.; `sources/meyer-dbc-chapter.pdf`). Primary source for Q1, which has only secondary sources so far. OOSC (Batch 2) is still the planned main source.
- [x] **Cheng et al. 2025**, "Agentic Bug Reproduction for Effective Automated Program Repair at Google", arXiv 2502.01821 (`sources/cheng-2025-agentic-bug-repro.pdf`). Could back C35 `debug` and C15 (reproduce first).
- [x] **Shaw & Petre**, "Design Spaces and How Software Designers Use Them: a sampler", arXiv 2407.18502 (`sources/shaw-petre-design-spaces.pdf`). Related to the Petre research; not *Software Designers in Action*.
- [x] **Verdecchia & Bogner 2026**, "Empirical Software Engineering in Practice: Insights from Google", arXiv 2609.00247 (`sources/verdecchia-bogner-2026-ese-google.pdf`). Background only.
- [x] **Guéhéneuc & Khomh 2018**, "Empirical Software Engineering" (`sources/gueheneuc-khomh-2018-ese.pdf`). Off-topic for Batch 1.
- Not new: `software-design-decoded-…pdf` is the same sha256 as the Petre book already in `sources/`.

### Web pages (fetch later, outside this run)
- [x] **Doug Seven, "Knightmare: A DevOps Cautionary Tale"** (blog). The Knight Capital 2012 facts in Clausen §10.8 rest on it. Got 2026-10-07 (your saved page): `sources/seven-2014-knightmare.html`. Checked: partly, 8 years not 7; the blog's own source, the SEC filing, is not obtained (digests/source-checks.md).
- [ ] **Google re:Work, Project Aristotle** (psychological safety). Cited by Clausen §10.1, §13.1; Winters Ch 3 p46 makes the same claim as "our research", unnamed. Secondary copy got 2026-10-07: `sources/psychsafety-project-aristotle.html`, a psychsafety.com summary, not Google's page. The re:Work original is still missing.

## Done (for the record)

Got and checked 2026-10-04:
- **By `bin/fetch-url`:** Knuth TUGboat 1990, Hardy *Confused Deputy*, Miller thesis, Karger & Schell 2002, the curl bounty post, VAXcluster paper, NASA OIG IG-12-012, Straight 1996 (DTIC).
- **Your downloads:** ADP 6-0 (2019 and 2012), ICAO Doc 4444, ITIL 4 Foundation, Leonard 2004 (SBAR), WHO checklist, and the DO-178C vendor ebook (secondary, not cited).
- **Your downloads (batch 2):** z/Architecture *Principles of Operation* SA22-7832-13 (the -02 and -06 editions are superseded and weren't copied), and Avgustinov 2016 QL/CodeQL. *The TeXbook* didn't match any open claim.
- **Your downloads (batch 3):** INCOSE GtWR v2.1 (2017) and v4 summary sheet (2023) → C1–C9 [P]; NEJM slide set for Haynes 2009 (design [P]); S1000D Issue 6.0 Chapter 8.2.5 (no dates, not copied).
- **By `bin/fetch-url` (batch 3):** TC 25-20 (Wayback of the Air University mirror), DITA 1.3 Part 2 spec, Wirth *Plea* (cr.yp.to scan, OCR'd), *The Evolution of Forth* (forth.com full text; corrected the 1968/1971 dates).
- **By `bin/fetch-url` (batch 2):** Knuth, "The TeX tuneup of 2021", TUGboat 42(1) (version 3.141592653 [P]).
