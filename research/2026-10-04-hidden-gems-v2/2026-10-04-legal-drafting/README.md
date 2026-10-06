# Legal drafting and precision (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md):

Legal drafting. How contracts and statutes achieve precision (defined terms, rules of construction). Relevant because prompts and specs are also documents meant to be read without ambiguity. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Verdict

**The drafting habits that have lasted are already in the config, or were already marked skip. New `adopt` rows: 0.** Confidence: **medium**.

What has stayed, in primary text, is a small set. Use one word for one thing, and treat a different word as a different thing (EU Joint Practical Guide 2015, guideline 6, first edition 2000 [P]; House manual 1995 and 2022 [P]; PLAIN 2011 [P]; UK OPC March 2024, 4.1.7 [P]). "Means" closes a definition; "includes" does not (House 1995 and 2022 [P]; UK 4.1.1 [P]). Do not hide an operative rule inside a definition (EU Guideline 14 [P]; UK 4.1.8 [P]). Do not give a common word an uncommon meaning (PLAIN, quoting Dickerson and Cohen [P for the guidelines, S for the books]; EU 14.1 [P]; UK 4.1.3–4.1.4 [P]). When two provisions meet, say what the second one does (UK 11.1.32 [P]; Australia OPC manual ¶70 [P]; FAR 52.215-8, clause dated Oct 1997 and still the acquisition.gov text [P]). Canons of construction are defaults a reader may use, and they come in contested pairs (CRS R45153, saved page updated 10 March 2023 [P]). Drafters write the relationship instead of leaving it to a canon.

The duty-word did not stay fixed. UK OPC avoids legislative "shall" [P: 1.2.9]. The Australian manual says "must" / "must not" [P: ¶83]. PLAIN maps must, must not, may, and should [P]. EU English binding acts use "shall" [P: 2.3.2]. The House manual in 1995 and again in 2022 says use "shall" rather than "must" [P]. What lasted is consistency inside one office, not a shared legend.

Why medium: those comparisons rest on the saved manuals, the 2022 House edition fetched this run, FAR, and the CRS page. Applying them to this config is inference. Assumption: a single-user Claude Code setup whose standing instructions are the six rule files, the skills, and `~/.claude/CLAUDE.md`. `INTEGRATION.md` cluster 2 already skipped a precedence line (2.1), an RFC 2119 legend (2.2), a fresh scope line (2.4), and a second home for rules (2.5). This run does not reopen those. What would change the verdict: a real pair of synonyms in the rules for one concept (row 5 becomes adopt), or a decision to reverse 2.1 or 2.2.

## Method

PROTOCOL.md written 2026-10-04T22:09:01+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the eight 2026-10-03 files and logged sha256. Fetched the URLs the old index did not have. Byte-identical re-downloads were discarded. The December 2022 House manual was kept: it is the successor on the points the 1995 manual is cited for. `bin/totext` on each kept PDF and HTML file.

**Selection.** Kept UK OPC March 2024, the Australian manual (1993 text, file stamp 19 Dec 2013), the EU guide (2015; preface says first edition 2000), House 1995 and House 2022, PLAIN March 2011 rev. 1 May 2011 (the 2016 PDFMaker file), CRS R45153 as saved, Adams chapter 3 excerpt, and FAR 52.215-8. Scalia & Garner, Dickerson, and Llewellyn were not fetched as books. Adams is one author's system (he says he devised the categories [P: 3.6]), so it is not treated as decades of office practice.

Config check, read-only, hashed in the fetch log: the six files in `dotclaude/config/rules/`, `domain-modeling` (SKILL.md and GLOSSARY-FORMAT.md), `py-rules`, `shell-rules`, `ts-rules`, `writing-amazing-skills`, both hook scripts, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no secret values copied).

## Evidence

