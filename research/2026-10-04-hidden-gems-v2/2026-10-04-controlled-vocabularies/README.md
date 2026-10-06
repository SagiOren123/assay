# Controlled vocabularies and the config (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): library science and controlled vocabularies — thesauri (ISO 25964), faceted classification, and the Dewey and LCSH subject systems — for tagging, retrieval, and naming in agent memory, RAG, and the Obsidian vault. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Verdict

**The practices that belong in a rules or skills file are already there. New `adopt` rows: 0.** Confidence: **medium**.

What has stayed, in the texts this run saved: one preferred term for a concept, with the other words for that concept kept as entry terms (Z39.19-2005 (R2010) §8.2 [P]; the previous edition already had the notion, then called a descriptor [P: `niso-z39.19-2005r2010.txt` lines 1091–1092]; SKOS, 18 August 2009, one `prefLabel` per language [P: S14]); a term added on literary, user, or organizational warrant [P: Z39.19 §5.3.5]; hierarchy kept as its own relation, with expansion as a separate switch (SKOS `broader` is not transitive, `broaderTransitive` is the expansion property [P]; PubMed includes narrower MeSH terms and turns that off with `[mh:noexp]` [P]; Cranfield II, 1966, found single terms ahead of hierarchical grouping [P]); five fundamental categories — Time, Space, Energy, Matter, Personality, abbreviated PMEST — in Ranganathan's *Prolegomena*, 3rd ed. 1967, with the claim that five had worked for the last twenty years [P, OCR]; LCSH maintained since 1898, with proposals reviewed and an approved list published, 47th edition data April 2026 [P]. ISO 25964-1:2011 replaced ISO 2788:1986, was confirmed in 2022, and is now marked to be revised; the full text is CHF 227 and was not read [P: the catalogue page].

The config already picks one term and lists the rejected words under `_Avoid_`, and it creates a glossary term when one has been resolved. Nothing in rules, skills, hooks, or settings expands a query by hierarchy. Vault tags, facet folders, and note IDs stay under the table: `INTEGRATION.md` left controlled-vocabularies lessons 5–7 for a separate review, and no live config file would change for them.

Why medium: the equivalence rules are in Z39.19 and SKOS, both saved; the ISO body is not. The Furnas article PDF was not obtained. The two Cranfield pages do not state collection size. The Dewey page is OCLC's own sentence. The PMEST quote is OCR of two pages of a scan. Assumption: the setup in view is this single-user Claude Code config, which is what the files show. What would change the verdict: a retrieval step that expands by hierarchy with no off switch (that becomes a test), or a glossary that stores two preferred names for one concept (row 1 becomes an edit).

## Method

PROTOCOL.md written 2026-10-04T22:20:21+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 sources and logged sha256. `bin/totext` on the HTML and on the Z39.19 and Golder PDFs. ISO 25964-1 has no free official PDF: the saved catalogue is CHF 227. The readable thesaurus text is Z39.19. Ranganathan's 1967 *Prolegomena* is on the University of Arizona repository with permission stated from the Sarada Ranganathan Endowment; part R was fetched and pages 7–8 were OCR'd, because the PDF text layer is the dLIST cover. The Furnas PDF returned HTTP 403; the Wayback file is the ACM landing page.

**Selection.** Kept Z39.19, the ISO catalogue, SKOS Reference, MeSH and the PubMed user guide, Cranfield II pages 252 and 254, LCSH and the OCLC Dewey page, the 1967 *Prolegomena* part R, Golder and Huberman, and Vander Wal's coinage page. The ISKO Colon Classification article is [S] for dates the 1967 pages do not give. The SKOS Primer was copied and not quoted. DCMI Terms and Shirky were not fetched.

Config check, read-only, hashed in the fetch log: `domain-modeling` (`SKILL.md` and `GLOSSARY-FORMAT.md`), `codebase-design/SKILL.md`, `save-session/SKILL.md`, `writing-amazing-skills/SKILL.md`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no values copied).

## Evidence

