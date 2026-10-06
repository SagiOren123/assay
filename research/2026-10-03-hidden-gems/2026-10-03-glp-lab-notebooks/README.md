# GLP, lab notebooks, data integrity → lessons for agent run logs

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

**Date:** 2026-10-04 · **Markers:** [P] primary-verified (doc saved in `sources/`, text read) · [S] secondary · [U] unverified / from memory

## Question

What do Good Laboratory Practice (FDA 21 CFR 58, OECD GLP), electronic-records rules (21 CFR 11), ALCOA data integrity, and lab-notebook practice actually require — and which parts transfer to AI-era work: agent run logs, `research/YYYY-MM-DD-slug/README.md` notes, evidence capture, independent verification?

## Method

- eCFR versioner API, Title 21 Parts 58 + 11 as of 2025-06-01 (XML + flattened text) [P].
- Federal Register via govinfo: 1976 proposed rule (41 FR 51206) and 1978 final rule (43 FR 59986), GLP pages sliced from full-issue PDFs, OCR text grepped [P].
- FDA "Data Integrity and Compliance With Drug CGMP — Q&A, Guidance for Industry", Dec 2018 (fda.gov/media/119267/download) [P].
- OECD GLP Principles (ENV/MC/CHEM(98)17): 2 fetch attempts incl. `bin/fetch-url` failed → not verified, all OECD claims [U].
- Reproducibility-crisis papers: not fetched (tool budget) → [U].
- Source catalogue: `sources/INDEX.md`.

## Verdict

GLP is less about "good science" than about **reconstructability by an outsider**: a pre-approved protocol, raw data defined as whatever is needed to reconstruct the report, append-only corrections with reason + who + when, a QA unit independent of the study team that signs a statement in the final report, and archives. The FDA rule was a reaction to inspection findings of bad records and protocol deviations [P: 41 FR 51207; 43 FR 59986]; the named IBT scandal does **not** appear in either FR text I grepped [P-negative, OCR caveat] — its link is historical lore [U]. Every core mechanism maps cheaply onto agent work: Question/Method = protocol, `sources/` = raw data/true copies, [P]/[S]/[U] = attributable evidence grading, append-only logs = no-erasure rule, a separate verifier agent = QAU. Biggest gap in this repo's convention today: no pre-registration step (protocol written before results), no amendment discipline for edited verdicts, and no independent-review statement.

## Comparison

| Regime | Scope | Core record rule | Independence | Source |
|---|---|---|---|---|
| FDA GLP 21 CFR 58 (final 1978, eff. 1979-06-20) | Nonclinical safety studies for FDA-regulated products | Data "recorded directly, promptly, and legibly in ink", dated, signed; changes "not to obscure the original entry", with reason, dated, signed (58.130(e)) | QAU "entirely separate from and independent of" study personnel (58.35(a)) | [P] eCFR 2025; 43 FR 59986 |
| OECD GLP Principles (1981 decision; revised 1997, pub. 1998) | Non-clinical health/environmental safety tests, OECD Mutual Acceptance of Data | Similar: study plan, raw data, QA, archives | QA programme independent of study | [U] fetch failed |
| 21 CFR 11 (62 FR 13464, 1997-03-20) | Electronic records/signatures under FDA predicate rules | Time-stamped audit trail of create/modify/delete; "Record changes shall not obscure previously recorded information" (11.10(e)) | Signatures carry name, time, meaning (11.50); linked so not excisable (11.70) | [P] eCFR 2025 |
| FDA Data Integrity guidance (Dec 2018) | Drug CGMP (Parts 210/211/212) — **not** GLP directly | ALCOA: "attributable, legible, contemporaneously recorded, original or a true copy, and accurate" | Audit-trail review; metadata preserved | [P] |
| ALCOA+ (complete, consistent, enduring, available) | Industry/EMA/MHRA usage | Adds four attributes | — | [U] |
| Paper lab notebook practice | Academic/industrial R&D, patents | Bound, page-numbered, ink, dated, witnessed, single-line strike-through, no blank gaps | Witness co-signs | [U] (Part 58 ink/no-obscure rule [P] is the regulatory analogue) |

## Body

