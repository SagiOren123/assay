# Controlled vocabularies, thesauri, faceted classification — lessons for tagging, naming, agent memory, RAG

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Date: 2026-10-04. Sibling: [../2026-10-03-knowledge-management/](../2026-10-03-knowledge-management/).
Markers: **[P]** primary-verified (fetched, text read; copy in `sources/`) · **[S]** secondary/snippet · **[U]** unverified.

## Question

What do library science's controlled-vocabulary tools (ISO 25964 / Z39.19 thesauri, BT/NT/RT/USE, Ranganathan facets, DDC, LCSH, authority control, MeSH, SKOS, Dublin Core) and the folksonomy debate teach about tagging Obsidian notes, keying agent memory, naming code/glossary terms, and query expansion in retrieval? Track record with numbers.

## Method

Fetched standards and owner pages (W3C SKOS Reference + Primer, ISO 25964-1 catalogue page, NISO Z39.19 full PDF, NLM MeSH/indexing/MTIX pages, PubMed User Guide, DCMI Terms, LoC LCSH pages, OCLC Dewey page), original papers (Cranfield II vol. 2 text at NIST; Golder & Huberman 2005 arXiv PDF; Vander Wal's folksonomy origin page; ISKO encyclopedia for Colon Classification). Grepped saved copies for claims. ISO 25964 full text paywalled (CHF 227) — Z39.19 used as free proxy for relation semantics. Shirky "Ontology is overrated" fetch failed; not relied on.

## Verdict

- **Control the *entry* side, not the *index* side.** The strongest single number in the field: Cranfield II (1966) found uncontrolled single-term (natural-language) indexing beat every controlled scheme; adding true synonyms + word forms helped slightly, adding BT/NT/RT grouping *hurt* (normalised recall 65.82% best vs 59.17% worst controlled) [P].
- **But vocabulary mismatch is real and large**: two people pick the same word for the same thing with p < 0.20 [S]. The winning pattern is therefore *many entry terms → one preferred term* (USE/UF, `skos:altLabel` → `skos:prefLabel`, PubMed's Subject Translation Table) [P], with hierarchy available as an *opt-in* expansion, not a default merge.
- **MeSH/PubMed is the canonical success**: ~30k descriptors [S], >230k supplementary records [P], auto-mapping of free text to MeSH + automatic narrower-term explosion with `[mh:noexp]` escape [P]. Indexing went fully automated (neural MTIX) in 2022; MTIX F1 0.74 vs 0.58 rule-based MTIA, ~1/3 of articles still human-curated [P]. Controlled vocab survived the move to ML — as the *label space*, not as manual labour.
- **Folksonomies converge without control**: per-URL tag proportions stabilise after ~100 bookmarks [P] — but suffer polysemy, synonymy, basic-level variation, and personal/task tags (`toread`, `mystuff`) [P]. Fine at crowd scale; a single-user vault never reaches "100 taggers", so drift is uncorrected.
- **For agents/RAG**: keep text searchable as-is (embeddings/BM25 = "single terms"), add a thin SKOS-shaped synonym ring + preferred-label table for entity/concept keys, use hierarchy only for explicit expansion. Don't build a deep taxonomy up front; add terms on **literary/user warrant** [P].

## Comparison

| System | Owner / status | Shape | Key mechanism | Track record (numbers) | Mark |
|---|---|---|---|---|---|
| ISO 25964-1:2011 (+ part 2 interop) | ISO TC46; confirmed 2022; revision "expected within coming months" | Thesaurus | Equivalence (USE/UF), hierarchy (BT/NT), association (RT) | Abstract: covers "all types of information resources … including knowledge bases" | [P] |
| ANSI/NISO Z39.19-2005 (R2010) | NISO, free PDF | Monolingual CV guide | BTG/BTI/BTP (generic/instance/partitive), synonym rings, warrant (literary/user/organizational), homograph qualifiers | — | [P] |
| SKOS | W3C Rec, 18 Aug 2009 | RDF data model for thesauri/taxonomies | `prefLabel` (≤1 per language), `altLabel`, `hiddenLabel`; `broader` non-transitive, `broaderTransitive`; `exactMatch` (transitive) vs `closeMatch` (non-transitive) | Aligned to ISO 2788 / BS 8723 | [P] |
| MeSH + PubMed | NLM; annual, 2026 edition live | Polyhierarchical thesaurus, 16 categories, ≤13 levels | Entry terms, tree numbers (meaningless, change over time), subheadings, ATM, explosion | ~30k descriptors [S]; >230k SCRs / >505k SCR terms; automated indexing since 2022, MTIX F1 74% vs 58% | [P]/[S] |
| LCSH | Library of Congress; 47th ed. (data Apr 2026) | Enumerative subject headings + free-floating subdivisions | Authority records, proposal/approval workflow | "perhaps the most widely adopted subject indexing language in the world" (self-claim); public fights over terms (e.g. "Illegal aliens", 2016 comment period) | [P] (counts [U]) |
| Dewey (DDC) | OCLC, subscription (WebDewey), linked-data URIs | Enumerative decimal hierarchy | Single notation per class, shelf order | "world's most widely used library classification system" (vendor claim) | [P] (counts [U]) |
| Colon Classification | Ranganathan; 7 eds 1933–1987 | Faceted, analytico-synthetic | PMEST facet formula (Personality, Matter, Energy, Space, Time), citation order | Theory hugely influential; practical use mostly India | [P] (ISKO) / usage [U] |
| Dublin Core | DCMI; ISO 15836-1:2017, 15836-2:2019 | 15-element metadata set | `subject` "should preferably refer to … a controlled vocabulary", by URI | — | [P] |
| Folksonomy | term coined by Thomas Vander Wal, 24 Jul 2004 | Flat, user tags | Emergent consensus | Tag proportions stable after <100 bookmarks (Delicious) | [P] |

## Body

### Thesaurus relations (ISO 25964 / Z39.19 / SKOS)
- Three relation families: equivalence (USE/UF), hierarchical (BT/NT), associative (RT) — ISO 25964-1 abstract scope [P: `sources/53657.html`]; Z39.19 splits BT into generic (rats BTG rodents), instance (fairy tales NTI Cinderella), partitive [P: `sources/niso-z39.19-2005r2010.pdf`].
- **Synonym ring** = "group of terms … considered equivalent for the purposes of retrieval" — weaker than a preferred term; no canonical form [P: Z39.19].
- **Warrant** decides what gets a term: *literary* (frequent in the corpus), *user* (frequent in queries/free-text searches), *organizational* [P: Z39.19 glossary]. This is the antidote to speculative taxonomy.
- Homographs disambiguated by qualifiers, e.g. "Mercury (planet)" style [P: Z39.19 glossary].
- SKOS: one `prefLabel` per language per concept (integrity condition); `broader` only asserts *direct* links and is **not transitive** — transitive closure is a separate property; `exactMatch` transitive, `closeMatch` deliberately non-transitive "to avoid compounding errors" [P: `sources/skos-reference`].

### Faceted vs enumerative
- Colon Classification: conceived 1924–28, published 1933–1987 (7 eds), analytico-synthetic; PMEST facet formula with rounds/levels; "wall-picture principle" for facet citation order [P: `sources/colon_classification.html`, ISKO/Satija].
- DDC/LCSH = enumerative: pre-listed classes/headings, one shelf position. Faceted = compose orthogonal dimensions at index time. Modern equivalent: frontmatter fields (`type`, `project`, `status`, `date`) vs a single folder tree.

### MeSH and PubMed — controlled vocab as query-expansion engine
- 16 top categories (A anatomy, B organisms, C diseases, D chemicals…), up to 13 levels; a descriptor may sit in multiple trees (polyhierarchy); tree numbers "have no intrinsic significance" and "are subject to change" [P: `sources/intro_trees.html`].
- Indexers pick "the most specific MeSH descriptor available" [P: intro_trees]; concepts expressed by coordination (JEJUNAL DISEASES + ENTERITIS), descriptor/subheading, or precoordinated heading [P: `sources/intro_indexing.html`].
- **Automatic Term Mapping**: untagged query terms matched in order against Subject translation table → Journals → Authors → Investigators; stops at first table with a hit. Subject table includes UK/US spellings, singular/plural, synonyms, brand→generic drug names, MeSH entry terms, UMLS-derived terms [P: `sources/help.html`].
- MeSH terms auto-include narrower terms ("explosion"); `[mh:noexp]` turns off; field tags turn ATM off entirely [P: help.html].
- Clinical Queries filters report sensitivity/specificity tradeoffs mixing `[MeSH:noexp]` and free text, e.g. diagnosis broad 98%/74%, narrow 64%/98% [P: help.html] — controlled + free-text hybrid is the shipped design.
- Indexing automated in 2022; MTIX (neural) trained on 2007–2022 citations; F1 overall 74% vs MTIA 58% on ~40k citations; MTIA was precision-tuned, MTIX keeps precision and applies 50% more correct terms; ~1/3 of articles get human curation, focused on high-impact types [P: `sources/ma24_mtix.html`, intro_indexing.html].
- SCRs (chemicals, protocols, rare diseases, organisms): >230k records, >505k terms, created daily [P: `sources/intro_record_types.html`]. Descriptor count ~30k [S: search snippet, not on fetched NLM page].

### Track record: Cranfield II (the empirical shock)
- Cleverdon & Keen 1966, 33 index languages + 14 SMART options; normalised recall range 65.82%–44.64% [P: `sources/cranfield2-08_254.txt`].
- "Quite the most astonishing and seemingly inexplicable conclusion … is that the single term index languages are superior to any other type" [P: `sources/cranfield2-08_252.txt`].
- Natural language base 65.00%; synonyms + word forms slight gain; quasi-synonyms and hierarchical grouping detract. Best controlled-term language 61.76% (basic terms only); adding NT/BT/RT dropped ranks to 15/17/18/19, low 59.17% [P: 08_254].
- Caveat: 1,400-doc aeronautics collection-era test; small corpus, expert queries [U for collection size — not re-read here]. Later IR (SMART, TREC) went the same way: free text + statistical weighting; controlled vocab persisted where an institution maintains it (MeSH).

### Vocabulary problem
- Furnas, Landauer, Gomez, Dumais, CACM 30(11):964–971, 1987: across five domains, two people favoured the same term with p < 0.20; single-designer-word approaches → 80–90% failure in common situations [S: ACM abstract via search; CACM page fetched (`sources/the-vocabulary-problem…html`) has metadata only].
- Implication: one canonical name is necessary for *storage*; many aliases are necessary for *finding*.

### Folksonomy vs controlled vocabulary
- "Folksonomy" coined by Vander Wal on 24 Jul 2004 (IA Institute list), as "user-created bottom-up categorical structure … with an emergent thesaurus" [P: `sources/folksonomy.html`].
- Golder & Huberman (Delicious): tag proportions per URL nearly fixed after ~100 bookmarks, modelled as Pólya urn (imitation + shared knowledge) [P: `sources/golder-huberman-2005.pdf`].
- Same paper names failure modes: polysemy, synonymy, basic-level variation (cat/cheetah/animal); tag kinds include self-reference (`mystuff`) and task-organizing (`toread`) tags useless to others [P].
- Dublin Core settles the metadata side: `subject` should be a URI into a controlled vocabulary [P: DCMI Terms 2020-01-20].

### Authority control
- LCSH: continuous proposal → PTCP editorial meeting → approved list; 47th PDF edition (Apr 2026 data) [P: `sources/freelcsh.html`, `sources/subject.html`]. Term changes are political and slow (2016 "Illegal aliens" proposal and comment period) [P: subject.html]; outcome not verified [U].
- Lesson: an authority file is a *governed* artifact with a change process; renames ripple through every record unless records hold a stable ID, not the label (cf. MeSH unique IDs vs changeable tree numbers [P]).

## Top lessons for AI-era work

1. **Agent memory keys:** store one stable ID + `prefLabel` per entity, many `altLabel`s; resolve query → ID by alias lookup before vector search (PubMed ATM pattern).
2. **Don't expand by hierarchy by default:** Cranfield shows BT/NT/RT grouping lowered retrieval; make "explode to narrower" an explicit flag like `[mh:noexp]`'s inverse.
3. **Synonyms/word forms are the only cheap win:** add singular/plural, spelling variants, abbreviations, brand→generic to the query-rewrite step; stop there unless evaluated.
4. **Hybrid retrieval beats either pure form:** BM25/embeddings over raw text (Cranfield "single terms") + controlled tags as filters/boosts (MeSH Clinical Queries mix).
5. **Obsidian tags:** small flat tag set governed by literary/user warrant — a tag exists only once ≥N notes or repeated searches need it; aliases in frontmatter (`aliases:`) are the `altLabel`.
6. **Facets over folders:** model notes with orthogonal frontmatter fields (type/project/status/date = PMEST-style) instead of one deep tree; a note sits in many facets, one place on disk.
7. **Ban personal/task tags from shared vocab:** `toread`, `todo`, `mystuff` are state, not subject — put them in a status field (Golder & Huberman tag kinds).
8. **Code/glossary naming:** GLOSSARY.md = authority file: preferred term, "UF" aliases (rejected synonyms), qualifier for homographs (`Order (trade)` vs `Order (sort)`); lint for alias use in code.
9. **IDs must not encode position:** MeSH tree numbers change; descriptor IDs don't. Don't use paths/hierarchy as memory keys or link targets.
10. **`closeMatch` ≠ `exactMatch`:** when merging vocabularies (two agents' memories, two repos' glossaries), never chain fuzzy matches transitively.
11. **LLM-assisted indexing is proven at scale:** MTIX shows ML assigning controlled labels works (F1 0.74) when the label space is fixed and ~1/3 is human-audited — use LLMs to *assign* from your vocabulary, not to invent tags freely.
12. **Expect p < 0.2 name agreement:** an agent writing memory and a later agent querying it will use different words; alias tables or embedding search are mandatory, not optional.

## Unverified / caveats

- MeSH descriptor count (~30k) [S] — not on fetched NLM pages; check MeSH download/AMP page.
- Furnas p < 0.20 and 80–90% failure [S] — abstract via search; paper body not read.
- Cranfield II collection size/query count [U]; result is 1960s, small, single-domain; generalisation to modern dense retrieval is analogy, not evidence.
- LCSH heading count, DDC adoption numbers (countries/libraries) [U]; both "most widely used" claims are owner self-claims.
- ISO 25964 full text not read (paywalled); relation semantics taken from Z39.19 + SKOS. ISO 25964-2:2013 interop part not fetched [U].
- Colon Classification real-world adoption extent [U].
- Shirky "Ontology is overrated" (2005) not fetched — not used.
- No primary source found here measuring controlled-vocab query expansion in *LLM/RAG* pipelines; lessons 1–12 are transfers, not measured results for agents.

## Sources (saved in `sources/`)

- W3C SKOS Reference — https://www.w3.org/TR/skos-reference/ ; Primer — https://www.w3.org/TR/skos-primer/
- ISO 25964-1:2011 — https://www.iso.org/standard/53657.html
- ANSI/NISO Z39.19-2005 (R2010) — https://www.niso.org/publications/ansiniso-z3919-2005-r2010 (PDF saved)
- NLM MeSH: https://www.nlm.nih.gov/mesh/intro_trees.html · https://www.nlm.nih.gov/mesh/intro_indexing.html · https://www.nlm.nih.gov/mesh/intro_record_types.html · MTIX https://www.nlm.nih.gov/pubs/techbull/ma24/ma24_mtix.html
- PubMed User Guide — https://pubmed.ncbi.nlm.nih.gov/help/
- DCMI Metadata Terms — https://www.dublincore.org/specifications/dublin-core/dcmi-terms/
- LoC: https://www.loc.gov/aba/cataloging/subject/ · https://www.loc.gov/aba/publications/FreeLCSH/freelcsh.html
- OCLC Dewey — https://www.oclc.org/en/dewey.html
- ISKO, Colon Classification (Satija) — https://www.isko.org/cyclo/colon_classification
- Cleverdon & Keen, Cranfield II vol. 2 (1966), NIST text — https://www-nlpir.nist.gov/projects/irlib/pubs/cranv2/cranv2_text/08_252.txt , .../08_254.txt
- Golder & Huberman 2005 — https://arxiv.org/abs/cs/0508082
- Vander Wal, Folksonomy coinage — https://www.vanderwal.net/folksonomy.html
- Furnas et al. 1987, DOI 10.1145/32206.32212
