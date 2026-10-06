# Expert systems (1970s–80s): lessons for rules files, skills, agent memory — 2026-10-03

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

How did MYCIN, DENDRAL, XCON/R1, Cyc, PROSPECTOR and rule engines (OPS5, CLIPS) work, what did they measurably achieve, why did they decline, and which lessons carry over to today's growing rule/prompt bases (CLAUDE.md, skills, agent memory): rule conflicts, explanation, maintenance cost, scope boundaries?

## Method

- Desk research, 2026-10-03/04. Primary sources fetched and saved in [`sources/`](sources/): MYCIN book chapters (Buchanan & Shortliffe 1984, author-hosted), Bachant & McDermott 1984, Soloway et al. 1987, Barker & O'Connor 1989 (via Wayback), Feigenbaum 1977, Forgy 1981 OPS5 manual, CLIPS 6.4.2 BPG, Lenat 1995, McCarthy 1984.
- Not fetched: Yu et al. 1979 JAMA original (paywalled); read its reprint as MYCIN book ch. 31 (same authors). PROSPECTOR Science 1982 paper and DENDRAL 1993 AIJ paper: not fetched (403 / paywall).
- Markers: **[P]** checked in primary doc; **[S]** secondary (search snippet, publisher/org page summary); **[U]** unverified.

## Verdict

Expert systems worked when the domain was narrow, stable enough, and had redundancy around the system (XCON: >$40M/yr claimed net return; MYCIN: matched/beat ID faculty in a blinded test). They declined less from bad inference than from **knowledge cost**: acquisition was the bottleneck (Feigenbaum), rule bases decayed under change ("rat's nest", ~40–50% of XCON rules changed per year), implicit conflict resolution hid intent, and systems were brittle at scope edges and didn't know it (McCarthy). Today's CLAUDE.md/skills/memory are the same artifact with an LLM as interpreter: the "knowledge acquisition" step got cheap, but every maintenance failure mode still applies, and some get worse because the interpreter's conflict resolution is unspecified. Treat rule bases as software: owned, scoped, versioned, tested, pruned, with explicit precedence and traceable "why".

## Comparison

