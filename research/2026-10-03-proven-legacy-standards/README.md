# Proven legacy standards for AI tooling — 2026-10-03

Status: review — pre-contract run; usable findings, open follow-ups in `research/TASKS.md`, may be extended

## Question

Inspired by ASD-STE100: which decades-old, industry-proven standards, protocols, forms and architectures (aerospace, military, nuclear, aviation, telecom, medicine, manufacturing, software engineering) carry over to programming and AI tooling today: prompting, agent design, CLAUDE.md/rules, docs, specs, code review, agent handoffs?

ASD-STE100 itself is already covered and trialled in [`../2026-10-02-asd-ste100/`](../2026-10-02-asd-ste100/README.md). Not redone here.

## Method

- Desk research only, 2026-10-03. Candidates from the brief and four scope additions, plus ones found along the way.
- Fetched the primary source where reachable: standard body, RFC, government site, original paper, NTRS. Fell back to search-result text when the primary was paywalled or blocked.
- Second pass (same day) retried every blocked lookup by alternate routes: NCBI E-utilities for PubMed, eCFR API, FAA html/PDF, an AR 25-50 mirror, the LLIS app source, energy.gov, FEMA NIMS doctrine, the Armstrong thesis. Markers below reflect that pass. Remaining blockers are listed at the end.
- Tiered. **Tier 1** = full section: high AI relevance and solid evidence. **Tier 2** = one appendix row. Weak candidates pruned.
- Evidence markers on each claim:
  - **[P]** read at the primary source.
  - **[S]** confirmed only through secondary or search-snippet text; the primary is cited but was not read.
  - **[U]** unverified.
- "Agent mapping" lines are my inference, not claims from the sources. None of these standards has measured results on LLMs.

## Verdict

**Yes, adopt about ten. Most of them cost a template or a hook, not a tool.** The strongest share one pattern: a small, fixed, checkable form in place of free prose. Examples are MUST/SHOULD keywords, EARS clauses, readback, checklists, I-PASS/SBAR fields, intent statements and jidoka stops. These were built for tired, interruptible humans under time pressure, and LLM agents fail in the same ways: ambiguity, drift, silent continuation past anomalies, and lossy handoffs.

The track records are real but come from human systems:
- WHO checklist: deaths 1.5% → 0.8%.
- I-PASS handoffs: medical errors −23%.
- Fagan inspections: 82% of errors detected before test.
- Cleanroom: 2.3 errors/KLOC against a traditional 30–50.
- TLA+ at AWS: found bugs that testing missed.

Treat the transfer to agents as a hypothesis. The [STE100 trial](../2026-10-02-asd-ste100/README.md) is a warning: a one-line prompt matched a full skill. Adopt the cheapest form first (one rule line or one template) and trial before building anything heavier.

## Comparison table (Tier 1)

| # | Standard | Origin, year | Evidence (strongest) | AI relevance | Adoption cost |
|---|---|---|---|---|---|
| 1 | RFC 2119 / 8174 keywords | IETF 1997 / 2017 | BCP 14, used across IETF RFCs | high | trivial |
| 2 | BLUF + plain writing (AR 25-50, DA Pam 600-67, Plain Writing Act) | US Army; US law 2010 | statute plus mandatory Army style | high | trivial |
| 3 | EARS requirement syntax (+ ISO/IEC/IEEE 29148 qualities) | Rolls-Royce 2009 | Airbus, NASA, Siemens…; built into Kiro | high | low |
| 4 | DO-178C traceability + MC/DC | RTCA 2011 (DO-178 1982) | FAA-recognized means of compliance | high | med–high |
| 5 | Design by Contract | Meyer 1986–92 | Eiffel; contracts in many languages | med | low |
| 6 | Formal specs: TLA+ | Lamport 1990s | AWS: bugs in 5 of 6 systems tabled | med | high |
| 7 | Typed modular docs: S1000D / DITA | ASD 1984–89 / IBM→OASIS 2005 | defense and aerospace manuals worldwide | med | med |
| 8 | Power of 10 | Holzmann, JPL 2006 | JPL flight software coding standard basis | high | low |
| 9 | Commander's intent / mission command | US Army doctrine, ADP 6-0 2019 | doctrine for decades | high | trivial |
| 10 | Readback and three-way communication | ICAO; DOE nuclear HPI | ICAO-mandated readback | high | low |
| 11 | Structured handoffs: SBAR, I-PASS | US Navy→Kaiser 1990s; I-PASS 2014 | I-PASS: errors −23%, preventable AEs −30% | high | low |
| 12 | Incident Command System (NIMS) | FIRESCOPE 1970s | US national standard (NIMS) | high | low |
| 13 | Checklists: Degani & Wiener; WHO surgical | NASA 1990/91; WHO 2008 | WHO: deaths 1.5→0.8%, complications 11→7% | high | low |
| 14 | Inspections: Fagan; Cleanroom | IBM 1976; Mills/IBM 1980s | 82% detection; 2.3 errors/KLOC | high | med |
| 15 | Sterile cockpit rule | 14 CFR 121.542 (46 FR 5502, Jan 1981) | binding FAA rule | med | trivial |
| 16 | Postel's principle and its critique (RFC 9413) | RFC 760/761 1980; IAB 2023 | IAB guidance | high | trivial |
| 17 | Supervision trees / "let it crash" | Ericsson Erlang/OTP; Armstrong 2003 | AXD301 switch, >1.7M lines of Erlang | high | med |
| 18 | Toyota Production System and kaizen | Toyota 1948–70s; Ohno 1978 | global manufacturing benchmark | high | low–med |
| 19 | Lessons-learned loop: AAR, NASA LLIS, ASRS | Army TC 25-20; NASA 1994/2005; ASRS 1976 | ASRS: >2.3M reports | high | low |
| 20 | ITIL incident/problem/change + KEDB | UK CCTA 1989; ITIL 4 2019 | de facto IT ops standard | med–high | med |
| 21 | Unix philosophy | McIlroy et al., BSTJ 1978 | Unix and its descendants | high | trivial |

Ratings are my judgement.

---

## 1. Language and writing