**One preferred term, and a way in from the other words.** Z39.19, fourth edition 2005, reaffirmed 2010, says a controlled vocabulary ensures that "each concept is represented by a single preferred term" and lists the other synonyms and variants as non-preferred terms with USE references [P: lines 1403–1405]. Section 8.2: when two or more terms express the same concept, one is selected; USE leads from the entry term to it, and UF is the reciprocal [P: lines 2982–2992]. The glossary note says that in the previous edition a preferred term was called a descriptor [P: lines 1091–1092]. The foreword dates the line of the standard to 1974, a 1980 edition, a 1993 edition, and this 2005 text, and says the consensus body reaffirmed it on 1 February 2010 [P: lines 353–360, 404–405]. The title page says reaffirmed 13 May 2010 [P: line 32]. A homograph is split with a parenthetical qualifier, the example being "Mercury (metal)" [P: lines 1095–1099].

SKOS, W3C Recommendation 18 August 2009, is a data model for thesauri, classification schemes, subject headings, and taxonomies [P: `skos-reference.txt` lines 5, 621–623]. One of the labels in a language is the preferred label and the others are alternative labels [P: lines 642–646]. Integrity condition S14: no more than one `prefLabel` per language tag [P: lines 1603–1605]. Concepts are identified by URIs [P: lines 634–638]. The bibliography names ISO 2788:1986 [P: lines 3304–3308]; this run did not read ISO 2788.

**ISO 25964-1:2011 is the current international number, and its body was not read.** The catalogue says it was last reviewed and confirmed in 2022, stage 90.92 (to be revised) as of 2023-02-27, and expected to be replaced within the coming months [P: `53657.txt` lines 29–32, 82, 246–248]. It replaces withdrawn ISO 2788:1986 and ISO 5964:1985 [P: lines 106–110]. Price CHF 227 for the PDF [P: lines 44–51]. The abstract says the standard recommends development and maintenance of thesauri for information retrieval, including knowledge bases, and gives a data model for import and export [P: lines 63–65]. `fetch-url` skipped a re-download because the copied catalogue was already there. No free official PDF was found.

**Warrant.** Terms are chosen from the language of the documents (literary warrant), the language of users (user warrant), and the needs of the organization (organizational warrant) [P: Z39.19 §5.3.5, lines 1522–1537].

**Hierarchy is a relation. Expansion is a separate switch.** `skos:broader` and `skos:narrower` are not declared transitive; they assert a direct link. `skos:broaderTransitive` is provided "to improve search recall through query expansion" and is not used to make the assertions [P: lines 2033–2059]. `skos:exactMatch` is transitive. `skos:closeMatch` is for concepts similar enough to use interchangeably in some retrieval applications, and it is not transitive, "to avoid the possibility of compound errors" when mappings are combined across more than two schemes [P: lines 2699–2709].

PubMed's Automatic Term Mapping matches an untagged query against the Subject translation table, then Journals, then Authors, then Investigators, and stops at the first hit [P: `help.txt` lines 4703–4711]. The subject table includes British and American spellings, singular and plural, synonyms, drug brand names mapped to generic names, MeSH terms, and MeSH entry terms ("See-Reference mappings") [P: lines 4721–4736]. "MeSH terms in PubMed automatically include the more specific MeSH terms in a search." `[mh:noexp]` turns that off [P: lines 4025–4027]. The diagnosis clinical-query filters mix free text with `[MeSH:noexp]`: sensitive/broad 98%/74%, specific/narrow 64%/98% [P: lines 5008–5020].

Cranfield II, December 1966: "the single term index languages are superior to any other type" [P: `cranfield2-08_252.txt` lines 62–64]. Normalised recall runs from 65.82% to 44.64% across 33 index languages plus 14 SMART options [P: `cranfield2-08_254.txt` lines 20–22]. From a natural-language base of 65.00%, synonyms and word forms show a slight improvement, and "an enlargement of the classes by quasi-synonyms and hierarchical grouping detracts" [P: lines 33–37]. The best controlled-term language, basic terms only, is 61.76%; as narrower, broader, and related terms are brought in, the low is 59.17% [P: lines 39–44]. These two pages do not state the collection size or the number of queries.