**One word, one thing.** EU guideline 6: the same terms express the same concepts, and identical terms are not used for different concepts [P: `EU-Joint-Practical-Guide.txt` lines 658–683]. The preface dates the first edition to 2000 and this text to the second edition, 2015 [P: lines 43–48, 73–79]. UK: "Using the same label to denote different things in the same Bill may be confusing" [P: `UK-OPC-Drafting-Guidance-2024.txt` line 1957]. House 1995: use the same word over and over; do not use the same word in two ways unless you warn the reader [P: `HOLC-manual-drafting-style-1995.txt` lines 517–528]. House 2022 repeats both sentences [P: `ManualDraftStyle_2022.txt` lines 289–296]. PLAIN: do not swap "senior citizens" for "the elderly" [P: `FederalPLGuidelines-2011.txt` lines 1506–1519]. CRS states the reader-side presumption that identical words in one statute have the same meaning, and that a material variation suggests a different meaning [P: `CRS-R45153-statutory-interpretation.txt` line 448; the books it cites are S].

**"Means" and "includes".** UK 4.1.1: "means" replaces the ordinary meaning; "includes" / "does not include" adapts it [P: lines 1921–1928]. House 1995 and 2022: "means" for a complete meaning; "includes" to make clear that a term covers a specific matter; ", but is not limited to," after "includes" is redundant [P: 1995 lines 2572–2582; 2022 lines 2078–2087]. CRS lists a presumption that "including" is illustrative, not exhaustive [P: line 450; the case it quotes is S].

**No rule inside a definition, and no uncommon meaning for a common word.** EU Guideline 14: definitions shall not contain autonomous normative provisions, because the reader will miss a rule that is not with the other rules [P: lines 1460–1507]. A definition must not be contrary to the ordinary meaning [P: lines 1473–1474]. UK 4.1.8: avoid using a definition to make operative provision, with the "information notice" example of a duty buried in the definition [P: lines 1966–1977]. UK 4.1.3–4.1.4: the natural meaning influences the reading; do not use a misleading label such as "child" for a young person in care [P: lines 1940–1945]. PLAIN: "We have ONE rule for dealing with definitions: use them rarely", and "Never define a word to mean something other than its commonly accepted meaning", quoting Dickerson and Cohen [P: lines 1377–1404; the two books are S].

**Where the definition sits is not shared.** EU wants terms defined together in a single article at the beginning [P: Guideline 14, lines 1460–1464]. House 2022: definitions should not come before the main message unless there is a strong reason [P: §326(c), lines 894–895]. UK: no hard rule; a key definition often goes up front, a clarificatory one at the end, and an index points at definitions that live elsewhere [P: 4.1.19–4.1.22, lines 2024–2037].

**Say what the other provision does.** UK 11.1.32: "Subject to" is not a precise description of a relationship; say that the other section sets out conditions, states a different rule, or that this section does not apply [P: lines 4619–4628]. 11.1.35: avoid "subject to what follows" unless it is obvious which provisions are meant [P: lines 4638–4642]. Australia ¶70: replace "notwithstanding anything to the contrary contained in this Act" with "despite anything else in this Act" or "despite the XYZ Act" [P: `AU-OPC-Plain-English-Manual.txt` lines 745–749]. FAR 52.215-8 states an order, with a carve-out inside item (a): the Schedule excluding the specifications, then representations and other instructions, contract clauses, other documents, and the specifications last [P: `FAR-52.215-8.txt` lines 20–26]. The clause date on that page is Oct 1997; the page header is FAC 2026-01, effective 03/13/2026 [P: lines 5–6, 20].

**Canons are a reader's fallback.** CRS: canons "are not 'rules' in the sense that they must invariably be applied"; a judge may decline one; two canons may point different ways [P: lines 284–285]. Llewellyn (1950) is described there as arguing that for every canon there is an opposing canon; CRS also reports the reply that many pairs are a rule plus an exception [P: line 324; Llewellyn's article is S]. The appendix, which CRS says draws on Scalia & Garner and on Eskridge et al. and notes that those lists disagree [P: lines 402–403]: ejusdem generis limits a general term after a list to similar matters [P: line 416]; expressio unius treats expression as exclusion, strongest for an associated group [P: line 418]; where two laws conflict, the specific governs the general [P: line 422]. Those three are [P] for CRS's wording and [S] for the books.