### 1.1 RFC 2119 / RFC 8174: requirement keywords
- **What:** Defines MUST, SHOULD and MAY (and related keywords) for specs. RFC 8174 adds that the words carry this meaning "only when they are in all capitals" [P](https://www.rfc-editor.org/rfc/rfc8174).
- **Origin:** Bradner, March 1997 [P](https://www.rfc-editor.org/rfc/rfc2119). RFC 8174 (May 2017) together with RFC 2119 forms BCP 14 [P](https://www.rfc-editor.org/rfc/rfc8174).
- **Track record:** The conventional keyword set in IETF standards-track RFCs. Section 6 of RFC 2119 says to use the keywords sparingly, only where interoperability or harm requires them [P](https://www.rfc-editor.org/rfc/rfc2119).
- **Agent mapping:** Rules files mix "always", "prefer", "try to" and "never". BCP 14 gives three graded strengths with defined escape semantics. SHOULD means "valid reasons may exist, but understand the implications", which is exactly what an agent needs to decide whether it may deviate. RFC 8174's capitals rule frees lowercase prose from accidental force. Section 6's "use sparingly" also counters prompt shouting.
- **Related:** The US Federal Plain Language Guidelines recommend "must" for obligations and "should" for recommendations, and call "shall" obsolete [S](https://cybercemetery.unt.edu/oilspill/20121007091305mp_/http:/www.plainlanguage.gov/howto/guidelines/bigdoc/writeMust.cfm) (archived plainlanguage.gov).
- **Relevance:** high. **Cost:** trivial.

### 1.2 BLUF and military/federal plain writing
- **What:** State the bottom line (purpose, recommendation, conclusion) first; prefer active voice and short sentences.
- **Sources:**
  - AR 25-50, *Preparing and Managing Correspondence* (10 Oct 2020), para 1-38 "Standards for Army writing" [P](https://www.maine.gov/dvem/policies/documents/AR%2025-50%20(10%20October%202020).pdf) (state mirror; armypubs serves a bot page):
    - "Effective Army writing is understood by the reader in a single rapid reading", in accordance with PL 111-274.
    - "Two essential requirements include putting the main point at the beginning of the correspondence (bottom line up front) and using the active voice."
    - "The average length of a sentence should be about 15 words." Paragraphs are "no more than 10 lines".
  - DA Pam 600-67, *Effective Writing for Army Leaders* (1986), is the older source of the same guidance [S](https://armywriter.com/army-writing-references.htm). Its text was not read, but AR 25-50 now states the rules itself.
  - Plain Writing Act of 2010, Pub. L. 111-274 (13 Oct 2010), defines plain writing as "clear, concise, well-organized" writing suited to its audience [P](https://www.govinfo.gov/content/pkg/PLAW-111publ274/html/PLAW-111publ274.htm). Guidance is now at digital.gov [P](https://digital.gov/guides/plain-language).
- **Track record:** BLUF and active voice are mandatory Army style. The plain-writing requirement is federal law. No measured outcome studies were found [U].
- **Agent mapping:** BLUF already drives this user's `information-report` rule. Two other uses: put the answer and verdict first in every subagent hand-back, and give CLAUDE.md files a "bottom line" line per section. The ~15-word target gives a mechanical lint threshold for docs that agents write.
- **Related:** MIL-STD-38784 sets general style and format for technical manuals [S](https://everyspec.com/MIL-STD/MIL-STD-10000-and-Up/MIL-STD-38784B_57086/). It is a format/markup standard and adds little beyond STE100, so it stays in Tier 2.
- **Relevance:** high. **Cost:** trivial.

### 1.3 Controlled languages: link only
ASD-STE100 is covered in [`../2026-10-02-asd-ste100/`](../2026-10-02-asd-ste100/README.md). Its trial result: the one-line prompt "Write in ASD-STE100." matched the dedicated skill. Siblings (Basic English, Attempto, Caterpillar Technical English, IMO SMCP) are in the appendix.

## 2. Structure and specs

### 2.1 EARS: Easy Approach to Requirements Syntax
- **What:** Five clause templates for natural-language requirements [P](https://alistairmavin.com/ears/):
  - Ubiquitous: "The <system> shall <response>".
  - State-driven: "While …".
  - Event-driven: "When …".
  - Optional-feature: "Where …".
  - Unwanted behaviour: "If … then …".
  - The keywords can be combined.
- **Origin:** Mavin, Wilkinson, Harwood and Novak, Rolls-Royce, IEEE RE'09 (2009). Developed while analyzing airworthiness regulations for a jet-engine control system [P](https://alistairmavin.com/ears/).
- **Track record:** The author's site lists Airbus, Bosch, Dyson, Honeywell, Intel, NASA, Rolls-Royce and Siemens as users [P](https://alistairmavin.com/ears/), a self-reported claim. AWS Kiro writes `requirements.md` acceptance criteria in EARS ("WHEN [condition/event] THE SYSTEM SHALL [expected behavior]") [P](https://kiro.dev/docs/specs/feature-specs/). It also "extracts properties from your EARS-formatted requirements" and generates property-based tests from them [P](https://kiro.dev/docs/specs/correctness/).
- **Agent mapping:** Each requirement becomes one trigger plus one response, which maps directly to one test. The "If/then" pattern forces the agent to write down unwanted-behaviour handling instead of guessing it.
- **Related:** ISO/IEC/IEEE 29148:2018 (successor to IEEE 830) lists the qualities each requirement needs: necessary, appropriate, unambiguous, complete, singular, feasible, verifiable, correct, conforming [S](https://www.iso.org/standard/72089.html). The INCOSE *Guide to Writing Requirements* gives the same nine as C1–C9 (C1 Necessary … C9 Conforming), saying it draws "together advice from existing standards such as ISO 29148" [P] (v2.1, INCOSE-TP-2010-006-02.1, 2017, and the v4 summary sheet, 2023; local copies `sources/INCOSE-GtWR-v2.1-2017.pdf`, `sources/INCOSE-GtWR-v4-summary-2023.pdf`). The 29148 text itself is still [S]. INCOSE also quotes 29148's typical functional-requirement form, "When <condition clause>, the <subject clause> shall <action verb clause> <object clause>", the same shape as EARS [P via INCOSE].
- **Relevance:** high. **Cost:** low.

### 2.2 DO-178C traceability and structural coverage (MC/DC)
- **What:** Airborne software certification guidance. Needs bidirectional traces across:
  - system requirements ↔ high-level requirements ↔ low-level requirements ↔ source code ↔ tests ↔ test results.
  - Forward: every requirement reaches code and tests. Backward: every line of code traces to a requirement, with no orphan code.
  - Coverage rises with assurance level, reaching MC/DC at Level A.
  - The trace data is itself certification evidence [S](https://en.wikipedia.org/wiki/DO-178C). The RTCA text is paywalled ($); Annex A table-level detail is [U].
- **Origin:** RTCA DO-178 (1982); DO-178B (1992) [U for these two dates]. FAA AC 20-115D recognizes "RTCA DO-178C … dated December 13, 2011", plus the supplements DO-330 (tool qualification), DO-331 (model-based), DO-332 (object-oriented) and DO-333 (formal methods) [P](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf).
- **MC/DC:** Each condition in a decision must be shown to independently affect the outcome. NASA/TM-2001-210876 (Hayhurst, Veerhusen, Chilenski, Rierson, May 2001) is the standard tutorial and gives a five-step manual assessment for DO-178B Level A [P](https://ntrs.nasa.gov/citations/20010057789).
- **NASA counterpart:** NPR 7150.2D SWE-052 requires bidirectional traceability between:
  - higher-level and software requirements;
  - software requirements and hazards;
  - software requirements and design;
  - design and code;
  - software requirements and verification;
  - software requirements and non-conformances [P](https://swehb.nasa.gov/x/moHeB) (NASA SWE Handbook).
  - Which links apply depends on software class (A–C, D, F). An older revision said "test procedures" where 7150.2D says "verification(s)".
- **Track record:** Mandatory practice for certified civil avionics for 40 years.
- **Agent mapping:**
  - Every agent change cites a requirement ID: in the commit trailer, PR body or task file.
  - Tests name the requirement they verify.
  - A reviewer agent checks both directions: requirements with no test, and diffs with no requirement (the "orphan code" scope-creep detector).
  - On critical branches, MC/DC is a concrete, tool-measurable bar to replace "add tests".
- **Relevance:** high. **Cost:** med (an ID convention plus a checker); MC/DC tooling is high.

### 2.3 Design by Contract
- **What:** Routines carry preconditions, postconditions and class invariants as executable assertions. These define the client/supplier obligations.
- **Origin:** Bertrand Meyer, Eiffel. "Applying Design by Contract", *IEEE Computer*, Oct 1992, pp. 40–51 [P](https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf). It defines reliability as "the combination of correctness and robustness or, more prosaically, as the absence of bugs".
- **Track record:** Native in Eiffel and Ada 2012. No outcome numbers found [U].
- **Agent mapping:** Contracts are machine-checked specs that live in the code, so an agent can neither drop them from context nor misread them. Agent tool definitions are contracts too: precondition = input schema, postcondition = output schema plus side effects. Have agents add assertions before refactoring.
- **Relevance:** med. **Cost:** low.

### 2.4 Formal specification: TLA+ (Z notation in the appendix)
- **What:** Specifies the set of legal system behaviors in set theory and temporal logic, then model-checks it (TLC).
- **Track record:** AWS has used TLA+ since 2011 [P](https://6826.csail.mit.edu/2019/papers/formal-methods-amazon.pdf):
  - 7 teams.
  - Bugs found in S3, DynamoDB, EBS and other systems; one bug needed a 35-step trace.
  - "In every case TLA+ has added significant value."
  - Engineers learned it "in 2 to 3 weeks". CACM 58(4), 2015.
- **Agent mapping:** LLMs can draft TLA+/PlusCal for concurrency-heavy designs, and the model checker supplies ground truth the LLM cannot fake. Use it for multi-agent coordination protocols such as locks, handoffs and retries.
- **Relevance:** med (high for distributed and agent-coordination code). **Cost:** high.

### 2.5 Typed, modular documentation: S1000D and DITA
- **What:**
  - S1000D: documentation as data modules, each "a standalone unit of information", stored in and retrieved from a Common Source Data Base (CSDB) by a unique data module code [P](https://www.s-series.org/s1000d/about-s1000d/).
  - DITA: typed topics "such as task, concept, or reference" assembled by maps [P](https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/archSpec/base/topicover.html). The technical-content spec also defines glossary-entry and troubleshooting topic types [P] (DITA 1.3 Part 2 PDF; local copy `sources/dita-v1.3-os-part2-tech-content.pdf`).
- **Origin:** S1000D: AECMA/ASD work began 1984, first issue 1989; now ASD, AIA and ATA [S]. DITA: IBM, then an OASIS standard in 2005; DITA 1.3 is current [S].
- **Track record:** S1000D is the mandated documentation format on many defense and aerospace programs [S]. Adoption numbers are [U].
- **Agent mapping:** This is "skills" architecture under another name. Use one self-contained module per topic, typed as concept, task or reference, loaded on demand. Do not mix procedure with explanation, so the agent loads only the task module when acting. Write each module to stand alone, because RAG retrieves chunks without their neighbours.
- **Relevance:** med. **Cost:** med (adopt the typing discipline, not the XML).

### 2.6 NASA/JPL Power of 10
- **What:** Ten strict coding rules for C safety-critical code [P](https://spinroot.com/gerard/pdf/P10.pdf):
  - no recursion or goto;
  - fixed loop bounds;
  - no dynamic allocation after initialization;
  - short functions;
  - assertions;
  - minimal scope;
  - check return values;
  - limited preprocessor and pointers;
  - all warnings on, with analyzers.
- **Origin:** Gerard Holzmann, NASA/JPL Laboratory for Reliable Software; *IEEE Computer*, 2006.
- **Core argument:** Existing guidelines have "well over a hundred rules" and "little effect". A useful set "has to be small", easy to remember, and "specific enough that it can be checked mechanically" [P](https://spinroot.com/gerard/pdf/P10.pdf).
- **Agent mapping:** The meta-rule is the gem. It applies directly to CLAUDE.md and rules files: cap them at about ten, and make each one checkable by a hook or linter, or drop it. The rule-level ideas also carry over: bounded loops become bounded agent turns and retries, and checked return values become no silent tool-failure swallowing.
- **Relevance:** high. **Cost:** low.

## 3. Communication and handoff

### 3.1 Commander's intent / mission command
- **What:** Intent is "a clear and concise expression of the purpose of the operation and the desired military end state" that lets subordinates "act to achieve the commander's desired results without further orders, even when the operation does not unfold as planned" [P](https://armypubs.army.mil/) (ADP 6-0, 31 Jul 2019, para 1-45 and glossary, quoting JP 3-0; local copy `sources/ADP-6-0-2019.pdf`). It goes in the OPORD execution paragraph as purpose, key tasks and end state [S]. Older doctrine (FM 100-5, 1993) adds that it must be understood "two echelons below" [S](https://apps.dtic.mil/sti/tr/pdf/ADA392585.pdf) (quote confirmed in that paper, Straight, *Airpower Journal* Spring 1996, quoting FM 100-5; local copy `sources/ADA392585.pdf`; FM 100-5 itself not read).
- **Origin:** Prussian *Auftragstaktik*; US Army doctrine since the 1980s [U].
- **Agent mapping:** Most subagent prompts are step lists. When step 3 fails, the agent has nothing to reason from. Give each prompt a three-part intent block: **Purpose** (why), **Key tasks**, **End state** (done = …). The agent can then adapt within the intent instead of stopping or improvising off-goal.
- **Relevance:** high. **Cost:** trivial.

### 3.2 Readback and three-way communication
- **What:** The receiver repeats safety-critical instructions, and the sender checks the readback ("hearback") and corrects it.
- **Sources:**
  - US primary: FAA Order JO 7110.65, para 2-4-3 "Pilot Acknowledgment/Read Back". It tells controllers: "Ensure that items read back are correct"; ensure the read back of hold-short instructions; ensure pilots use call signs in any read back [P](https://www.faa.gov/air_traffic/publications/atpubs/atc_html/chap2_section_4.html).
  - PANS-ATM (Doc 4444, 16th ed. 2016) §4.5.7.5.1: "The flight crew shall read back to the air traffic controller safety-related parts of ATC clearances and instructions which are transmitted by voice", always including route clearances and instructions to enter, land on, take off from, hold short of, cross, taxi and backtrack on a runway [P] (local copy `sources/ICAO-Doc-4444-16ed-2016.pdf`). Annex 11 §3.7.3 carries the same requirement [S](https://skybrary.aero/index.php/Read-back/hear-back).
  - Doc 4444 §4.5.7.5.2: "The controller shall listen to the readback to ascertain that the clearance or instruction has been correctly acknowledged by the flight crew and shall take immediate action to correct any discrepancies revealed by the readback" [P].
  - Nuclear/DOE equivalent, DOE-HDBK-1028-2009 vol. 2 [P](https://www.energy.gov/sites/default/files/2026-04/1028-2009_Volume%202.pdf):
    - **Three-way communication:** the sender states the message; the receiver "repeats back the message in a paraphrased form", restating equipment-related information "exactly as spoken"; the sender confirms or corrects. The sender "is responsible for verifying that the receiver understands".
    - It is recommended for equipment operations, procedure steps and task assignments that affect safety.
    - **STAR:** "Stop, Think, Act, Review": "Pause before performing critical activities."
- **Track record:** Mandated worldwide in civil aviation. Studies quantifying the effect were not checked [U].
- **Agent mapping:** Before a long or destructive task, the agent restates the goal, scope, constraints and done-criteria in 3–5 lines, and the orchestrator or user checks that restatement. As with ICAO, apply it only to safety-relevant parts (destructive operations, scope, success criteria) to avoid ceremony. STAR (Stop-Think-Act-Review) maps to a pre-tool-call self-check on destructive commands.
- **Relevance:** high. **Cost:** low.

### 3.3 Structured handoffs: SBAR and I-PASS
- **SBAR:** Situation, Background, Assessment, Recommendation.
  - IHI credits it to "Michael Leonard, MD … along with colleagues Doug Bonacum and Suzanne Graham at Kaiser Permanente of Colorado" [P](https://www.ihi.org/library/tools/sbar-tool-situation-background-assessment-recommendation).
  - Their paper, Leonard, Graham & Bonacum, *Qual Saf Health Care* 2004;13(Suppl 1):i85–90, borrows "standardised tools and behaviours" from commercial aviation [P](https://pmc.ncbi.nlm.nih.gov/articles/PMC1765783/) (abstract).
  - The widely repeated **US Navy nuclear-submarine origin is [U]**. Neither IHI's page nor the full text of Leonard 2004 mentions the Navy or submarines (full text checked 2026-10-04, local copy `sources/Leonard-2004-SBAR.pdf`).
- **I-PASS:** **I**llness severity, **P**atient summary, **A**ction list, **S**ituation awareness and contingency planning, **S**ynthesis by receiver.
- **I-PASS track record:** Starmer et al., "Changes in medical errors after implementation of a handoff program", *NEJM* 2014;371:1803–12; PMID 25372088 [P](https://pubmed.ncbi.nlm.nih.gov/25372088/) (abstract via NCBI E-utilities):
  - Prospective pre/post intervention study, not an RCT. 9 hospitals, 10,740 admissions.
  - Medical errors −23%: 24.5 → 18.8 per 100 admissions (P<0.001).
  - Preventable adverse events −30%: 4.7 → 3.3 per 100 admissions (P<0.001).
  - Significant at 6 of 9 sites.
  - Oral handoff duration unchanged: 2.4 vs 2.5 min per patient.
- **Agent mapping:** Use I-PASS as the subagent return template:
  - Severity / status: done, partial or blocked.
  - Summary.
  - Action list: what is left.
  - Contingencies: "if X fails, do Y".
  - Synthesis by receiver: the parent restates the result before acting on it. This is readback applied to the handoff.
  - SBAR fits escalations to the user: the A and R fields force the agent to commit to an assessment and a recommendation instead of dumping data.
- **Relevance:** high. **Cost:** low.

### 3.4 Incident Command System (ICS / NIMS)
- **What:** A standard incident organization:
  - Modular hierarchy and unified command.
  - Span of control: NIMS doctrine (2017) says "The optimal span of control for incident management is one supervisor to five subordinates", and that "The 1:5 ratio is a guideline" [P](https://www.fema.gov/sites/default/files/2020-07/fema_nims_doctrine-2017.pdf). The "3–7" range comes from FEMA training [S](https://emilms.fema.gov/is_0362a/groups/103.html); the IS-200 course page now returns 404.
  - Standard forms, for example ICS 214 Activity Log: "Records details of notable activities at any ICS level", a "reference for any After Action Report" [P](https://training.fema.gov/emiweb/is/icsresource/assets/ics%20forms%20descriptions.pdf).
- **Origin:** FIRESCOPE work "began in the 1970s" [P](https://www.fema.gov/sites/default/files/2020-07/fema_nims_doctrine-2017.pdf); the 1970 California wildfire trigger is [S]. Now NIMS, the US national standard.
- **Track record:** Mandated nationally for US incident response for decades. No quantitative outcome data found [U].
- **Agent mapping:** The closest existing analog to multi-agent orchestration:
  - Cap each orchestrator at about 5 direct subagents and add a layer beyond that.
  - One commander owns the overall objective.
  - Every agent appends to an ICS-214-style activity log (time, action, result) that later feeds the AAR (§5.2).
- **Relevance:** high. **Cost:** low.

## 4. Verification and safety

### 4.1 Checklists: Degani & Wiener; WHO Surgical Safety Checklist
- **What:** Short, ordered lists run at defined pause points, either read-do or do-confirm.
- **Degani & Wiener:** *Human Factors of Flight-Deck Checklists: The Normal Checklist*, NASA CR-177549 (San Jose State and University of Miami; NTRS date 1 May 1991). Covers checklist functions, format, length, the effect of production pressure, and ends with "a list of design guidelines for normal checklists" [P](https://ntrs.nasa.gov/citations/19910017830).
- **WHO:** 19-item checklist. Haynes et al., *NEJM* 2009;360:491–9; PMID 19144931 [P](https://pubmed.ncbi.nlm.nih.gov/19144931/) (abstract via NCBI E-utilities):
  - Pre/post study; 8 hospitals in 8 cities; 3,733 patients before, 3,955 after; noncardiac surgery. NEJM's own slide set for the paper confirms: "19-item surgical safety checklist", "eight hospitals", patients "at least 16 years of age who were undergoing noncardiac surgery", and the results were "associated with" better outcomes [P] (local copy `sources/Haynes-2009-NEJM-slides.ppt`; the tables are images and weren't read).
  - Deaths 1.5% → 0.8% (P=0.003).
  - Inpatient complications 11.0% → 7.0% (P<0.001).
  - The authors write "associated with", not caused.
  - WHO itself states a >30% reduction in complications and mortality, with completion in under 2 minutes [P](https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery).
- **Agent mapping:**
  - Checklists suit LLMs because they are short, ordered and binary.
  - Put one at each pause point: pre-edit (read the code?), pre-commit (tests run?), pre-handoff (I-PASS fields filled?).
  - Keep to killer items only; Degani & Wiener's length/production-pressure point applies to context budget.
  - Do-confirm beats read-do for capable agents.
  - The WHO checklist also has a "team introduction" item: "Confirm all team members have introduced themselves by name and role" (Before skin incision) [P] (local copy `sources/WHO-Surgical-Safety-Checklist.pdf`). It maps to agents confirming role and scope.
- **Relevance:** high. **Cost:** low.

### 4.2 Inspections: Fagan; Cleanroom
- **Fagan:** Formal design and code inspections with defined roles (moderator, reader, author, tester), entry/exit criteria and defect data. "Design and code inspections to reduce errors in program development", *IBM Systems Journal* 15(3), 1976 [P](https://www.ida.liu.se/~TDDC90/labs/lab-papers/fagan76.pdf). The paper reports:
  - A 23% coding-productivity gain.
  - 38% fewer errors/KLOC than a walk-through sample.
  - "inspection error detection efficiency of 82 percent".
  - 25% programmer-resource saving on one project [P].
  - It also has a rule: if more than 5% of the material was reworked, reinspect 100% [P].
- **Cleanroom:** Box-structure specification, correctness verification instead of unit debugging, and statistical usage testing. Linger, "Cleanroom Software Engineering for Zero-Defect Software" (IBM, 1993):
  - IBM flight-control project: 33 KLOC, 2.3 errors/KLOC "with no prior execution or debugging".
  - About 0.5 MLOC across projects at 0–5.1 errors/KLOC (average 3.3), against traditional 30–50 errors/KLOC [P](https://userweb.cs.txstate.edu/~rp31/papersSP/LingerCleanroom1993.pdf).
- **Agent mapping:**
  - Run review agents as Fagan roles with entry criteria (diff compiles, tests listed) and exit criteria (all findings resolved), and record defect classes over time.
  - Adopt the >5%-rework → full-reinspection rule for agent fix loops.
  - From Cleanroom, separate writer and verifier: the agent that wrote the code does not certify it.
- **Relevance:** high. **Cost:** med.

### 4.3 Sterile cockpit rule
- **What:** "No flight crewmember may engage in … any activity during a critical phase of flight which could distract". Critical phases are taxi, takeoff, landing and all flight below 10,000 ft except cruise [P](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-G/part-121/subpart-T/section-121.542) (14 CFR 121.542, text via the eCFR API).
- **Origin:** Source note "46 FR 5502, Jan. 19, 1981", amended by Amdt. 121-369 (79 FR 8263, 2014) [P] (eCFR).
- **Agent mapping:** Define critical phases (migrations, force-pushes, production deploys, destructive file operations). During them, the agent takes no side quests, no refactors and no opportunistic cleanups, and the context holds only the task. This is the surgical-changes rule tied to phase instead of to the task.
- **Relevance:** med. **Cost:** trivial.

### 4.4 Postel's robustness principle and RFC 9413
- **What:** Postel's wording changed over time:
  - RFC 760 (IP, Jan 1980): "an implementation should be conservative in its sending behavior, and liberal in its receiving behavior" [P](https://www.rfc-editor.org/rfc/rfc760).
  - RFC 761 (TCP, Jan 1980): "be conservative in what you do, be liberal in what you accept from others" [P](https://www.rfc-editor.org/rfc/rfc761).
  - The popular "…conservative in what you send" form appears in RFC 1122 (1989) [P](https://www.rfc-editor.org/rfc/rfc1122).
- **The critique:** IAB RFC 9413, *Maintaining Robust Protocols* (Informational, 2023). Tolerating faulty input causes "protocol decay" and bug-for-bug compatibility. It recommends active maintenance and "virtuous intolerance": implementations "generate fatal errors for unspecified conditions" [P](https://www.rfc-editor.org/rfc/rfc9413).
- **Agent mapping:** LLMs are maximally "liberal in what they accept". They paper over malformed tool output, ambiguous specs and failing commands, and continue. RFC 9413 is the correction: validate at boundaries and fail loudly on unspecified states. This matches the `failure-evidence` and engineering-discipline §5 rules already in this repo's config.
- **Relevance:** high. **Cost:** trivial.

### 4.5 Supervision trees / "let it crash" (Erlang/OTP)
- **What:** Processes do not defend against every error. They crash, and a supervisor restarts them under a declared strategy. Supervisors form a tree.
- **Origin:** Ericsson research from 1981. Joe Armstrong, PhD thesis *Making reliable distributed systems in the presence of software errors*, KTH 2003 [P](https://erlang.org/download/armstrong_thesis_2003.pdf).
- **Track record:** Ericsson AXD301 ATM switch, which at the time of writing had "over 1.7 million lines of Erlang code" [P].
- **The often-quoted "nine nines" (99.9999999%) is weak evidence, by the thesis's own account.** It came from "a power-point presentation showing some figures claiming that a major customer had run an 11 node system with a 99.9999999% reliability, though how these figure had been obtained was not documented" [P]. Do not cite it as a measured result.
- **Agent mapping:** Do not let a subagent retry forever or improvise recovery. Let it fail fast with a structured error. The orchestrator then applies a declared restart policy: retry once, then escalate, with a max-restart intensity. Combine with jidoka (§5.1).
- **Relevance:** high. **Cost:** med.

## 5. Process and learning

### 5.1 Toyota Production System and kaizen
- **What:** "complete elimination of waste in pursuit of the most efficient methods" [P](https://global.toyota/en/company/vision-and-philosophy/production-system/). Two pillars:
  - **Jidoka:** "when an abnormality occurs … the machine or equipment can detect the abnormality and stop automatically"; the andon board signals it [P].
  - **Just-in-time:** "making only what is needed, when it is needed, and in the amount needed" [P].
- **Supporting practices:**
  - **Standardized work:** the baseline that kaizen improves; then remove muda, mura and muri (waste, unevenness, overburden) [P].
  - **Kaizen:** "all employees implement daily incremental kaizen" [P].
  - **Ohno's seven wastes:** overproduction, waiting, conveyance, processing, inventory, motion, correction (rework); overproduction is "the worst" because it causes the others [S](https://www.lean.org/lexicon-terms/seven-wastes/) (Lean Enterprise Institute lexicon, read; not Ohno's text).
  - **Poka-yoke:** Shingo, *Zero Quality Control: Source Inspection and the Poka-yoke System*, 1986; 112 low-cost devices [S](https://www.routledge.com/Zero-Quality-Control-Source-Inspection-and-the-Poka-yoke-System/Shingo/p/book/9780915299072).
  - **Kanban/WIP limits, heijunka (levelling), genchi genbutsu (go and see):** These terms are not on Toyota's TPS page [P]. Their source is Ohno's book, not read [U].
  - The book: *Toyota Production System: Beyond Large-Scale Production* "first appeared in Japan in May 1978"; English edition Productivity Press 1988 [P](https://www.routledge.com/9780915299140) (publisher record).
- **Origin:** Sakichi Toyoda's self-stopping loom (jidoka) and Kiichiro Toyoda (JIT) [P]. Toyota's page says Taiichi Ohno (1912–1990) "built the foundation … by helping establish the Toyota Production System" [P]. The 1948–1970s date range is [U].
- **Agent mapping:**
  - **Jidoka/andon:** the agent stops and raises a flag on an anomaly (test fails unexpectedly, file differs from what was read, tool error) instead of pushing on. Hooks are the andon cord.
  - **Poka-yoke:** make the wrong action impossible rather than discouraged, using PreToolUse hooks, `--strict` types, deny-lists and read-before-edit guards. A hook beats a rule line.
  - **Standardized work → kaizen:** a skill or runbook is the written baseline. Improve it only from observed failures (§5.2), never by speculative additions.
  - **WIP limits:** cap parallel subagents. This agrees with ICS span of control.
  - **Seven wastes applied to tokens:**
    - overproduction = unrequested features and reports;
    - waiting = serial tool calls that could run in parallel;
    - transport = re-reading files into context;
    - over-processing = gold-plating;
    - inventory = stale context;
    - motion = search thrash;
    - defects = rework loops.
  - **Genchi genbutsu:** read the actual code and logs, not summaries of them.
- **Relevance:** high. **Cost:** low–med.

### 5.2 Lessons-learned loop: AAR, NASA LLIS / NPR 7120.6, ASRS
- **AAR (TC 25-20, *A Leader's Guide to After-Action Reviews*):** TC 25-20 (1993) defines the AAR as "a professional discussion of an event, focused on performance standards, that enables soldiers to discover for themselves what happened, why it happened, and how to sustain strengths and improve on weaknesses", and its discussion agenda runs from "what was supposed to happen" to "what happened" to "why it happened" [P] (local copy `sources/tc25-20.pdf`, via Wayback of the Air University mirror). The popular "four questions" with a fourth such as "What will we sustain or improve?" [S](https://www.gurteen.com/gurteen/gurteen.nsf/id/X00006F6A/) are a later paraphrase: TC 25-20 does not list them as four numbered questions. TC 25-20 has since been replaced by TC 7-0.1, *After Action Reviews* [S](https://www.army.mil/article/283214/tmd_publishes_training_circular_to_augment_fm_and_adp_7_0).
- **NASA:**
  - LLIS: "First established as a paper-based system in 1992 and operating as an automated web-based system since 1994" [P](https://www.oversight.gov/sites/default/files/oig-reports/IG-12-012.pdf) (NASA OIG IG-12-012; local copy `sources/IG-12-012.pdf`).
  - **NPR 7120.6**, as quoted in a NASA JSC presentation (PM Challenge 2012) [P](https://ntrs.nasa.gov/api/citations/20120000712/downloads/20120000712.pdf):
    - "Lesson recommendations shall be assessed for potential changes to policy, procedures, guidelines, technical standards, training … and infused back into the system via existing corrective action systems."
    - It requires Center lessons-learned committees and "Closed-loop infusion of lessons learned recommendations into Center and HQ documentation and training."
    - The NODIS text itself returned "Document is Unavailable".
  - **LLIS record fields** [P](https://llis.nasa.gov/) (from the field labels in the llis.nasa.gov app source, `assets/llis.js`): **Abstract**, **Driving Event**, **Lesson(s) Learned**, **Recommendation(s)**, **Evidence of Recurrence Control Effectiveness**.
- **Example (primary):** Mars Climate Orbiter Mishap Investigation Board, Phase I (10 Nov 1999). Root cause: thruster performance data delivered "in English units instead of metric units". The impulse file was in lb-s instead of the "specified and expected" N-s, a factor of 4.45 [P](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf). The interface spec existed and was not verified, which is a traceability failure (§2.2).
- **ASRS:**
  - Started 15 Apr 1976 under an FAA–NASA agreement, after TWA 514.
  - Voluntary, confidential, non-punitive and independent.
  - More than 10,000 reports/month, 2.3M+ total [P](https://asrs.arc.nasa.gov/publications/callback/cb_555.html).
- **Agent mapping:**
  - Keep a structured `lessons.md` or YAML whose fields mirror LLIS: driving event, lesson, recommendation, target (which rule, skill or hook to change), and evidence of recurrence control (did the fix stop it happening again?). The last field is LLIS's best idea and the one most often skipped.
  - A lesson is closed only when its recommendation lands in its single source of truth: a CLAUDE.md rule, skill or hook. This is NPR 7120.6's "infusion" step.
  - Non-punitive (ASRS) for agents means logging near-misses too, not just failures.
- **Relevance:** high. **Cost:** low.

### 5.3 ITIL: incident, problem and change management; known-error DB
- **What:**
  - **Incident:** restore service fast.
  - **Problem:** "A cause, or potential cause, of one or more incidents" [P] (ITIL 4 Foundation glossary; local copy `sources/ITIL4-Foundation.pdf`). Its purpose, per PeopleCert (the ITIL owner): "reduce the likelihood and impact of incidents by identifying actual and potential causes of incidents and managing workarounds and known errors" [P](https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil4-practices-problem-management-3688).
  - **Known error:** "A problem that has been analysed but has not been resolved" [P] (ITIL 4 Foundation glossary). A known-error database holds these with their workarounds [S].
  - **Change enablement:** risk-assessed approval of changes [S].
- **Origin:** UK CCTA, 1989; CCTA merged into OGC in 2001; AXELOS; ITIL 4 in 2019; owned by PeopleCert since 2021 [S](https://wiki.en.it-processmaps.com/index.php/About_ITIL). The official books are paywalled [U].
- **Track record:** The de facto IT service management framework. Outcome studies not checked [U].
- **Agent mapping:**
  - Separate incident from problem: an agent's quick fix restores, a later problem record finds the root cause.
  - A KEDB of symptom → cause → workaround is cheap agent memory; grep it before debugging.
  - Change enablement maps to approval gates scaled by risk: standard changes pre-approved, normal changes reviewed, emergency changes logged.
- **Relevance:** med–high. **Cost:** med.

### 5.4 Unix philosophy
- **What:** From the 1978 foreword [P](https://archive.org/stream/bstj57-6-1899/bstj57-6-1899_djvu.txt):
  - "Make each program do one thing well."
  - "Expect the output of every program to become the input to another, as yet unknown, program. Don't clutter output with extraneous information."
  - Try designs early and throw away clumsy parts.
  - "Use tools in preference to unskilled help."
- **Origin:** McIlroy, Pinson and Tague, foreword, *BSTJ* 57(6), July–Aug 1978 [P].
- **Agent mapping:** Small single-purpose skills and tools. Machine-parseable, non-chatty tool output, because the agent is the "unknown program" downstream. Prefer building a tool (script or hook) over spending agent turns on repetitive work.
- **Relevance:** high. **Cost:** trivial.

---

## Appendix: Tier 2 (one line each)

Marker after each link: [P] read, [S] secondary only, [U] unverified or no fetch.

| Item | Year, origin | Source | Agent mapping |
|---|---|---|---|
| IEEE 830 → ISO/IEC/IEEE 29148 | 1984/1998 → 2011/2018 | [iso.org](https://www.iso.org/standard/72089.html) [S] | requirement-quality review checklist (see §2.1) |
| MIL-STD-498 + DIDs | DoD 1994 | [everyspec](https://everyspec.com/) [U] | Data Item Descriptions = fixed templates per deliverable (SRS, SDD, STR) for agent outputs |
| NASA-STD-8739.8 | NASA software assurance | [U] | independent assurance role ≠ developer agent |
| MISRA C | MISRA 1998 | [misra.org.uk](https://misra.org.uk/) [U] | decidable vs undecidable rule classes help decide which agent rules a linter can enforce |
| Information Mapping | Robert Horn 1960s–70s | [U] | chunking and labelling by information type (procedure, concept, …), like DITA |
| Z notation | Abrial/Oxford 1970s–80s | [U] | schemas for state + operations; TLA+ is more practical today |
| Hoare logic | Hoare 1969, CACM | [doi 10.1145/363235.363259](https://doi.org/10.1145/363235.363259) [U] | {P} C {Q} = the theory behind DbC and agent pre/post-conditions |
| Parnas information hiding | CACM 1972 | [doi 10.1145/361598.361623](https://doi.org/10.1145/361598.361623) [U] | split modules by the design decision they hide; agent-navigable boundaries |
| Literate programming | Knuth 1984 | [doi 10.1093/comjnl/27.2.97](https://doi.org/10.1093/comjnl/27.2.97) [U] | explanation-first source; good for LLM context |
| 4+1 architecture views | Kruchten, IEEE Software 1995 | [U] | give agents the view they need (logical, process, deployment) rather than everything |
| IEEE 1362 ConOps / ICDs | IEEE 1998; aerospace | [U] | Interface Control Document = contract between agent-owned components |
| End-to-end argument | Saltzer, Reed, Clark, ACM TOCS 1984 | [mit.edu](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.txt) [P] | verify at the endpoint (run the tests); middle-layer checks don't replace it |
| Conway's law | Conway 1968 | [melconway.com](http://www.melconway.com/Home/Committees_Paper.html) [U] | agent topology shapes code topology; design the agent org on purpose |
| Brooks's law | *Mythical Man-Month* 1975 | book [U] | n(n−1)/2 channels: more parallel agents ≠ faster |
| Gall's law | *Systemantics* 1975 | book [U] | grow agent systems from a working simple one |
| Skunk Works 14 rules / KISS | Kelly Johnson, Lockheed | [U] | small team, few reports, fast decisions |
| Two-person rule | US nuclear weapons | [U] | destructive ops need a second agent or human sign-off |
| Lockout/tagout | OSHA 29 CFR 1910.147 | [osha.gov](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) [P] | file/branch locks owned by one agent; only the owner removes them |
| Permit-to-work | process industry | [U] | time-boxed scoped permission grants for risky tool use |
| CRM | NASA/industry workshop 1979, NASA CP-2120 (1980) | [ntrs](https://ntrs.nasa.gov/citations/19800013796) [P] | any agent may challenge the lead; assertiveness over authority gradient |
| ICAO phraseology (Doc 9432), NATO alphabet, prowords, Q-codes, IMO SMCP (2001) | aviation, military, maritime | [U] | closed vocabularies for inter-agent status messages (ACK, NACK, WILCO, SAY AGAIN) |
| NOTAM/METAR, 9-line MEDEVAC, SALUTE, METHANE | aviation, military, UK emergency | [U] | fixed-field, ordered reports: the shape structured agent outputs should take |
| Basic English (Ogden 1930), Attempto, Caterpillar TE | controlled languages | [U] | see STE100 note: one-line prompt likely enough |
| DOE HPI tools (STAR, peer check, pre-job brief, questioning attitude) | DOE-HDBK-1028-2009 | [energy.gov vol. 2](https://www.energy.gov/sites/default/files/2026-04/1028-2009_Volume%202.pdf) [P] (STAR, three-way, phonetic alphabet) | pre-job brief = plan restatement; questioning attitude = stop when unsure |
| Pointing-and-calling (shisa kanko) | Japanese railways | [U] | agent states the target out loud ("deleting X in repo Y") before a destructive call |
| Nuclear shift turnover | INPO/NRC | [U] | session-end handoff note (see I-PASS) |
| FMEA | MIL-P-1629, 1949 | [U] | per-component "how can this agent step fail, effect, detection" table before automating |
| Fault Tree Analysis | Bell Labs 1962 (Minuteman) | [U] | top-down: "agent deleted prod data" → AND/OR causes → guards |
| HAZOP | ICI 1960s | [U] | guide words (NO, MORE, LESS, REVERSE) applied to each agent step |
| STAMP/STPA | Leveson 2004/2011; handbook 2018 | [STPA Handbook](https://www.flighttestsafety.org/images/STPA_Handbook.pdf) [S] | model orchestrator ↔ agent ↔ tools as a control structure; enumerate unsafe control actions |
| Swiss cheese model / just culture | Reason 1990 | book [U] | layered guards (prompt, hook, review, test); no single layer trusted |
| Defense in depth | IAEA INSAG-10 (1996) | [U] | same as above, nuclear framing |
| Safety cases / GSN | Kelly 1998 | [U] | claim → argument → evidence structure for "this change is safe" PR descriptions |
| N-version programming and its critique | Avizienis 1977/85; Knight & Leveson 1986 | [KTH copy](https://www.kth.se/social/files/564df871f2765419e306178d/KnightLeveson.pdf) [P] (abstract) | 27 independent versions still failed together far more than chance predicts; same-model LLM ensembles/judges likely share errors, so diversify models and prompts |
| IEC 61508 / ISO 26262 | 1998 / 2011 | [U] | safety integrity levels: scale agent rigor to the risk class |
| A3 / 5 Whys | Toyota | [U] | one-page problem report; 5 Whys is weak alone (single causal chain), pair with fault trees |
| Blameless postmortem | SRE practice | [U] | see §5.2 |
| PDCA / SPC | Shewhart 1939, Deming | [U] | kaizen loop; control charts for agent eval metrics over time |
| OODA | Boyd | [U] | the agent loop; little actionable beyond ReAct |
| Pre-mortem | Klein, HBR Sep 2007 | [hbr.org](https://hbr.org/2007/09/performing-a-project-premortem) [S] | before a plan runs: "assume it failed; why?" (a cheap extra prompt) |
| Red teaming | UK MoD / US Army UFMCS | [U] | adversarial reviewer agent with a separate prompt |
| Delphi method | RAND 1950s | [rand.org](https://www.rand.org/topics/delphi-method.html) [U] | anonymous multi-round ensemble, then aggregate; but see Knight & Leveson |
| Kepner-Tregoe problem analysis | 1958/1965 | [U] | IS / IS-NOT spec of a bug before hypothesizing; a strong debugging protocol |
| Ford 8D, Six Sigma DMAIC | 1987; Motorola 1986 | [U] | heavier versions of AAR/PDCA |
| Theory of Constraints | Goldratt 1984 | [U] | optimize the bottleneck (usually human review), not agent speed |
| TRIZ | Altshuller 1946+ | [U] | low; pruned to a mention |

**Pruned:** Six Sigma and TRIZ in detail; IEC 61508/26262 beyond one row; Information Mapping (superseded by DITA for this purpose).

## Top 10 to adopt now

Ranked by relevance ÷ cost, with one concrete application each.

1. **RFC 2119/8174 keywords:** Rewrite CLAUDE.md and rules with uppercase MUST / SHOULD / MAY only, and add one line: "Keywords per BCP 14; lowercase is plain English."
2. **Commander's intent:** Every subagent prompt opens with `Purpose / Key tasks / End state (done = …)`, ahead of any step list.
3. **Readback (ICAO / three-way):** For destructive or multi-hour tasks, the agent first restates scope, constraints and done-criteria in at most 5 lines, and the parent checks them before the "go".
4. **I-PASS hand-back:** Subagent reports use `Status / Summary / Remaining actions / If-X-then-Y / Evidence`. The parent writes a one-line synthesis before acting.
5. **Jidoka + poka-yoke (TPS):** Turn the top recurring agent mistakes into PreToolUse/PostToolUse hooks that block or stop, instead of rule lines. Any unexpected test or tool failure → stop and report, with no workaround.
6. **Power of 10 meta-rule:** Cap each rules file at about 10 items. Each item names its enforcement (hook, linter or test), or gets demoted to advice.
7. **EARS acceptance criteria:** Specs and issues handed to agents state behaviour as `When <trigger>, the <system> shall <response>`, plus `If <bad input>, then …`. Each clause becomes one test.
8. **DO-178C-lite traceability:**
   - Requirement IDs in specs.
   - A `Req: R-12` trailer on agent commits.
   - Tests named after requirement IDs.
   - A reviewer check for requirements with no test and diffs with no requirement.
9. **Lessons loop (AAR + NPR 7120.6 infusion, LLIS fields):** A `lessons.yaml` with `driving-event / expected / actual / why / recommendation / fix-target / recurrence-check`. A lesson is closed only when the fix lands in a rule, skill or hook.
10. **Checklists at pause points (Degani & Wiener, WHO):** Three do-confirm checklists of at most 7 killer items each: pre-edit, pre-commit, pre-handoff.

Honourable mentions:
- **ICS span of control:** at most about 5 subagents per orchestrator, with an activity log per agent.
- **RFC 9413 "virtuous intolerance":** already in the existing failure-evidence rule.
- **Knight & Leveson:** do not trust same-model self-consistency as independent verification.

## Unverified / caveats

Status after the second pass (2026-10-03).

- **Moved to [P] in the second pass:**
  - WHO checklist (Haynes 2009) and I-PASS (Starmer 2014) abstracts via NCBI E-utilities.
  - FAA AC 20-115D.
  - AR 25-50 para 1-38, including BLUF, active voice and the 15-word average.
  - FAA JO 7110.65 §2-4-3 readback.
  - 14 CFR 121.542 and its 1981 origin (46 FR 5502).
  - RFC 760/761/1122 Postel wording.
  - Armstrong thesis, including the nine-nines caveat.
  - Kiro EARS (two docs pages).
  - LLIS record fields; NPR 7120.6 infusion (NASA JSC NTRS slides).
  - DOE-HDBK-1028 vol. 2 (STAR, three-way communication).
  - NIMS 2017 span of control (1:5) and ICS 214.
  - SBAR attribution (IHI page, Leonard 2004 abstract).
  - ITIL problem-management purpose (PeopleCert).
  - Ohno 1978 book (publisher record).
  - Meyer 1992, NPR 7150.2D SWE-052, S1000D, DITA, ASRS.
  - Appendix: Knight & Leveson, end-to-end, OSHA LOTO, CRM CP-2120.
- **Corrected in the second pass:**
  - ICS span of control: the doctrine says 1:5 as a guideline; "3–7" is training material only.
  - AXD301 nine nines: an undocumented customer claim, per Armstrong himself.
  - Postel's original wording differs from the popular "send" form.
  - Seven-wastes names now follow LEI (conveyance, processing, correction).
  - The SBAR submarine origin is unsupported by IHI.
  - 29148 list gained "appropriate".
  - The 15-word rule is now attributed to AR 25-50 itself.
- **Moved to [P] on 2026-10-04 (files supplied by the user, copies in `sources/`):**
  - ADP 6-0 (2019) intent definition, para 1-45.
  - ICAO Doc 4444 §4.5.7.5.1–2 readback and hearback.
  - ITIL 4 Foundation "problem" and "known error" definitions.
  - WHO checklist team-introduction item.
  - Leonard 2004 full text read: no Navy/submarine origin in it.
  - LLIS 1992 paper / 1994 web dates (NASA OIG IG-12-012, fetched with `bin/fetch-url`).
  - INCOSE GtWR C1–C9 (v2.1 and v4 summary) and Haynes 2009 design via NEJM slides (user-supplied). The S1000D file supplied was only Chapter 8.2.5 (SNS), with no origin dates.
  - TC 25-20 (1993) AAR definition and agenda; DITA 1.3 glossary and troubleshooting topic types (both via `bin/fetch-url`).
  - Not used: `DO-178C-vendor-ebook.pdf` is vendor material without Level A objective counts; the user's Haynes file is the 2-page supplementary appendix only.
- **Still [S], with the exact blocker:**
  - ISO/IEC/IEEE 29148 characteristics: paywalled (INCOSE GtWR C1–C9 is now [P]).
  - DO-178C Annex A tables, Level A objective counts and MC/DC-by-level detail: RTCA paywall.
  - Seven wastes: read at LEI, not in Ohno's text.
  - S1000D 1984/1989 dates.
- **Still [U]:**
  - SBAR's Navy submarine origin: neither IHI nor the Leonard 2004 full text mentions it.
  - Kanban, heijunka and genchi genbutsu sourcing; TPS 1948–70s dates (Ohno's book not read).
  - DO-178 (1982) and DO-178B (1992) dates.
  - Auftragstaktik history.
  - Most Tier 2 rows not listed above.
- **Transfer to LLM agents is untested by any source.** Every "Agent mapping" line is inference. Trial the top items like the STE100 note did.
