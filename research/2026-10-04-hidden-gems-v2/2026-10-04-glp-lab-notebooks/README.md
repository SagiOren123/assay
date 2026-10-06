# GLP, lab notebooks, and the research contract (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): Good Laboratory Practice (FDA 1978) and lab notebooks — rules for records you can reproduce and audit. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**The record rules already in the research contract are the ones that are in both the 22 Dec 1978 GLP final rule and 21 CFR Part 58 as of 30 Sep 2026. New `adopt` rows: 0.** Confidence: **medium**.

What is in both texts: an approved written protocol before the work, stating objectives and methods [P: 1978, `FR-1978-glp-columns.txt` lines 7712–7715; current § 58.120(a), `ecfr-21cfr58-2026-09-30.txt` line 375]; a change to that protocol documented, signed, dated, and kept with it [P: `fr1978-58.130.txt` lines 21–25; current § 58.120(b), line 401]; raw data defined as what is needed to reconstruct the report, with a verified exact transcript allowed in its place [P: `fr1978-58.3.txt` lines 53–66; current § 58.3(k), line 93]; entries made at the time, a change that does not hide the original, with the reason, the date, and who [P: `fr1978-58.130.txt` lines 49–69; current § 58.130(e), line 415]; a correction to the final report only as an amendment that names the part and the reason and is signed and dated [P: `fr1978-58.185.txt` lines 68–74 and `fr1978-58.185c-tail.txt` lines 1–2; current § 58.185(c), line 457]; a quality-assurance unit entirely separate from the people running the study, and a signed statement in the report [P: `fr1978-58.35.txt` lines 41–45; `fr1978-58.185.txt` lines 63–65; current § 58.35(a) and (b)(7), lines 173 and 189]. The OECD principles as revised in 1997 say the same things [P: `9789264078536-en.txt` lines 768, 1069–1077, 1168–1174, 1204–1206].

Those six are already `research/CONTRACT.md` (protocol before the fetch, the fetch log written as you go, `sources/`, append-only amendments, QA by a different agent). `INTEGRATION.md` already recorded that adoption, including the run index. This run does not propose the contract again. Rules, skills, and hooks do not add a second record rule.

Why medium: both saved texts were read for those sentences. The 1978 file is a three-column Federal Register text layer, and some cropped lines pick up a letter from the next column. The 1987 and 2002 Federal Register amendments named on the current sections were not fetched, so a word that differs is shown by setting the two saved texts side by side, not by reading the amending rule. Assumption, carried from `INTEGRATION.md`: the thing to compare is this repo's research contract, not a regulated laboratory. What would change the verdict: a requirement that is in both the 1978 rule and the current part, that the contract does not already cover, and that would change a rule, skill, hook, or setting. This run did not find one.

Two 1978 sentences are not in the current part. Studies longer than six months were to be inspected every three months [P: `fr1978-58.35.txt` lines 71–73]. Current § 58.35(b)(3) says "at intervals adequate" and the phrases "3 months" and "6 months" do not occur in the Part 58 extract [P: line 181; `rg` on that extract]. The 1978 master schedule included "status of the final report" [P: `fr1978-58.35.txt` lines 53–55]. The current list does not [P: line 177]. In § 58.130(e) the 1978 text says "direct computer input", "on the day of entry", and "computer driven" / "computer entries" [P: `fr1978-58.130.txt` lines 52–68]. The current text says "automated data collection systems", "on the date of entry", and "automated data entries" [P: line 415]. The do-not-obscure rule, the reason, the date, and the person are in both.

## Method

PROTOCOL.md written 2026-10-04T22:20:36+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

The 2026-10-03 `sources/` directory holds only `INDEX.md`. Nothing was copied. Fetched with `bin/fetch-url`. The eCFR versions call (page 1) has `latest_issue_date` 2026-09-30 [P: `ecfr-title-21-versions-page1.json` meta]. The Part 58 XML is that date. The Federal Register API search for December 1978 returned `count` 0 [P: `fr-api-1978-12-search.json`]. The 22 Dec 1978 issue PDF is the govinfo package (88,737,390 bytes). `bin/fetch-url` stopped at its 120-second limit; `curl --max-time 400` saved the file. `pdfinfo`: 320 pages. PDF pages 166–205 are FR 59986–60025. `pdftotext -bbox` on page 195 shows three columns (gaps before about x=236 and x=410). Crops of those columns are the `.txt` files cited above. `bin/totext` on a `.html` copy of the XML deleted every `<HEAD>`, so the Part 58 extract was rewritten with the heading text kept.