**The duty-word splits.** UK 1.2.9: office policy is to avoid legislative "shall", with an exception when inserting text into an Act that already uses it [P: lines 606–608]. The introduction says everything in the guidance yields to drafts that are accurate and effective [P: lines 28–31]. Australia ¶83: "shall" can be an imperative or a statement about the future, and in common usage it is not understood as an obligation; say "must" or "must not" [P: lines 868–872]. The same file's Note 2 says OPC does not follow every practice in the manual, and a later Drafting Direction prevails [P: lines 7–10]. PLAIN: "must" for an obligation, "must not" for a prohibition, "may" for discretion, "should" for a recommendation; "shall" can be an obligation or a prediction [P: lines 883–901]. EU 2.3.2: in enacting terms of binding acts, English generally uses "shall"; avoid the future tense [P: lines 334–337]. House 1995: for directing that action be taken, use "shall" rather than "must" [P: lines 2530–2531]. House 2022 repeats that [P: lines 2041–2048]. The 2022 introduction says the first manual was February 1989, the 1995 edition added footnotes, and this December 2022 text is the third update [P: lines 41–51, 152–176].

**Adams.** Chapter 3 of MSCD 5th ed., the five-page excerpt: choose the category before the verb, and subject every "shall" to the "has a duty" test [P: `MSCD5-Quick-Reference-for-the-Categories-of-Contract-Language.txt` lines 26–31]. He writes that the categories were devised by him [P: lines 35–37]. Section 3.92 is named and is not in the excerpt.

**Severability.** House 1995 §328 and House 2022 §328: a severability clause is unnecessary unless it says in detail which related provisions fall and which do not [P: 2022 lines 1011–1021; 1995 lines 1499–1535 in the extract]. That is a drafting choice for statutes.

## Lessons (inference)

Each one applies a [P] claim above to this config. None of these is a drafting-office rule.

1. A global glossary of agent words would repeat `domain-modeling`, which already picks one word, lists the others under `_Avoid_`, and says a definition states what the thing is and is not a spec (EU Guideline 14 and UK 4.1.8 are the office versions of that split).
2. A shared MUST/SHALL legend would pick a side the offices have not picked. UK, Australia, and PLAIN moved away from "shall"; the House manual still rejects "must" in 2022. Consistency inside a file is the part that lasted.
3. Canons are a bad tie-break for a rule file. CRS says they need not be applied and that they come in pairs (line 284, line 324). The part that fits is already how the short rules are written: the exception is named in the sentence that has it.

## Fit with the user's config

