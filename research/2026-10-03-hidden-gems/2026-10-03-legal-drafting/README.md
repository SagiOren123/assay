# Legal drafting precision: lessons for rule files, specs, prompts — 2026-10-04

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

How does legal drafting get precision: definitions and defined terms, "shall" vs "must", canons of construction (ejusdem generis, expressio unius, specific-over-general, later-over-earlier), severability, precedence/conflict ("notwithstanding", order-of-precedence clauses), Adams's categories of contract language, Garner, plain-language drafting? What carries over to rule files with conflicting rules, defined-terms glossaries, precedence between instruction sources, scoped exceptions?

## Method

- Desk research 2026-10-04. Primary docs fetched, saved in [`sources/`](sources/) (PDF + `pdftotext` extract):
  - UK OPC, *Drafting Guidance*, March 2024 (deposited copy, data.parliament.uk DEP2024-0367) → `UK-OPC-Drafting-Guidance-2024.pdf`
  - Australia OPC, *Plain English Manual* (1993; has Drafting Direction status) → `AU-OPC-Plain-English-Manual.pdf`
  - EU, *Joint Practical Guide* (EP/Council/Commission), from EUR-Lex → `EU-Joint-Practical-Guide.pdf`
  - US House Legislative Counsel, *Manual on Drafting Style* HLC 104-1, Nov 1995 (copy hosted by agora-parl.org; legcounsel.house.gov URL 404) → `HOLC-manual-drafting-style-1995.pdf`
  - PLAIN, *Federal Plain Language Guidelines*, March 2011 rev. 1 May 2011 (copy hosted on fai.gov; plainlanguage.gov now redirects to digital.gov landing page) → `FederalPLGuidelines-2011.pdf`
  - CRS R45153, *Statutory Interpretation: Theories, Tools, and Trends*, updated 2023-03-10 (congress.gov) → `CRS-R45153-statutory-interpretation.html`
  - K. Adams, *MSCD* 5th ed., ch. 3 excerpt + quick-reference chart (author-hosted PDF) → `MSCD5-Quick-Reference-for-the-Categories-of-Contract-Language.pdf`
  - FAR 52.215-8 Order of Precedence (acquisition.gov) → `FAR-52.215-8.html`
- Not read: Scalia & Garner *Reading Law* (2012), Garner's *Dictionary of Legal Usage*, Dickerson, Llewellyn 1950 — books/paywalled; seen only via quotes in CRS R45153 or the PLAIN guidelines.
- Markers: **[P]** checked in saved primary doc; **[S]** secondary (quoted by another source, or search snippet); **[U]** from memory, unverified.

## Verdict

Legal drafting gets precision from four habits, not from legalese: (1) **one term = one meaning**, defined once, in one place, with no rules hidden inside definitions; (2) **a closed set of modal verbs, each with one job** ("must" = duty, "may" = discretion, "must not" = prohibition); (3) **explicit conflict resolution in the text itself** (stated precedence lists, "despite X", named exceptions), with interpretive canons only as a fallback when the drafter left a gap; (4) **plain words**, because readers drop special meanings and fall back on ordinary ones. Drafting offices disagree on *which* modal (EU and US House keep "shall"; UK, Australia, US plain-language guidelines use "must"). They agree that whichever word you pick has to be used consistently. For AI rule files: write a glossary, use RFC-2119-style modals, put a precedence list at the top, and name each exception where it applies. Don't rely on the model inventing "specific beats general" on its own.

## Comparison

