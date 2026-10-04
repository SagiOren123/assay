# Missing sources

Primary sources that neither `bin/fetch-url` nor a manual browser download has produced yet. Get one, drop it into the listed `sources/` folder, and ask Claude to check the claim and move it to [P] in the note. Tick the box when it's done.

Why each claim is still open is recorded in the note's "Unverified / caveats" section. This file is only the to-get list.

Last updated: 2026-10-04.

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

## Done (for the record)

Got and checked 2026-10-04:
- **By `bin/fetch-url`:** Knuth TUGboat 1990, Hardy *Confused Deputy*, Miller thesis, Karger & Schell 2002, the curl bounty post, VAXcluster paper, NASA OIG IG-12-012, Straight 1996 (DTIC).
- **Your downloads:** ADP 6-0 (2019 and 2012), ICAO Doc 4444, ITIL 4 Foundation, Leonard 2004 (SBAR), WHO checklist, and the DO-178C vendor ebook (secondary, not cited).
- **Your downloads (batch 2):** z/Architecture *Principles of Operation* SA22-7832-13 (the -02 and -06 editions are superseded and weren't copied), and Avgustinov 2016 QL/CodeQL. *The TeXbook* didn't match any open claim.
- **Your downloads (batch 3):** INCOSE GtWR v2.1 (2017) and v4 summary sheet (2023) → C1–C9 [P]; NEJM slide set for Haynes 2009 (design [P]); S1000D Issue 6.0 Chapter 8.2.5 (no dates, not copied).
- **By `bin/fetch-url` (batch 3):** TC 25-20 (Wayback of the Air University mirror), DITA 1.3 Part 2 spec, Wirth *Plea* (cr.yp.to scan, OCR'd), *The Evolution of Forth* (forth.com full text; corrected the 1968/1971 dates).
- **By `bin/fetch-url` (batch 2):** Knuth, "The TeX tuneup of 2021", TUGboat 42(1) (version 3.141592653 [P]).