`INTEGRATION.md` cluster 2 is carried: precedence line skip (2.1), RFC 2119 legend skip (2.2), scope skip (2.4), one home per rule skip (2.5) because `single-source-of-truth` exists. Decision cells are empty.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Do not add a precedence line ("user > project CLAUDE.md > global rules > skills"). | FAR states an order inside the contract, with a carve-out in item (a) [P: `FAR-52.215-8.txt` lines 21–26]. UK tells the drafter to say what the other provision does, not to write "subject to" [P: 11.1.32]. | Not present. The `rg` for precedence, override, wins, and conflict over `config/rules` and `~/.claude/CLAUDE.md` is in the fetch log: no precedence line. `information-report.md:3` is telegraphic and governs chat replies. `jq` shows `enabledPlugins["learning-output-style@claude-plugins-official"]` is true. | skip — INTEGRATION 2.1. The line stays skipped. The plugin is still enabled; this run does not reopen that conflict. | 0 | |
| 2 | Do not add an RFC 2119 legend (MUST / SHOULD / MAY). | The duty-word is not shared. UK avoids "shall" [P: 1.2.9]. Australia manual: "must" [P: ¶83]. PLAIN: must, must not, may, should [P: lines 896–901]. EU English binding acts use "shall" [P: 2.3.2]. House 2022: "shall" rather than "must" [P: lines 2044–2045]. | No capital MUST. `rg -c '\bMUST\b'` is 0 on the six rules, `~/.claude/CLAUDE.md`, `py-rules`, `shell-rules`, and `ts-rules`. The strong word is "Never" (`engineering-discipline.md:89`; five times in `shell-rules`). | skip — INTEGRATION 2.2 | 0 | |
| 3 | Do not add a fresh "scope each rule" line. | UK: say which provisions a definition applies to, and do not write "unless the context otherwise requires" [P: 4.1.16–4.1.18]. | `information-report.md:3` "Governs chat replies — NOT code, commit messages, or artifacts". Language rules live in `py-rules`, `shell-rules`, and `ts-rules`, under task skills. | skip — INTEGRATION 2.4 | 0 | |
| 4 | One home per rule. Change the base text. Do not add a later file that partly cancels it. | EU prefers a textual amendment. A side provision leaves the old text standing while the new text deactivates some of it [P: 18.15.1, lines 2350–2356]. | `single-source-of-truth.md:3` "locate its single authoritative home and change only there." | skip — INTEGRATION 2.5 | 0 | |
| 5 | One word for one thing. A definition says what the thing is and holds no rule. Do not redefine a common word. | EU 6.2 and Guideline 14 [P]. House same-word rule, 1995 and 2022 [P]. UK 4.1.1, 4.1.7, 4.1.8 [P]. PLAIN: same term; never an uncommon meaning for a common word [P: lines 1386–1388, 1509–1513]. | `domain-modeling/GLOSSARY-FORMAT.md:27–29`: pick one word, list the others under `_Avoid_`; "Define what it IS, not what it does"; general programming words do not belong. `domain-modeling/SKILL.md:64`: a glossary "is a glossary and nothing else." | skip — this is already the glossary format. A second copy in a global rule would be another home (row 4). | 0 | |
| 6 | When two lines meet, name the exception. Do not write "subject to the other rules", and do not leave the tie-break to a canon. | UK 11.1.32 [P]. Australia ¶70 [P]. CRS: canons need not be applied, and they are paired with opposites [P: lines 284, 324]. | Not present as a problem. The `rg` for "subject to", notwithstanding, and despite over the rules and `~/.claude/CLAUDE.md` is in the fetch log: no hits. The scope exception that exists is written out (`information-report.md:3`). | skip — nothing to add. A standing precedence line, which would be the canon's replacement, is row 1. | 0 | |