| Topic | UK OPC 2024 | AU OPC Plain English | EU JPG | US House HLC 1995 | US Fed PL 2011 | Contracts (Adams / FAR) |
|---|---|---|---|---|---|---|
| Duty verb | avoid "shall" (office policy, 1.2.9) [P] | "must"/"must not"; "shall" ambiguous (¶83) [P] | English keeps "shall" in binding acts (2.3.2) [P] | "shall" for directing action; "may not" denies power, "shall not" directs not to act [P] | "must"; "shall" obsolete + imprecise [P] | Adams: "shall" only where subject "has a duty"; "must" when subject isn't a party [P] |
| Definitions | "means" = exhaustive, "includes" = inclusive (4.1.1); no operative rules in definitions (4.1.8) [P] | short distinctive labels; don't overuse (¶58–62) [P] | single article up front; no autonomous normative provisions (G14) [P] | after main message; avoid "unless context requires otherwise" (§326) [P] | "use them rarely"; never redefine common words [P] | — |
| Consistency | — | — | same concept = same term; same term ≠ different concept (6.2) [P] | "use same word over and over"; no word used 2 ways (Title I, (d)(4)–(5)) [P] | same term for same thing; no synonyms [P] | Adams: limited, consistent verb structures [P] |
| Override wording | "subject to" imprecise; say what the relationship is (11.1.32–35) [P] | "despite anything else in this Act" not "notwithstanding anything to the contrary" (¶70) [P] | derogations should be textual amendments, not side provisions (18.15.1) [P] | — | — | FAR: explicit ordered list (52.215-8) [P] |
| Severability | — | — | — | clause usually unnecessary; courts sever anyway (§328) [P] | — | — |

## Body

### 1. Defined terms

- Two kinds: **exhaustive** ("X means…", replaces ordinary meaning) vs **inclusive/exclusive** ("X includes / does not include…", adapts it) — UK OPC 4.1.1 [P].
- Label should hint at meaning; a misleading label ("child means a young person in care") distorts reading — UK OPC 4.1.3 [P]; AU ¶60 "choose distinctive labels" [P].
- **No rules inside definitions.** EU JPG Guideline 14: definitions "shall not contain autonomous normative provisions". Reason: if the rules aren't all in one place, the reader will miss some — 14.4 [P]. UK OPC 4.1.8 agrees [P].
- Location: EU puts all definitions in a single article at the beginning (G14) [P]. US House puts them *after* the main message unless there's a reason (§326(c)) [P]. UK says either; key ones up front, clarificatory ones at the end, and an **index of defined terms** pointing to terms defined elsewhere (4.1.20–22) [P].
- Scope: say which provisions a definition applies to ("In this Part…") — UK 4.1.16 [P]. US House: avoid the blanket "unless the context requires otherwise"; cross-reference the specific different meaning instead (§326(e)) [P].
- Minimalism: PLAIN has "ONE rule… use them rarely" and "Never define a word to mean something other than its commonly accepted meaning". It quotes Dickerson and Cohen: readers "fall back on the common use" [P] (Dickerson/Cohen originals [S]). EU 14.1: a definition "must not be contrary to the ordinary meaning" [P].
- Consistency: EU 6.2 says the same terms express the same concepts and identical terms are never used for different concepts [P]. US House: "Use same word over and over… don't show your pedantry by an ostentatious parade of synonyms" and "do not use the same word in 2 different ways" [P]. PLAIN: don't swap "senior citizens" for "the elderly" [P]. Courts presume identical terms have the same meaning throughout a statute, but the presumption can yield to context (CRS R45153) [P].
- Referential definitions ("has the same meaning as in section 22") import case law and future changes — UK 4.1.10–11 [P]. In effect this is an authority-file pointer.

### 2. "Shall" vs "must"

- Case against "shall": it can state an obligation or predict the future, and ordinary readers don't take it as a duty — AU ¶83 [P]; PLAIN "imprecise… obligation or a prediction" [P]. PLAIN mapping: **must** = obligation, **must not** = prohibition, **may** = discretion, **should** = recommendation [P]. It notes US Courts replacing "shall" with "must" in their Rules of Procedure [P]. That this means the 2007 Civil Rules restyling is [U].
- Still using "shall": EU JPG (English binding acts; avoid the future tense) [P]; US House 1995 (use "shall", not "must" or "authorized and directed") [P]. UK OPC "avoid… legislative 'shall'", with an exception when inserting into an Act that already uses it, so the text stays consistent with itself (1.2.9) [P].
- Adams (contracts) keeps "shall" but restricts it. Every "shall" must pass the "**has a duty**" test (MSCD5 3.5, 3.92). Use "must" when the subject can't take on a duty (not a party, or not a legal person). Use the simple present for policy ("New York law governs this agreement"). "hereby" + present expresses performance [P].
- Garner: from memory, he describes "shall" as having many senses in practice and recommends either "must" or a "shall" disciplined to mean "has a duty to" [U].
- The idea that carries across: **fix the meaning of each modal and apply it everywhere**. RFC 2119 does the same for specs. See [proven-legacy-standards](../../2026-10-03-proven-legacy-standards/README.md).