| System | Years / org | Mechanism | Measured result | Decline / limit |
|---|---|---|---|---|
| DENDRAL | 1965– / Stanford | Domain heuristics + generate-and-test of molecular structures from mass-spec data | "In everyday use by Stanford chemists" + outside collaborators (1977) [P] [Feigenbaum 1977](sources/feigenbaum-1977-ijcai.pdf) | Expert-level only for molecular families given specialist knowledge — "very general and very narrow" [P] same |
| MYCIN | ~1972–78 / Stanford | ~Backward-chaining production rules + certainty factors; WHY/HOW explanation from goal stack [P] [ch. 36](sources/Chapter-36.pdf) | Blinded, 10 meningitis cases, 8 evaluators: 65% acceptable vs faculty 42.5–62.5% (mean 55.5%) [P] [ch. 31](sources/Chapter-31.pdf) | Never deployed on wards; ID knowledge base "laid to rest in 1978" [P] ch. 36 |
| XCON / R1 | 1978/80–90s / CMU + DEC | OPS5 forward-chaining; configures VAX orders | DEC: net return ">$40 million per year" [P] [Barker & O'Connor 1989](sources/Barker-OConnor-1989-XCON-CACM.pdf) | 750 rules (1979) → ~3300 (1983) → 6,200 (1987) → ~10k (1988); "never done"; maintenance crisis → RIME rewrite [P] |
| PROSPECTOR | 1976–83 / SRI | Inference networks + subjective Bayesian updating | Predicted a previously unknown molybdenum deposit, Mt. Tolman WA [S] [SRI pub page](https://www.sri.com/publication/artificial-intelligence-pubs/prospector-a-computer-based-consultation-system-for-mineral-exploration/); Campbell, Hollister, Duda, Hart, *Science* 217:927 (1982) [S] | One-off headline; no data found on sustained use [U] |
| Cyc | 1984– / MCC → Cycorp | Hand-built common-sense KB, ~10^6 axioms, "person-century" by 1995; assertions scoped to contexts | Applications surveyed, no headline metric [P] [Lenat 1995](sources/Lenat-1995.pdf) | Planned NLU/ML self-growth "beginning in the mid-1990s" [P]; whether it happened: [U] |
| OPS5 / CLIPS | 1981 CMU / 1985– NASA | Rete matcher; conflict resolution (refraction, recency: LEX/MEA; CLIPS adds salience, modules, 7 strategies) [P] [OPS5 manual](sources/Forgy-1981-OPS5-manual.pdf), [CLIPS BPG 6.4.2](sources/bpg642.pdf) | Engine for XCON (OPS5) [P]; CLIPS still maintained (6.4.2) [P] [clipsrules.net](https://www.clipsrules.net/Documentation.html) | Implicit ordering hides intent (CLIPS's own usage note) [P] |

## How they worked

- **Knowledge over method.** Feigenbaum: problem-solving power "is primarily a consequence of the specialist's knowledge … only very secondarily related to the generality and power of the inference method"; "agents must be knowledge-rich, even if they are methods-poor" [P] [Feigenbaum 1977](sources/feigenbaum-1977-ijcai.pdf).
- **Rules chosen for editability.** DENDRAL moved to rules to "head off the imminent ossification of DENDRAL caused by the rapid accumulation of new knowledge … around 1967"; rule "grain size" small enough to be comprehensible, large enough to be meaningful to the domain expert [P] same.
- **MYCIN**: goal-directed backward chaining; simplicity + modularity of rules let explanation, tutoring, and acquisition reuse the same knowledge [P] [ch. 36](sources/Chapter-36.pdf).
- **XCON**: forward-chaining OPS5; ~6.1 condition elements per rule on average (1984) [P] [Bachant & McDermott 1984](sources/Bachant-McDermott-1984-R1-Revisited.pdf).
- **Conflict resolution** decides which matching rule fires. OPS5 LEX/MEA: refraction (no instantiation fires twice, kills trivial loops) + recency (attend to newest data) [P] [Forgy 1981](sources/Forgy-1981-OPS5-manual.pdf). CLIPS: salience (−10000..+10000), modules, then strategy [P] [CLIPS BPG](sources/bpg642.pdf).

## Measured successes

- **MYCIN (Yu et al., JAMA 242(12), 1979; reprinted as ch. 31).** 10 meningitis cases, 9 prescribers incl. MYCIN, 8 outside ID experts blinded. MYCIN 65% acceptable (52/80); faculty specialists 42.5–62.5%, mean 55.5%; MYCIN never failed to cover a treatable pathogen [P] [ch. 31](sources/Chapter-31.pdf). Authors' caveat: acceptability to practicing physicians, patient impact, cost, legal issues "remain" open [P] same.
- **XCON.** Bachant & McDermott: R1 provided "significant assistance even when it knew relatively little" because humans downstream did not demand more of it than of human predecessors; the 90–95%-perfect target "turned out to be completely wrong" as a usefulness threshold [P] [R1 Revisited](sources/Bachant-McDermott-1984-R1-Revisited.pdf). DEC: net return ">$40 million per year", more complete/consistent orders, single source of configuration info [P] [Barker & O'Connor 1989](sources/Barker-OConnor-1989-XCON-CACM.pdf). "$25M/yr" and "80,000 orders, 95–98% accuracy by 1986" figures circulate [S] (Wikipedia-level), not checked.
- **DENDRAL / CONGEN.** Constrained structure generation "unrivaled by human performance"; with instrument data, expert-level only on families it had specialist knowledge for [P] [Feigenbaum 1977](sources/feigenbaum-1977-ijcai.pdf).
- **PROSPECTOR.** Mt. Tolman molybdenum prediction [S] (SRI page; Science 1982 not read).

## Why they declined

1. **Knowledge-acquisition bottleneck.** Feigenbaum 1977: "the acquisition of domain knowledge was the bottleneck problem in the building of applications-oriented intelligent agents" (motivation for Meta-DENDRAL) [P]. MYCIN team, 1984: "Knowledge acquisition is now seen as the critical bottleneck in building expert systems" [P] [ch. 36](sources/Chapter-36.pdf). XCON: constant ~4 worker-years/yr just adding knowledge [P] R1 Revisited.
2. **Never done.** McDermott expected R1 to enter "maintenance mode"; "It is difficult now to believe R1 will ever be done … it [will] continue to grow and evolve for as long as there is a configuration task" [P] R1 Revisited.
3. **Rule-base decay under change.** XCON: 6,200 rules, ~50% change yearly; growth from 700 to 6,200 rules is not linear in difficulty [P] [Soloway et al. 1987](sources/AAAI87-148.pdf). Barker 1989: ~40% of rules change yearly, driven by several hundred new products [P]. Two causes named by Soloway:
   - *Dynamic*: as rules grow and multiple programmers with uneven understanding edit, "rules that are not appropriate become triggered, resulting in unwanted … interactions"; control is either implicit in conflict resolution or "explicit, but buried in rules themselves (special tricks …)" [P].
   - *Static*: no limit on what one rule does; extension by copying a similar rule and editing, unsure of each function's rationale → base degrades to "a rat's nest of special rules, tightly coupled rules" [P].
   - DEC's fix: RIME methodology, rules grouped into explicit problem-solving methods/steps, firing order controlled per step [P] Soloway 1987, Barker 1989.
4. **Brittleness.** McCarthy 1984: expert systems lack common sense, so are "brittle": "difficult to extend beyond the scope originally contemplated by their designers, and they usually don't recognize their own limitations." MYCIN's ontology lacks doctors, hospitals, illness, death; it never compares patients, so cannot learn from experience [P] [McCarthy, "Some expert systems need common sense"](sources/someneed.pdf). Cyc was the bet to fix this by hand: ~10^6 axioms, a person-century [P] [Lenat 1995](sources/Lenat-1995.pdf).
5. **Deployment gap.** MYCIN beat faculty on paper but was never ward-tested; lessons on clinical implementation were "unanticipated" [P] ch. 36.
6. **Second AI winter (late 1980s).** Market collapse of specialized Lisp hardware, hype correction [U] — no primary source read this run.

## Explanation facilities

- MYCIN WHY = unwind goal stack (show the rule that requested this datum, then its parent); HOW = show rules that concluded a fact. A history list of rule invocations sufficed because reasoning was goal-directed [P] [ch. 36](sources/Chapter-36.pdf).
- Its limit: window "narrow"; rules shown as explanation "often mix strategy and tactics and thus are difficult to understand in isolation" [P] same.

## Rule conflicts and scope

- CLIPS usage note: implicit conflict resolution means "it's not possible to determine the programmer's original intent simply by looking at the code"; prefer explicit salience and modules; convention: if two rules share salience and module and activate together, their firing order "should not matter" — otherwise the rules need correction [P] [CLIPS BPG 6.4.2 §5.3](sources/bpg642.pdf).
- Cyc: assertions are true "only as a default"; each sits in explicit contexts (microtheories) with stated assumptions; importing across contexts requires importing the assumptions too [P] [Lenat 1995](sources/Lenat-1995.pdf). Global consistency abandoned for local consistency.

## Top lessons for AI-era work

1. **Explicit precedence, not implicit order** — CLAUDE.md/skills: state which wins (project > global, skill > rule); never rely on file order or recency in context (CLIPS §5.3, Soloway "buried tricks").
2. **Pairwise-order test** — if two rules can both apply and the outcome depends on which the model "reads first", fix the rules (CLIPS convention).
3. **Scope every rule** — Cyc-style contexts: each rule/skill carries its trigger + assumptions (`when editing Python…`), so out-of-scope rules don't fire (Soloway "inappropriate rules become triggered").
4. **No copy-and-edit rules** — copying a skill/rule to adapt it duplicates unexplained clauses; extract shared parts, keep single source (Soloway static problem).
5. **One rule, one purpose** — split multi-function rules/memory entries; each line traceable to a reason (Soloway; MYCIN "mix strategy and tactics").
6. **Carry the "why" with the rule** — one-line rationale beside each rule = MYCIN's WHY; lets later editors and the agent judge edge cases.
7. **Budget for permanent maintenance** — XCON never "done", 40–50%/yr churn, ~4 worker-years/yr; schedule pruning of CLAUDE.md/memory, expect churn where the domain is volatile.
8. **Regression-test the rule base** — XCON shipped nightly builds and validated releases (Barker 1989); run agent evals/golden tasks when rules/skills change.
9. **Group rules into methods/steps** — RIME's fix = skills: procedure-scoped knowledge loaded per task, not one flat global list.
10. **Agents must know their limits** — brittleness = not recognizing scope edge (McCarthy); require "out of scope / unsure → stop and ask" rules and failure-evidence reporting.
11. **Value comes from the surrounding process** — R1 was useful at <90% correctness because humans checked downstream; design agent output for review, not for perfection.
12. **Lab win ≠ deployment** — MYCIN's blinded win never reached wards; measure agents in the real workflow, not only benchmarks.
13. **Knowledge-rich beats method-rich** — Feigenbaum's thesis still holds for agents: project-specific context (codegraph, docs, conventions) moves results more than prompt cleverness — but cheap acquisition now shifts the bottleneck to curation.

## Unverified / caveats

- Yu et al. 1979 read via MYCIN book ch. 31 reprint, not the JAMA original; numbers match search-snippet abstract (PMID 480542, doi 10.1001/jama.1979.03300120033020) [S].
- XCON ~10k rules (Sept 1988): from a table in Barker 1989 whose PDF text extraction is garbled (values 10129/3629/1808/243/1700 vs XCON/XSEL/XFL/XCLUSTER/XNET); mapping inferred [P, weak].
- "$40M/yr" is DEC's own estimate for the configuration systems family, not audited, and the paper says some benefits "are difficult to quantify" [P].
- "$25M/yr", "80,000 orders", "95–98% accuracy" for XCON: secondary only [S].
- PROSPECTOR Mt. Tolman claim: SRI page + citation of Campbell et al. *Science* 1982; paper not read [S].
- DENDRAL 1993 AIJ retrospective (Lindsay et al.) not fetched (deepblue 403); DENDRAL claims rest on Feigenbaum 1977 only.
- MYCIN rule count, certainty-factor details: not checked [U].
- Second AI winter causes (Lisp machine collapse, Strategic Computing cuts): no primary read [U].
- Cyc outcome after 1995: [U].
- Mapping lessons to LLM agents is this note's interpretation, not a claim from the sources. Key difference: LLM interpreters generalize past rule wording (less brittle at syntax level) but have no documented conflict-resolution strategy, which makes lessons 1–3 more, not less, important.

## Related

- [`../2026-10-03-proven-legacy-standards/`](../../2026-10-03-proven-legacy-standards/README.md) — other decades-old standards mapped to AI tooling.