Under the table, practices aimed at other audiences: Adams's category-of-language chart (one author's system in a five-page excerpt, not a shared office rule); severability clauses (House 1995 and 2022 say a general clause is usually unnecessary, and that is a statute problem); a single definitions article at the front of every text (EU) versus after the main message (House) — the offices do not agree, and this config's glossaries are per project; plain-language programs for public agency documents (PLAIN's audience). Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`; `rg` found no drafting rule in them. `~/.claude/settings.json` has no `sandbox` key.

`writing-amazing-skills/SKILL.md:27–29` says a rule with no transcript "legislates for a problem you do not have". Using that sentence to leave rows 5 and 6 as skip is inference from the user's own skill-authoring file.

## Unverified / caveats

- [S] Scalia & Garner *Reading Law*, Eskridge et al., and Llewellyn, "Remarks on the Theory of Appellate Decision and the Rules or Canons about How Statutes Are to Be Construed", 3 Vand. L. Rev. 395 (1950): seen only as CRS describes them. The books were not fetched.
- [S] Dickerson, *Fundamentals of Legal Drafting* (1986), and Cohen, *Reason and Law* (1950): seen only as PLAIN quotes them.
- [S] Garner's position in his own dictionary: PLAIN cites *A Dictionary of Modern Legal Usage*, 2nd ed., pp. 939–942 [P: `FederalPLGuidelines-2011.txt` lines 938–939]. The dictionary was not read.
- [U] Whether the Australian office still drafts to ¶83. The file OPC hosts is the 1993 manual, and Note 2 says some of its practices are not followed and that later Drafting Directions prevail. Those directions were not fetched.
- [U] Whether the saved CRS HTML still matches congress.gov. Re-fetch returned 403. The page's own text says Updated March 10, 2023, Version 6.
- The UK PDF in `sources/` is not byte-identical to the gov.uk asset (sha256 `d12c42cd…` vs `5e195e3b…`). The `bin/totext` extracts are identical, so the line cites hold for both. The gov.uk file was discarded after that check.
- PLAIN cites are from the 25 Oct 2016 PDFMaker file. plainlanguage.gov's PDF URL returned HTML. The FDA and digitalgovernmenthub files are a 20 May 2011 Word export of the same title and revision line; their extract is not byte-identical to the 2016 extract (list markers). A later official edition was not saved.
- Adams: direct URL 403; the Wayback bytes match the copy. Only the chapter 3 opening and the chart were read. 3.92 was not.
- The 1995 House manual's confirmed URL is the LLSDC copy, not an official House URL. The 2022 manual was downloaded from legcounsel.house.gov.
- EUR-Lex `KB0213228ENN.pdf` returned an empty body. The copy matches the Wayback file of `EN-legislative-drafting-guide.pdf`, and the title page in the extract is the 2015 Joint Practical Guide.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the eight files named in `fetch-log.md` from `research/2026-10-03-hidden-gems/2026-10-03-legal-drafting/sources/`, or fetch the URLs in `sources/INDEX.md` with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`. For Adams, a 403 means the Wayback copy is the expected result. For CRS, a 403 means the 2026-10-03 HTML is the expected result. For PLAIN, plainlanguage.gov returning HTML is the expected failure; the FDA URL is the May 2011 export, not the 2016 file this README cites.
3. `bin/totext` on the PDFs and the two HTML files. Confirm: UK 1.2.9, 4.1.1, 4.1.8, 11.1.32; EU 2.3.2, 6.2, Guideline 14, 18.15.1; House 2022 lines on "shall" rather than "must", means/includes, and §328; PLAIN's must/must not/may/should list; FAR 52.215-8 (a)–(e); CRS lines 284, 324, 416, 418, 422.
4. Re-read `single-source-of-truth.md`, `information-report.md`, and `domain-modeling/GLOSSARY-FORMAT.md`. Same result means: (a) one word / no rule inside a definition is already the glossary format; (b) the duty-word is not shared across the UK, Australia, PLAIN, EU, and House texts, so no RFC 2119 legend; (c) zero new `adopt` rows, with INTEGRATION 2.1, 2.2, 2.4, and 2.5 left as skip. Wording can differ.

## Deviations

- Planned a Parliament-library URL for the UK guidance. Done: the gov.uk asset. Extracts match the copied PDF; the PDF bytes do not. The deposit URL was not used.
- Planned `KB0213228ENN.pdf` as the EU file. Direct and browser-ua returned an empty body. Wayback of `EN-legislative-drafting-guide.pdf` matched the copied PDF.
- plainlanguage.gov's PDF URL returned HTML. The FDA and digitalgovernmenthub copies match each other and do not match the 2016 file that was cited. The 2016 file was kept.
- Adams returned 403; Wayback matched the copy.
- CRS returned 403, including Wayback. The copied HTML was kept.
- The Australian publications HTML page was not saved. The PDF's own Note 1 is the 1993 date used here.
- WebSearch return times were not stamped per call. The first six returned before the 2026-10-04T22:10:08+03:00 fetch. The seventh was issued in the same turn as the 2026-10-04T22:11:36+03:00 `totext`.

## Amendments

None.

## Relation to earlier runs

Corrects `../../2026-10-03-hidden-gems/2026-10-03-legal-drafting/` on what to do with the findings, and checks the House text against the December 2022 manual that run did not read. Agrees on means versus includes, no operative rule inside a definition, one word for one thing, "subject to" as a vague pointer, and the split between offices that dropped "shall" and offices that kept it. The 2022 manual still says "shall" rather than "must", so that split is not a 1995 leftover. That run's lessons 1 and 6 (an RFC 2119 legend, a precedence list at the top) are skip, carried from `INTEGRATION.md` 2.2 and 2.1. Lessons 9 and 12 are skip, carried from 2.5 and 2.4, because `single-source-of-truth.md` and the scoped rule files are already there. The glossary half of lessons 3–5 is already `domain-modeling`, which that run did not check. Where that run listed 13 lessons and no config decision, this run has zero new `adopt` rows.