### 3. Adams's categories of contract language

MSCD5 ch. 3 [P]: agreement, performance, obligation, discretion, prohibition, policy, declaration, intention, recommendation, plus conditions. Each category gets its own verb structure. Method: "Always start by choosing the category"; don't pick the verb first (3.5). Adams presents the categories as the cure for "random and chaotic verb structures" (3.1) [P]. Absence-of-duty and absence-of-prohibition have their own forms ("is not required to", "is not prohibited from") [P]. Rule files rarely have these.

### 4. Canons of construction (fallback when text is silent or conflicting)

All quoted via CRS R45153, which draws on Scalia & Garner *Reading Law* and Eskridge et al. [P for CRS; S for the books]:
- **Ejusdem generis**: a general term after a list of specifics covers only "matters similar to those specified".
- **Expressio unius**: naming one thing implies excluding others. Strongest when the items named are an "associated group or series".
- **General/specific (generalia specialibus non derogant)**: where two provisions conflict, "the specific governs the general". A narrow statute isn't "submerged by a later enacted statute covering a more generalized spectrum".
- **Later over earlier (lex posterior)**: implied repeal applies where two acts are in irreconcilable conflict. "The later act to the extent of the conflict" repeals the earlier one (Posadas). But "repeals by implication are not favored".
- **Harmonious reading**: interpret provisions so they are "compatible, not contradictory". **Irreconcilability**: truly irreconcilable provisions at the same level of generality, adopted simultaneously, both fail.
- **Surplusage**: give effect to every word. **Last antecedent / nearest reasonable referent**: a modifier attaches to the nearest referent.
- Limits: Llewellyn (1950) argued every canon has an opposing canon ("thrusts and parries"), so judges "need a canon for choosing between competing canons". Critics reply that many pairs are a rule plus its exception (CRS) [P for CRS summary; S for Llewellyn].
- Lesson: canons cover gaps after the fact, and they are contested. Drafters don't count on them. Instead they write conflict rules into the text (§5).

### 5. Precedence and conflict, made explicit

- Contracts: FAR 52.215-8 says "Any inconsistency… shall be resolved by giving precedence in the following order: (a) The Schedule (excluding the specifications). (b) Representations and other instructions. (c) Contract clauses. (d) Other documents, exhibits, and attachments. (e) The specifications." [P]. Note the carve-out ("excluding the specifications") built into item (a).
- The drafting manuals resolve their own conflicts the same way. AU Plain English Manual, Note 2: "If another Drafting Direction or Word Note is inconsistent with this Manual, the Drafting Direction or Word Note prevails (see Drafting Direction 2.1.)" [P]. UK OPC intro: everything in the guidance "is subject to the fundamental requirement that drafts must be accurate and effective… there will be departures" [P]. That is one top-level goal that overrides every style rule.
- Override wording: AU replaces "notwithstanding anything to the contrary contained in this Act" with "despite anything else in this Act" / "despite the XYZ Act" (¶70) [P]. UK warns that "subject to" is vague. Say what the other provision actually does ("sets out conditions", "there are exceptions to this rule in section x", "does not apply to [case] (see section x)"). Avoid "subject to what follows" (11.1.32–35) [P].
- Exceptions: EU prefers writing a derogation into the act it modifies. A side provision leaves the old text standing while the new text "deactivates some of the old text's provisions", which hurts transparency (18.13.6, 18.15.1) [P]. Practices from memory: "Notwithstanding Section X" in contracts flags a one-way override but scatters precedence across the document [U]. "For the avoidance of doubt" is widely criticized as a sign of unclear drafting [U].

### 6. Severability

US House §328 [P]: courts sever invalid parts "unless it is evident that the Legislature would not have enacted those provisions… independently" (INS v. Chadha). So a severability clause is "unnecessary unless it provides in detail which related provisions are to fall, and which are not to fall". Office practice is to omit it, though the Court would like one included. Contract severability boilerplate is standard practice [U].

### 7. Plain language