### Origin: FDA 1976 proposal → 1978 final rule
- Proposed 1976-11-19 as Part 3e (41 FR 51206); 120-day comment period; hearings Feb 15–16 1977; 22 oral presentations, 174 written comments [P: 43 FR 59986].
- Final rule: new Part 58, effective 1979-06-20; first of a series of regs from the **FDA Bioresearch Monitoring Program** [P: 43 FR 59986].
- Justification: "investigatory findings by the agency that some studies submitted in support of the safety of regulated products have not been conducted in accord with acceptable practice," so data were not always "of a quality and integrity to assure product safety" [P: 43 FR 59986 summary].
- 1976 proposal: "for-cause" inspections "Deficiencies were found during inspections of the testing facilities of major pharmaceutical firms, inspections of several private contract testing facilities, and internal reviews of toxicity studies of color additives conducted by FDA"; "How widespread or serious the problems are is not known at this time" [P: 41 FR 51207]. Listed deficiencies include technical personnel "unaware of the importance of protocol adherence, accurate observations, … accurate recordkeeping and record transcription" [P: 41 FR 51207, OCR two-column text].
- Pilot GLP inspection program began Dec 1976; results published as OPE Study 42 (notice 42 FR 56799, 1977-10-28) [P: 43 FR 59986].
- IBT (Industrial Bio-Test Laboratories) — grep of both FR texts for "Bio-Test"/"Industrial Bio" returned nothing [P-negative; OCR could miss]. Common account: IBT fraud + Searle study problems surfaced in 1975–76 Senate (Kennedy) hearings; IBT officials convicted 1983 [U].

### What Part 58 requires (current text)
- **Raw data** = "any laboratory worksheets, records, memoranda, notes, or exact copies thereof, that are the result of original observations and activities … and are necessary for the reconstruction and evaluation of the report"; verified exact transcripts may substitute; includes computer printouts, magnetic media, instrument data [P: 1978 §58.3(k), unchanged in spirit today].
- **Protocol first:** "approved written protocol that clearly indicates the objectives and all methods" (58.120(a)); changes "and the reasons therefore shall be documented, signed by the study director, dated, and maintained with the protocol" (58.120(b)); study "conducted in accordance with the protocol" (58.130(a)) [P].
- **Study director** = "single point of study control"; assures unanticipated responses are "accurately recorded and verified" (58.33) [P].
- **Recording:** see table, 58.130(e); automated systems must identify who entered data at time of input, same no-obscure rule [P].
- **QAU** (58.35): independent of study staff; maintains master schedule + protocol copies; inspects; reports problems and corrective actions; checks no deviations "without proper authorization and documentation"; reviews final report so "reported results accurately reflect the raw data"; signs statement in the final report listing inspection dates and findings [P].
- **Final report** (58.185): objectives/procedures of approved protocol "including any changes"; signed and dated by study director; corrections only "in the form of an amendment" identifying the changed part and reasons, signed and dated [P].
- **Archives/retention** (58.190, 58.195): retain raw data, protocols, reports, specimens; archives for "orderly storage and expedient retrieval"; retention periods tied to application dates (e.g. ≥2 years after approval) [P].

### Part 11 — electronic records (1997)
- Trustworthy e-records "generally equivalent to paper records" (11.1) [P].
- 11.10(e): "secure, computer-generated, time-stamped audit trails to independently record the date and time of operator entries and actions that create, modify, or delete electronic records"; retained as long as the records [P].
- 11.50 signature manifests name, date/time, **meaning** (review, approval, authorship); 11.70 signature-record linking [P].
- FDA's 2003 "Scope and Application" guidance narrowed enforcement [U].

### ALCOA
- FDA 2018 Q&A defines data integrity as "completeness, consistency, and accuracy"; ALCOA expanded; each letter mapped to CGMP sections (e.g. contemporaneous → 211.100(b), 211.160(a)) [P].
- Metadata: "contextual information required to understand data … the number '23' is meaningless without … 'mg'" [P].
- Audit trail: "secure, computer-generated, time-stamped electronic record that allows for reconstruction of the course of events"; reprocessing needs "change justification" [P].
- Acronym attributed to Stan Woollen (FDA, 1990s) [U]; ALCOA+ adds Complete, Consistent, Enduring, Available [U].

### OECD GLP
- 1981 Council Decision on Mutual Acceptance of Data (C(81)30) adopted GLP principles; revised 1997, published 1998 as ENV/MC/CHEM(98)17 (No. 1 of the OECD GLP series); terms "study plan", "test facility management", "Quality Assurance Programme" [U — both fetch routes failed].