**MeSH is a maintained label space, including after indexing was automated.** Sixteen categories, up to thirteen levels, a descriptor may sit in more than one tree, and the indexer should use the most specific descriptor available [P: `intro_trees.txt` line 23]. Tree numbers "have no intrinsic significance" and "are subject to change" when descriptors are added or the hierarchy is revised [P: line 33]. The saved MeSH pages do not state a separate stable descriptor identifier, and they do not state a count of descriptors. Supplementary records: over 230,000 records, over 505,000 terms, created daily [P: `intro_record_types.txt` line 60]. Indexing was human "for many decades" and moved to the MTIX neural indexer in 2022 [P: `intro_indexing.txt` line 23]. The figure alt text gives overall F1 of 58% for the older MTIA and 74% for MTIX, on about 40,000 citations from 2017–2022 [P: `ma24_mtix.html` lines 248–253]. About one-third of automatically indexed articles also receive human curation [P: `ma24_mtix.txt` line 49].

**Facets, Dewey, LCSH.** Ranganathan, *Prolegomena to Library Classification*, 3rd edition, 1967, Asia Publishing House, copyright the Sarada Ranganathan Endowment [P: `ProlegomenaC.txt` lines 18–21; permission stated on `106370.html`]. Chapter RB: "There are five and only five fundamental categories — viz, Time, Space, Energy, Matter, and Personality." The set "is, for brevity, denoted by the tnitionym PMEST" (OCR; the word is the acronym) [P: `ProlegomenaR.txt` lines 44–52]. The preceding section says working with five fundamental ideas "has produced satisfactory results during the last twenty years" [P: lines 15–16]. The ISKO encyclopedia, a secondary article, dates Colon Classification's publication to 1933–1987 and the naming of PMEST to the 1952 fourth edition [S: `colon_classification.txt` lines 66, 86]. Those two dates are not in the pages OCR'd here.

LCSH "has been actively maintained since 1898." Proposals are reviewed at staff meetings and an approved list is published. The Library calls it "perhaps the most widely adopted subject indexing language in the world" [P: `subject.txt` line 39]. The 47th edition's data were selected in April 2026 [P: `freelcsh.txt` line 44]. The same LC page records a 2016 comment period on replacing the heading "Illegal aliens," extended to 20 August 2016 [P: `subject.txt` line 37]. OCLC's Dewey page says "the world's most widely used library classification system" [P: `dewey.txt` line 15]. That is the vendor's sentence. A Dewey schedule was not fetched, so the decimal mechanics are not re-stated here.

**Tagging at crowd scale.** Vander Wal, 24 July 2004: "the user-created bottom-up categorical structure development with an emergent thesaurus" [P: `folksonomy.txt` lines 19–21]. Golder and Huberman, on Delicious: "usually after the first 100 or so bookmarks, each tag's frequency is a nearly fixed proportion of the total frequency of all tags used" [P: `golder-huberman-2005.txt` lines 287–289]. They separate self-reference tags (`mystuff`) and task-organizing tags (`toread`, `jobsearch`) from tags that describe the resource [P: lines 264–271].

## Lessons (inference)

Each one applies a [P] claim above to this config. None of these is a clause of the standards.

1. A project glossary that picks one word and writes the rejected words under `_Avoid_` is the preferred-term rule (Z39.19 §8.2, SKOS S14). `domain-modeling` and `codebase-design` already do that.
2. Creating the glossary file when the first term is resolved, and only for a term specific to that context, is the warrant gate (Z39.19 §5.3.5) at the size of one project. It is already written.
3. Cranfield's result, SKOS's split between `broader` and `broaderTransitive`, and PubMed's `[mh:noexp]` are about a retrieval system. This config has no such step, so they do not become a rule.

## Fit with the user's config