**Selection.** Kept the 1978 final rule, current Part 58, the 1998 OECD PDF of the 1997 principles, and the December 2018 CGMP data-integrity guidance for the ALCOA definition only. Dropped the 19 Nov 1976 proposed rule (the issue PDF is 92,918,284 bytes; the final rule's own summary states the findings). Dropped 21 CFR Part 11: § 58.130(e) already states the rule for computer entries. Dropped a Malaysia NPRA copy of the OECD PDF once the OECD host saved. The versions JSON is page 1 of 15 and does not contain Part 58; it is not a text of the rule.

Config check, read-only: `rg` over `~/gitClones/dotclaude/config/rules`, `config/hooks`, `config/skills` (`SKILL.md`), and `~/.claude/CLAUDE.md`. `jq` keys of `~/.claude/settings.json`. No values copied. `research/CONTRACT.md` hashed in the fetch log.

## Evidence

**Why the rule exists, in the rule's own words.** Docket No. 76N-0400, final rule, 22 Dec 1978 [P: `fr1978-preamble.txt` lines 5–12]. "The action is based on investigatory findings by the agency that some studies submitted in support of the safety of regulated products have not been conducted in accord with acceptable practice, and that accordingly data from such studies have not always been of a quality and integrity to assure product safety" [P: lines 16–24]. Effective date 20 June 1979 [P: line 32]. "The Food and Drug Administration (FDA) is establishing regulations in a new Part 58 (proposed as Part 3e)" [P: lines 42–44]. The issue page at the start of the document is 59986 (PDF page 166). The current part's source line is "43 FR 60013, Dec. 22, 1978, unless otherwise noted" [P: `ecfr-21cfr58-2026-09-30.txt` line 5]. 60013 is the regulatory text inside the same document, not a second rule.

A search of the GLP page extracts for "Bio-Test", "Industrial Bio", and "IBT" returned no hits [P: `rg` on `FR-1978-12-22-glp-pp166-205.txt` and `FR-1978-glp-columns.txt`]. The extracts can split a word across columns, so this is a negative on those files, not a proof the name is absent from every glyph on the page.

**Raw data.** 1978 § 58.3(k): "Raw data" means any laboratory worksheets, records, memoranda, notes, or exact copies thereof, that are the result of original observations and activities of a nonclinical laboratory study and are necessary for the reconstruction and evaluation of the report of that study. An exact transcript, transcribed verbatim, dated, and verified accurate by signature, may be substituted for the original [P: `fr1978-58.3.txt` lines 53–66]. The current paragraph matches, including photographs, computer printouts, magnetic media, and automated instruments [P: line 93]. The section's amendment cite includes later Federal Register pages [P: line 105], and this paragraph's operative sentence is the same.

**Protocol first, and a documented change.** 1978: each study shall have an approved written protocol that clearly indicates the objectives and all methods for the conduct of the study [P: `FR-1978-glp-columns.txt` lines 7712–7715]. Changes "and the reasons therefor shall be documented, signed by the study director, dated, and maintained with the protocol" [P: `fr1978-58.130.txt` lines 21–25]. Current § 58.120(a) keeps the approved written protocol and the objectives and methods, and says the protocol shall contain the listed items "as applicable" [P: line 375]. Current § 58.120(b) keeps the documented, signed, dated change maintained with the protocol; the extract spells "therefore" [P: line 401]. The section cite is 43 FR 60013 as amended at 52 FR 33781 (4 Sep 1987) and 67 FR 9585 (4 Mar 2002) [P: line 403].

**The notebook rule.** 1978 conduct paragraph, which the current codification numbers § 58.130 (one crop's text layer prints the digits as 58.136; the heading and the sentences are the conduct section, and current § 58.130 cites this Federal Register): data generated during the study, except direct computer input, "shall be recorded directly, promptly, and legibly in ink." Entries "dated on the day of entry and signed or initialed." A change "shall be made so as not to obscure the original entry, shall indicate the reason for such change, and shall be dated and signed or identified at the time of the change." Computer-driven systems identify the person at input, and a change to computer entries does not obscure the original, states the reason, is dated, and identifies the person [P: `fr1978-58.130.txt` lines 49–69]. Current § 58.130(e) is that paragraph with "automated" where 1978 says "computer", and "date of entry" where 1978 says "day of entry" [P: line 415]. Amendment cite: 43 FR 60013, 52 FR 33781, 67 FR 9585 [P: line 417].

**Final report.** 1978: corrections or additions "shall be in the form of an amendment by the study director." The amendment "shall clearly identify that part of the final report that is being added to or corrected and the reasons for the correction or addition, and shall be signed and dated by the person responsible" [P: `fr1978-58.185.txt` lines 68–74; `fr1978-58.185c-tail.txt` lines 1–2]. Current § 58.185(c) is that sentence [P: line 457]. The final report includes the signed quality-assurance statement [P: 1978 `fr1978-58.185.txt` lines 63–65; current line 453].

**QA separate from the study.** 1978: for any given study the quality assurance unit "shall be entirely separate from and independent of the personnel engaged in the direction and conduct of that study" [P: `fr1978-58.35.txt` lines 41–45]. Current § 58.35(a) is that sentence [P: line 173]. The unit keeps a master schedule of studies with status [P: 1978 lines 47–55; current line 177] and prepares and signs a statement of inspection dates and findings for the final report [P: current § 58.35(b)(7), line 189]. The definition excludes the study director from the unit [P: current § 58.3(l), line 95; 1978 `FR-1978-glp-columns.txt` lines 6999–7005].

**Study director.** "Single point of study control" is in the 1978 text [P: `fr1978-58.35.txt` line 9] and in current § 58.33 [P: line 155]. That section's cite is 43 FR 60013 and a 23 Mar 1979 correction, 44 FR 17657 [P: line 167]. No 1987 or 2002 cite on § 58.33.

**Archives.** 1978 § 58.190: raw data, documentation, protocols, specimens, and final reports shall be retained; archives for orderly storage and expedient retrieval; an individual responsible; only authorized personnel [P: `fr1978-58.185c-tail.txt` lines 3–8, the opening]. Current § 58.190(a)–(d) is the same structure, with added exceptions for some specimens [P: lines 461–469].

**OECD 1997, the text the contract cites.** Section 2.1.3: "This individual(s) should not be involved in the conduct of the study being assured" [P: line 768]. Section 8.1.1: a written plan should exist prior to initiation of the study, approved by dated signature of the study director [P: lines 1069–1071]. Section 8.1.2.a: amendments to the study plan justified and approved by dated signature and maintained with the study plan [P: lines 1076–1077]. Section 8.3.3–8.3.4: data recorded directly, promptly, accurately, and legibly, signed or initialled and dated; a change in the raw data "should be made so as not to obscure the previous entry", with the reason, dated and signed or initialled [P: lines 1168–1174]. Section 9.1.4: corrections and additions to a final report "should be in the form of amendments", specifying the reason, signed and dated by the study director [P: lines 1204–1206]. The contract's "II.2.1.3" and "II.9.1.4" match sections 2.1.3 and 9.1.4 of this document (the principles are Annex II of the Council decision, which this PDF prints without the "II." prefix). The contract's "II.8.1.2" is section 8.1.2, the study-plan amendment, not the do-not-obscure sentence. That sentence is 8.3.4.

**ALCOA is not this rule.** The December 2018 guidance defines data integrity as completeness, consistency, and accuracy, and says complete, consistent, and accurate data should be "attributable, legible, contemporaneously recorded, original or a true copy, and accurate (ALCOA)" [P: `fda-data-integrity-2018.txt` lines 267–269]. The footnote maps those words to 21 CFR Parts 211 and 212 [P: lines 302–304]. The guidance says it is about drug CGMP [P: lines 119–129]. It is not a section of the 1978 GLP rule.

## Lessons (inference)

Each item applies a [P] claim above to this repo. None of them is a GLP requirement the contract missed.

1. Protocol before the fetch, a fetch log written while the run happens, saved sources, an amendment instead of a silent rewrite, and QA by someone other than the author are the 1978 paragraphs in the verdict. They are already Part A of `research/CONTRACT.md`.
2. The three-month inspection and the retention periods in Part 58 are laboratory operations. They do not map onto a rule loaded every session.
3. The contract's parenthetical "II.8.1.2" points at study-plan amendments. The notebook sentence it sits next to, do not obscure the original, is OECD 8.3.4 and FDA § 58.130(e), which the contract also requires (append-only amendment, fetch log as you go). Noting that is not a proposal to rewrite `CONTRACT.md`.

## Fit with the user's config

`INTEGRATION.md` line 57: this topic was already adopted as the research contract (protocol first, amendments, QA, `RUNS.md`). Those decisions are carried. Decision cells are empty. A row is a GLP requirement checked against the contract. "Already the contract" is skip.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Write the plan before collecting the record. | Approved written protocol before the study, objectives and methods [P: 1978 columns lines 7712–7715; § 58.120(a) line 375; OECD 8.1.1] | `research/CONTRACT.md:26` PROTOCOL.md "Before the first fetch or tool run." Line 99: write `PROTOCOL.md` first. | skip — already the contract | 0 | |
| 2 | A change to the plan is dated, signed, and kept with the plan. | § 58.120(b) [P: `fr1978-58.130.txt` lines 21–25; current line 401]. OECD 8.1.2.a | `research/CONTRACT.md:53–54` a deviation records what was planned, what was done, and why; an amendment records date, what changed, why, and who. | skip — already the contract | 0 | |
| 3 | Keep what is needed to reconstruct the report, including a checked transcript. | § 58.3(k) [P: `fr1978-58.3.txt` lines 53–66; current line 93] | `research/CONTRACT.md:29` a copy of each source a [P] claim rests on, in `sources/` plus INDEX. | skip — already the contract | 0 | |
| 4 | Write the record at the time. A later change does not hide the original: reason, date, who. | § 58.130(e) [P: `fr1978-58.130.txt` lines 49–69; current line 415]. OECD 8.3.4 | `research/CONTRACT.md:28` the fetch log is written "As you go, never reconstructed afterwards." Line 54: do not silently edit; strike, quote, or say which entry supersedes it. | skip — already the contract | 0 | |
| 5 | A correction to the finished report is an amendment: which part, why, signed and dated. | § 58.185(c) [P: `fr1978-58.185.txt` lines 68–74; current line 457]. OECD 9.1.4 | `research/CONTRACT.md:54` an amendment after `Status: review` or `done`, append-only. | skip — already the contract | 0 | |
| 6 | The person who checks the report did not do the study, and signs a statement in the report. | § 58.35(a) [P: `fr1978-58.35.txt` lines 41–45; current line 173]. Signed statement [P: current § 58.35(b)(7), line 189]. OECD 2.1.3 | `research/CONTRACT.md:56–64` QA is added later by a different agent. Line 64: the author never writes that section. | skip — already the contract | 0 | |
| 7 | Keep an index of studies and the status of each. | Master schedule [P: `fr1978-58.35.txt` lines 47–55; current § 58.35(b)(1), line 177] | Not a rule in `config/rules` (the `rg` below). `INTEGRATION.md:57` already adopted this as `RUNS.md`. `CLAUDE.md` says `research/RUNS.md` is a render of each run's `Status:` line. | skip — already adopted, INTEGRATION; a repo index, not a new rule, skill, hook, or setting | 0 | |

Under the table, practices that belong to a regulated lab and not to rules, skills, hooks, or settings: inspecting every three months (in the 1978 text, not in current § 58.35(b)(3)); retention periods tied to an application [P: current § 58.195 is in the XML; not a config file]; permanent ink as a physical medium (the durable part is already row 4); a named study director as a single point of control for a testing facility [P: § 58.33]; ALCOA as a CGMP acronym (the overlap with § 58.130(e) is rows 3 and 4).

No second record rule. `rg -n -i 'protocol|amendment|fetch-log|fetch log|raw data|QA statement|append-only|obscure the original|sources/'` over `~/gitClones/dotclaude/config/rules`, `config/hooks`, and `~/.claude/CLAUDE.md` returned no hits. The same pattern on `config/skills/*/SKILL.md` returned no hits. A follow-up for "research contract" / "log every fetch" hit one line: `dotclaude/config/skills/research/SKILL.md:13` "If the repo has a research contract (e.g. `research/CONTRACT.md`), follow it". That points at the contract. It does not restate a different one. `failure-evidence.md` is a report shape for a failed command ("Failed / Observed / Unknown / Next"), not a rule for research records. `single-source-of-truth.md` says to keep one home for a convention. Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`; the `rg` did not find a record rule in them. `~/.claude/settings.json` keys: `agentPushNotifEnabled`, `autoCompactEnabled`, `autoMemoryEnabled`, `cleanupPeriodDays`, `effortLevel`, `enabledPlugins`, `extraKnownMarketplaces`, `hooks`, `includeCoAuthoredBy`, `inputNeededNotifEnabled`, `permissions`, `statusLine`, `theme`. `sandbox` is not a key. `hooks` has `PostToolUse`, `SessionStart`, `UserPromptSubmit`. No values copied.

## Unverified / caveats

- [U] Which later amendment changed "computer" to "automated" and "day of entry" to "date of entry", and which one removed the three-month inspection. The current sections cite 52 FR 33781 (4 Sep 1987) and 67 FR 9585 (4 Mar 2002) [P: lines 403 and 417]. Those two Federal Register documents were not fetched.
- [U] The 19 Nov 1976 proposed rule (41 FR 51206). Not downloaded. The final rule's summary, quoted above, is the finding this run uses.
- The 1978 crops are a text layer of a three-column page. A few lines in `fr1978-58.130.txt` and `fr1978-58.3.txt` include a stray letter from the adjacent column. Quotes in Evidence are the sentences that remain when those letters are set aside. The conduct section's digits print as 58.136 in `fr1978-58.130.txt` line 27; current § 58.130 cites 43 FR 60013 and the sentences match, so this run treats that crop as § 58.130.
- [P] negative: "Bio-Test", "Industrial Bio", and "IBT" do not occur in the two GLP text extracts. A column split can hide a name.
- The OECD PDF is the 26 Jan 1998 publication of the 1997 revision. It is [P] for that text. It is not the 1978 FDA rule. The contract's "II." prefix is not printed on the section numbers in this PDF.
- The 2018 guidance is CGMP. Using ALCOA as if it were a paragraph of Part 58 would be wrong. This run does not.
- `bin/fetch-url` on `one.oecd.org` returned 403. The principles used here are the OECD.org PDF of the same document number, ENV/MC/CHEM(98)17.
- Planning reads of the contract, the instructions, the old run, `INTEGRATION.md`, and the completed-staff-work example happened before the Written stamp. Their hashes in the fetch log are from log-open, 2026-10-04T22:20:47+03:00.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Fetch the URLs in `sources/INDEX.md` with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`. The 1978 issue is about 89 MB; `bin/fetch-url` stops at 120 seconds, so a longer `curl -fL --max-time 400` is the command that saved it. The Federal Register API search returns count 0.
3. `pdftotext -f 166 -l 166 -x 30 -y 90 -W 175 -H 420 -layout` on `FR-1978-12-22.pdf` for the preamble. For § 58.130(e), `-f 198 -l 198 -x 185 -y 45 -W 210 -H 700`. Confirm the do-not-obscure sentence and "on the day of entry".
4. `bin/totext` deletes `<HEAD>`. To keep section titles, turn `<HEAD>` into text before stripping tags. Confirm current lines for §§ 58.3(k), 58.35(a), 58.120, 58.130(e), 58.185(c).
5. Re-read `research/CONTRACT.md` Part A and `rg` the rules, skills, and hooks as in Method. Same result means: (a) protocol-first, reconstructable sources, contemporaneous log, non-obscuring amendment, and independent QA are in both the 1978 rule and current Part 58, and already in the contract; (b) the three-month inspection sentence is not in the current extract; (c) zero `adopt` rows. Wording can differ.

## Deviations

- Planned to copy the 2026-10-03 source files. The directory contains only `INDEX.md`. Fetched again.
- Planned `bin/fetch-url` for the 1978 issue. It failed at 120 seconds (row 8) after receiving most of the file and deleting the partial. Saved with `curl --max-time 400` at 2026-10-04T22:28:06+03:00, finished 2026-10-04T22:30:39+03:00, rc=0.
- The first Federal Register API URL used raw brackets. curl treated them as a range (rc=69, no document). The percent-encoded retry returned count 0.
- Planned the 1976 proposed rule if the 1978 preamble did not state the findings. The preamble does. The 93 MB issue was not downloaded.
- `bin/totext` on the XML-as-HTML removed section headings. The extract was regenerated so headings remain. The XML is the source.
- WebSearch calls were logged together at 2026-10-04T22:22:58+03:00 after they returned.
- `one.oecd.org/.../ENV/MC/CHEM(98)17/en/pdf` returned 403. The OECD.org dam PDF of that document was fetched.
- Header is `Status: review`. Current `research/CONTRACT.md:100` says lint before `Status: review`, and `bin/check-run` rejects `done` unless the header has `Reviewed by:`. The prompt for this run said to set `done` after a passing lint. The passing status under the contract as it reads now is `review`.

## Amendments

None.

## Relation to earlier runs

Extends `../../2026-10-03-hidden-gems/2026-10-03-glp-lab-notebooks/`. That run's verdict said this repo had no protocol-before-results step, no amendment discipline, and no independent review. `INTEGRATION.md` line 57 records those as adopted in `research/CONTRACT.md`. This run checks that contract against the 1978 text and Part 58 as of 30 Sep 2026, and does not propose the contract again. The 2026-10-03 sources were not on disk, so the quotes here are from new official copies. Agrees that the reconstructability rules are the part that fits. Adds: the codified source line is 43 FR 60013 inside a document that starts at 43 FR 59986; the OECD principles were fetched and the contract's II.2.1.3 and II.9.1.4 match them, while II.8.1.2 is the study-plan amendment and the do-not-obscure sentence is 8.3.4; the 1978 three-month inspection is not in the current § 58.35(b)(3). Adopt rows: 0.