### Lab notebooks
- Conventions: bound and page-numbered, permanent ink, dated entries, single-line strike-through with initials/date, no erasures or removed pages, witnessed/countersigned (historically for US first-to-invent patent proof) [U]. Part 58.130(e) is the binding regulatory version of the ink/date/sign/no-obscure part [P].

### Reproducibility crisis
- Begley & Ellis 2012 (Nature 483:531) — Amgen confirmed 6/53 landmark preclinical oncology findings [U].
- Open Science Collaboration 2015 (Science 349:aac4716) — ~36% of 100 psychology replications significant [U].
- Baker 2016 (Nature 533:452) survey — >70% of researchers failed to reproduce others' experiments [U].
- Pre-registration / Registered Reports = protocol-before-results, the GLP 58.120 idea transplanted to academia [U].

### Mapping to this repo
- Question+Method ≈ protocol; Verdict ≈ final report; `sources/` ≈ archive of raw data / true copies; [P]/[S]/[U] ≈ attributability + QA marking; `bin/fetch-url` + verify-saved-file ≈ "verified exact transcript" rule.
- Missing: dated protocol before execution; amendment log when a verdict changes; QA statement by a separate reviewer; run-log audit trail linking each claim to the fetch that produced it.
- Siblings: [double-entry bookkeeping](../2026-10-03-double-entry-bookkeeping/) (append-only correction via reversing entry, same idea as no-obscure), [knowledge management](../2026-10-03-knowledge-management/).

## Top lessons for AI-era work

1. **Raw data = what's needed to reconstruct the verdict** (58.3(k)) → save every fetched primary doc to `sources/` plus the command/URL that got it; a claim without a reconstructable trail is [U].
2. **Protocol before data** (58.120) → write Question + Method (and planned sources) and timestamp them before fetching; record deviations ("OECD fetch failed → [U]") in Method, never silently.
3. **Never obscure the original** (58.130(e), 11.10(e)) → agent logs and READMEs are append-only for verdicts: strike/amend with date + reason, don't rewrite history; keep raw transcripts.
4. **Amend, don't edit, the final report** (58.185(c)) → a changed verdict gets an "Amendment YYYY-MM-DD: what, why" section.
5. **Independent QA unit** (58.35) → a different agent/session (not the author) re-checks [P] claims against `sources/` and appends a signed "QA statement: date, what checked, findings".
6. **Attributable + contemporaneous** (ALCOA) → each log line: actor (model/agent id, human), timestamp, tool call; write notes during the run, not reconstructed after.
7. **Metadata or it's meaningless** ("23" vs "23 mg") → record model ID, prompt/skill version, tool versions, date-of-source (e.g. eCFR as-of date) with every AI experiment result.
8. **Signature meaning** (11.50) → distinguish "authored", "reviewed", "approved" markers; [P] means "I read the primary text", not "I believe it".
9. **True copy, verified** → after a fallback fetch (Wayback, browser UA) confirm the file is the real document (type, title, key phrase) before marking [P].
10. **Master schedule** (58.35(b)(1)) → keep an index of runs with status (planned/running/final/amended) — `research/` dir listing + verdict line approximates it.

## Unverified / caveats

- IBT as GLP trigger: not named in 41 FR 51206 or 43 FR 59986 per OCR grep; Senate hearings, Searle, 1983 convictions all [U].
- All OECD GLP details (1981 decision, 1997/1998 revision, document number) [U] — fetches failed.
- ALCOA+ attributes and Woollen attribution [U]. FDA 2018 guidance is CGMP-scoped; applying ALCOA to GLP is industry convention [U].
- Paper notebook conventions (bound, witnessed, patents) [U].
- Reproducibility numbers (Begley & Ellis, OSC 2015, Baker 2016) [U] — from memory, not fetched.
- Part 11 2003 Scope & Application guidance [U].
- Part 58 quotes from eCFR as of 2025-06-01; current (2026) text not re-checked; FDA proposed GLP revisions (2016) status [U].
- 1976/1978 FR texts are OCR of two-column scans; quotes stitched across columns may have small errors; whether 1978 §58.130(e) already had "not obscure" wording not confirmed (OCR grep miss).