PLAIN 2011 [P]: write for the audience, keep words short, use "must", define rarely, keep terms consistent. UK OPC 1.3.1: "modern, standard English", avoid archaisms, and the office should not be "in the vanguard of linguistic development" [P]. UK 1.3.13 lists vague words to replace ("affect", "provide for", "in relation to", "subject to", "without prejudice") [P]. AU wants every concept to "earn its place" (¶34) [P].

## Top lessons for AI-era work

1. **Fix modals once.** Put an RFC-2119-style legend in CLAUDE.md (MUST / MUST NOT / SHOULD / MAY) and never use "shall", "always try to", or "ideally" for hard rules.
2. **Choose the category before the verb (Adams).** For each rule line, decide whether it is a duty, a prohibition, a permission, a recommendation, or a policy statement. Then use that category's verb.
3. **Glossary = definitions article.** One `GLOSSARY.md` or a definitions block. "Means" for closed definitions, "includes" for open ones. No rules inside definitions (EU G14).
4. **One term, one meaning; no synonyms.** If a skill says "task" and another says "job" for the same thing, the agent will assume they differ. Lint for drift.
5. **Don't redefine common words.** If "test" means "integration test only", call it "integration test". Readers and models fall back on the ordinary meaning.
6. **Put the precedence list at the top.** Example: "Conflicts: user message > project CLAUDE.md > global rules > skill defaults", in FAR 52.215-8 style. Write carve-outs inside the list items.
7. **Declare the meta-rule.** As UK OPC does with "accurate and effective", give one overriding goal that every style rule yields to, so departures are principled.
8. **Write exceptions where they apply, and say what they do.** Use "Rule X does not apply to Y (see Z)" or "despite rule X". Don't write "subject to the other rules".
9. **Edit the base rule; don't stack overrides.** Following the EU preference for textual amendment, fix the original rule rather than adding a later file that partly cancels it.
10. **Don't rely on canons.** An LLM won't reliably apply "specific beats general" or "later beats earlier", and even courts dispute those canons (Llewellyn). State the tie-break explicitly.
11. **Close or open your lists deliberately.** Lists invite expressio unius / ejusdem generis readings. Mark them "only:" or "e.g.:" so the model knows whether the list is exhaustive.
12. **Scope definitions and rules.** "In this skill…" or "For files under `src/`…", following UK 4.1.16. Avoid a blanket "unless context requires otherwise".
13. **Severability by design.** Make each rule stand alone so that one obsolete line doesn't take its neighbours with it. If rules depend on each other, say so.

Related: [expert-systems-lessons](../2026-10-03-expert-systems-lessons/README.md) (rule conflicts, precedence); [controlled-vocabularies](../2026-10-03-controlled-vocabularies/README.md) (defined terms, authority files); [proven-legacy-standards](../../2026-10-03-proven-legacy-standards/README.md) (RFC 2119).

## Unverified / caveats

- [U] Garner's position on "shall" (multiple senses; "must" or disciplined "shall"): from memory. *Garner's Dictionary of Legal Usage* not read.
- [U] That PLAIN's "US Courts… eliminating shall" refers to the 2007 Federal Rules of Civil Procedure restyling.
- [U] Contract "notwithstanding" practice and criticism of "for the avoidance of doubt": from memory. Adams's own blog posts on these were blocked (403).
- [U] Contract severability boilerplate as standard practice.
- [S] Scalia & Garner *Reading Law*, Eskridge et al., Llewellyn 1950, Dickerson 1986, Cohen 1950: seen only via quotes in CRS R45153 or PLAIN 2011.
- Source hosting: the House manual is a 1995 edition from a third-party mirror (agora-parl.org). The official URL returned 404, and a newer HOLC guide exists at legcounsel.house.gov/holc-guide-legislative-drafting (not read). The PLAIN 2011 PDF is a fai.gov copy because plainlanguage.gov has moved to digital.gov. UK OPC 2024 is the copy deposited in the Parliament library, not the gov.uk HTML.
- Adams: only the ch. 3 excerpt/chart (author-hosted) was read, not the full book. Section refs (3.92 etc.) are from that excerpt.
- AU Plain English Manual dates from 1993. Its own note says OPC doesn't follow some of its practices, and later Drafting Directions prevail.
- US House "same word" rule cited as Title I (d)(4)–(5) from text extract; parent section number not confirmed.