`INTEGRATION.md` did not adopt or skip a controlled-vocabulary row. It left lessons 5–7 (vault linking, IDs, and tags) for a separate review. Those are the line under the table. Decision cells are empty.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | One preferred term per concept, and list the other words for it. | Each concept gets a single preferred term; the other synonyms carry USE references [P: Z39.19 lines 1403–1405, §8.2]. One `prefLabel` per language [P: SKOS S14] | `domain-modeling/GLOSSARY-FORMAT.md:27` "pick the best one and list the others under `_Avoid_`." `codebase-design/SKILL.md:12` "Use these terms exactly" and line 14 `_Avoid_: unit, component, service.` | skip — already the glossary format | 0 | |
| 2 | Add a term when use has already called for it (the documents, the user's words, or the organization). | Literary, user, and organizational warrant [P: Z39.19 §5.3.5] | `domain-modeling/SKILL.md:40` "Create files lazily: only when you have something to write." `GLOSSARY-FORMAT.md:29` "Only include terms specific to this project's context." `GLOSSARY-FORMAT.md:58` "create a root `GLOSSARY.md` lazily when the first term is resolved." | skip — lazy create is that gate | 0 | |

Vault tags, facet folders, and note IDs (the 2026-10-03 lessons 5–7) stay out of this table: `INTEGRATION.md` left them for a separate review, and `save-session/SKILL.md:6` only appends `~/gitClones/codex/Claude/Sessions/YYYY-MM-DD.md`. Also not rows, because this config has no retrieval step and no second vocabulary to merge: query expansion and `[mh:noexp]` (Cranfield, SKOS, PubMed); a homograph qualifier such as "Mercury (metal)" [P: Z39.19 lines 1095–1099], with no colliding pair found in the rules; `closeMatch` kept non-transitive [P: SKOS lines 2701–2704]; an LCSH-style editorial board; Dewey shelf order. `rg -n -i 'noexp|prefLabel|altLabel|broaderTransitive|mh:noexp'` over `~/gitClones/dotclaude/config/rules`, `config/skills`, `config/hooks`, and `~/.claude/CLAUDE.md` returned no hits. `writing-amazing-skills/SKILL.md:27–29` says a rule with no transcript "legislates for a problem you do not have."

`~/.claude/CLAUDE.md` has no thesaurus, tag, or glossary wording (same `rg`). `~/.claude/settings.json` keys include `permissions`, `hooks`, `statusLine`, `enabledPlugins`, `autoMemoryEnabled`; `sandbox` is absent (`jq 'has("sandbox")'`). The value of `autoMemoryEnabled` was not read. Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`. None of these hold a vocabulary rule.

## Unverified / caveats

- ISO 25964-1:2011 full text, and ISO 25964-2:2013. The catalogue is [P] for status, price, and the abstract. The equivalence and hierarchy rules are from Z39.19 and SKOS, which name the earlier ISO 2788:1986 and do not quote it. A revision is marked in progress (stage 90.92).
- [U] The Furnas figures. The article PDF was HTTP 403. The saved ACM landing page (`32206.32212.txt` line 15) carries the abstract: probability <0.20, and 80–90 percent failure for one designer's word. PROTOCOL.md said a paywalled paper's figures would not be treated as [P]. They are not used in the verdict. The 2026-10-03 CACM HTML stops before the number [P: `the-vocabulary-problem-in-human-system-communication.txt` line 5].
- [U] Cranfield collection size and query count. Pages 252 and 254 do not state them. The result is one 1966 test. This run did not fetch a later replication.
- [U] A count of MeSH descriptors. It is not on the saved NLM pages. Supplementary-record counts are [P], above.
- [U] A stable MeSH descriptor identifier, as against the tree number. The saved page says tree numbers change. It does not describe another identifier.
- [U] Dewey's decimal structure and any adoption count. The saved page is OCLC's marketing text, including "most widely used."
- [S] Colon Classification's 1933 first publication and the 1952 naming of PMEST, from the ISKO article. The 1967 postulate itself is [P], from the OCR.
- The PMEST lines are tesseract OCR of a scan (PDF pages 7–8). The word printed as "tnitionym" is the acronym. A temporary OCR of part C pages 8–10 was discarded and is not cited.
- The 2016 LCSH comment period is on the saved page. The outcome of the "Illegal aliens" proposal is not.
- Z39.19's 1974, 1980, and 1993 editions were not fetched. The 2005 foreword is the evidence that those editions existed. The previous edition's name for a preferred term ("descriptor") is in the 2005 glossary note.
- `writing-amazing-skills` is the user's own stance about when to add a rule. Using it as a reason to add no explosion rule is inference from that file.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the files named in `fetch-log.md` "Local copies" from `research/2026-10-03-hidden-gems/2026-10-03-controlled-vocabularies/sources/`, or fetch the URLs in `sources/INDEX.md` with `bin/fetch-url -o <run>/sources`. ISO 25964-1 at CHF 227 is the expected paywall. The ACM DOI returning 403, with the abstract on a Wayback landing page, is the expected Furnas result.
3. `bin/totext` on `niso-z39.19-2005r2010.pdf`. For `ProlegomenaR.pdf`, OCR pages 7–8 (the text layer is the dLIST cover). Confirm: Z39.19 lines 1403–1405 and §8.2 and §5.3.5; SKOS S14 and the `broader` / `broaderTransitive` split; Cranfield p. 254 (65.00%, 61.76%, 59.17%); PubMed `[mh:noexp]`; *Prolegomena* chapter RB, five categories, PMEST.
4. Re-read `~/gitClones/dotclaude/config/skills/domain-modeling/GLOSSARY-FORMAT.md` and `codebase-design/SKILL.md`. Same result means: (a) one preferred term plus `_Avoid_` is already the glossary format; (b) glossary files are created lazily; (c) zero new `adopt` rows; (d) vault tag, folder, and ID advice stays under the table. Wording can differ.

## Deviations

- Planned a free official ISO 25964 PDF if one existed. Done: the catalogue (already copied) is CHF 227, `fetch-url` skipped it, and no PDF URL was fetched. Relation rules are from Z39.19 and SKOS.
- Planned to drop the Furnas `<0.20` figure if the paper was paywalled. The PDF was 403. The abstract is on the saved landing page and is recorded under caveats, not in the verdict.
- A first fetch of the *Prolegomena* bitstreams returned 403 inside the sandbox (fetch-log row 7). The retry with network permission saved part C and part R.
- `bin/totext` did not OCR `ProlegomenaR.pdf`, because the cover text clears its threshold. Pages 7–8 were OCR'd with tesseract and saved as `ProlegomenaR.txt`.
- A temporary OCR of part C pages 8–10 was used to see that the scan was classification text, then discarded. No claim rests on it.
- The Arizona API JSON and the cover-only upstream text files were removed after the PDF URLs were in the log (2026-10-04T22:30:09).
- WebSearch call times were logged in one batch after the calls returned, not with a `date` stamp on each call. They returned before 2026-10-04T22:24:14+03:00.
- Cranfield volume 1 and a Dewey schedule were not fetched. Collection size and decimal mechanics stay unverified.

## Amendments

None.

## Relation to earlier runs

Corrects `../../2026-10-03-hidden-gems/2026-10-03-controlled-vocabularies/`. That README attributed equivalence, hierarchy, and association to the ISO 25964-1 abstract; the saved catalogue abstract is the scope and data-model paragraph, and the full standard was not read then or now. The relation rules in this run are quoted from Z39.19-2005 (R2010) and from SKOS (2009). The MeSH descriptor count and the Cranfield collection size, both unmarked or [U] there, are still not in the saved pages and are not repeated. The Furnas `<0.20` sentence is on the ACM landing page saved this run; the article body is still unread. The five-category postulate is quoted from Ranganathan 1967, where that run cited the ISKO article. Agrees with `INTEGRATION.md`: lessons 5–7 are vault linking, IDs, and tags, and they are not adopt rows. This run adds no `adopt` row. The glossary skills already hold the preferred term and the `_Avoid_` list.
