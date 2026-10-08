# Digest: Abelson & Sussman, Structure and Interpretation of Computer Programs (outside-model extract)

## 1. Identity

- **Identity:** Harold Abelson and Gerald Jay Sussman, with Julie Sussman, *Structure and Interpretation of Computer Programs*, 2nd ed., MIT Press, 1996. File `sources/abelson-sussman-sicp.pdf` (634 pages; sha256 9233eaa7…, the same file the extract names).
- **How this digest was made (README Deviations 2026-10-08T20:55):** not read by this run. The book was skipped in the Batch 2 cut. The user then supplied two files from another model (ChatGPT): a candidate outline (`sources/gpt-sicp-candidates.md`) and a quote table (`sources/gpt-sicp-quotes.md`). This digest keeps only what the quote table supports. All 28 quotes passed `bin/quotecheck` against `sources/abelson-sussman-sicp.txt` at their cited pdf pages (28 ok). The judge also checked the outline's section locations (fetch-log, Searches).
- **Limits:** the selection is the other model's. Nothing shows what it left out, so there is no recall check and no chapter map. Section 6 (side questions) and section 7 (INDEX check) are not done.
- **Citation note:** pdf pages, as in the quote table, which counts form-feed pages of the .txt (pdf p1 = first page of the file).
- **Evidence type overall:** author exposition with worked examples (Scheme).

## 2. Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| SI1 | A procedure is a module with one identifiable task | "Rather, it is crucial that each procedure accomplishes an identifiable task that can be used as a module in defining other procedures." [P] | pdf p39 (§1.1.8) | author exposition |
| SI2 | Abstraction barriers; representation confined to a few procedures | "In effect, procedures at each level are the interfaces that define the abstraction barriers and connect the different levels." [P] pdf p95; "Constraining the dependence on the representation to a few interface procedures helps us design programs as well as modify them, because it allows us to maintain the flexibility to consider alternate implementations." [P] pdf p96 | pdf p95–96 (§2.1.2) | worked example (rational numbers) |
| SI3 | Data defined by laws on its operations | "In general, we can think of data as defined by some collection of selectors and constructors, together with specified conditions that these procedures must fulfill in order to be a valid representation." [P] | pdf p97 (§2.1.3) | author exposition |
| SI4 | A repeated pattern is a missing abstraction | "The presence of such a common pattern is strong evidence that there is a useful abstraction waiting to be brought to the surface." [P] pdf p68; name common patterns and work in terms of them (pdf p67) | pdf p67–68 (§1.3) | worked example |
| SI5 | Conventional interfaces and visible stages | "Sequences, implemented here as lists, serve as a conventional interface that permits us to combine processing modules." [P] pdf p121; organize around the "signals" that flow between stages (pdf p119) | pdf p119–121 (§2.2.3) | worked example |
| SI6 | Additivity: new variants without editing existing code | The explicit-dispatch technique "is not additive" [P] pdf p176; with a dispatch table, "to add a new representation package to the system we need not change any existing procedures; we need only add new entries to the table." [P] pdf p176 | pdf p176 (§2.4.3) | worked comparison |
| SI7 | Assignment and aliasing cost reasoning | "Referential transparency is violated when we include set! in our computer language." [P] pdf p220; bugs arise when "a change to an object may also, as a ``side effect,'' change a ``different'' object" because both are one object under two aliases (pdf p223, fn) | pdf p220, p223 (§3.1.3) | author exposition |
| SI8 | Constrain interleavings; order lock acquisition | Serialization: "Processes will execute concurrently, but there will be certain collections of procedures that cannot be executed concurrently." [P] pdf p284. Deadlock: "One way to avoid the deadlock in this situation is to give each account a unique identification number and rewrite serialized-exchange so that a process will always attempt to enter a procedure protecting the lowest-numbered account first." [P] pdf p292 | pdf p284, p292 (§3.4.2) | worked example |
| SI9 | Invariant quantity for iterative algorithms | "In general, the technique of defining an invariant quantity that remains unchanged from state to state is a powerful way to think about the design of iterative algorithms." [P] | pdf p57 (Ex 1.16, §1.2.4) | author recommendation |
| SI10 | Analyze once, execute many | Arrange things "so that syntactic analysis is performed only once" [P] pdf p360; "This saves work because analyze will be called only once on an expression, while the execution procedure may be called many times." [P] pdf p360 | pdf p360 (§4.1.7) | worked example |
| SI11 | Order work by selectivity; separate what from how | Arrange clauses and subgoals "so that the computation is done in an order deemed to be effective and efficient" [P] pdf p421; logic programming splits a problem into "``what'' is to be computed, and ``how'' this should be computed" (pdf p421) | pdf p421 (§4.4.3) | author exposition |
| SI12 | Instrument to measure | "Simulation is useful not only for verifying the correctness of a proposed machine design but also for measuring the machine's performance." [P] | pdf p480 (§5.2.4) | procedure (meters on the simulator) |

Background knowledge (fails the test as rules, kept as vocabulary): `amb` failure continuations (pdf p390), "almost any program as the evaluator for some language" (pdf p333), Scheme evaluator and register-machine mechanics.

## 3. Agent candidates (raw)

From `sources/gpt-sicp-candidates.md` (14 candidates, overlap with config not assessed there); mapped by the judge below.

## Agent candidates (judged against the Candidate test)

Judged against dotclaude 13b8bb2; `rg` queries in fetch-log.md "Searches" (2026-10-08, extract import). 14 outside candidates → 0 new rows, 6 rows strengthened, 8 covered, rejected or kept as background.

| Candidate (outline) | Verdict | Notes |
|---|---|---|
| Global resource ordering rule (SI8) | strengthens C60 | No lock or deadlock rule in config (`static-performance` l.92 names starvation only). Added as a lifetime-and-concurrency flag: several locks taken in a data-dependent order. |
| Additive extension audit (SI6) | strengthens C1 | Same flag as Meyer's Single Choice on C1: one module per new variant, not edits across all dispatch sites. |
| Abstraction contract and representation laws (SI3) | strengthens C61 and C21 | Laws on constructors and selectors are the contract; a property test checks them. |
| Representation independence challenge (SI2) | strengthens C54 (swap probe) | Same probe as van Deursen & Seemann's swap test. |
| Invariant-first algorithm design (SI9) | strengthens C21 | Meyer's invariant audit is already there; SICP adds iterative algorithms. |
| Instrument before optimizing (SI12) | strengthens C39 | Baseline before change; `static-performance` l.48 sends unmeasured cases to "Measure next". |
| Analyze once, execute many (SI10) | covered | `static-performance` SKILL.md l.52 ("move parse out of loop"). |
| Higher-order pattern extractor (SI4) | covered | engineering-discipline l.31 (abstraction when the repetition is real); C48 and C53 hold the limits. |
| State and aliasing risk review (SI7) | covered by C60 + `py-data-modeling` | No append: C60 already reviews shared state; immutability defaults are in the language skills. |
| Signal-flow decomposition (SI5), selectivity-first planning, what-vs-how, constraint-first search (SI11), DSL threshold | rejected | Style advice or niche; no trigger an agent meets in ordinary work. |

## Exemplar trace (Pocock-derived skills)

- `codebase-design` (deep modules, interface as the test surface) restates SI2 in Ousterhout vocabulary; SICP is the older source of "a few interface procedures" carrying the representation.
