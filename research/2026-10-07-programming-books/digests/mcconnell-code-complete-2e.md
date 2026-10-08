# Digest: McConnell, Code Complete 2nd ed. (outside-model extract)

## 1. Identity

- **Identity:** Steve McConnell, *Code Complete*, 2nd ed., Microsoft Press, 2004. File `sources/mcconnell-code-complete-2e.pdf` (952 pages).
- **How this digest was made (README Deviations 2026-10-08T20:55):** not read by this run. The user chose to skip the reader and import a quote table from another model (ChatGPT): `sources/gpt-mcconnell-quotes.md` (59 quotes), with its earlier candidate list `sources/gpt-mcconnell-candidates.md`. The judge checked every quote against `sources/mcconnell-code-complete-2e.txt`; all 59 are real text.
  - `bin/quotecheck` on the table: 32 ok, 11 fuzzy (PDF layout), 4 moved, 3 missing, 9 uncited.
  - The 3 missing quotes are sentences split by margin notes ("KEY POINT", "Cross-Reference") at L3369, L22497–L22499 and L25972. They were confirmed by hand.
  - The 4 moved quotes cite printed pages; they are found 17–37 pdf pages later. 10 rows had no page ("pdf p?").
  - This digest uses the corrected pdf pages, and only contiguous fragments where a margin note splits a sentence.
- **Limits:** the selection is the other model's. Nothing shows what it left out, so there is no recall check and no chapter map; Parts III–IV (variables, statements) and VI (system considerations) are barely sampled.
- **Citation note:** pdf pages ("pdf pN", the PDF's page index); the chunk markers of `bin/prep-read` agree.
- **Evidence type overall:** author opinion and checklists, plus many cited studies, all [S via book].

## 2. Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| CC1 | Defect removal needs several techniques | "No single defect-detection technique is completely effective by itself. Testing by itself is not optimally effective at removing errors." [P] pdf p514; "the average defect-detection rate is only about 30 percent for unit testing, 35 percent for integration testing, and 35 percent for low-volume beta testing." [P] pdf p517; inspections average 55 and 60 percent (Jones 1996 [S via book]) | pdf p514, p517 | cited study (Jones 1996) |
| CC2 | Reviews pay | Reviewed programs "averaged only 0.82 errors per 100 lines of code" against 4.5 unreviewed; "Reviews cut the errors by over 80 percent (Freedman and Weinberg 1990)." [P] pdf p518; "IBM found that each hour of inspection prevented about 100 hours of related work (testing and defect correction) (Holland 1999)." [P] pdf p517; inspections up to 20 times more efficient than testing (Russell 1991 [S via book], pdf p518). "Collaborative development practices tend to find a higher percentage of defects than testing and to find them more efficiently." [P] pdf p534 | pdf p517–518, p534 | cited studies |
| CC3 | Quality lowers cost | The General Principle of Software Quality: "improving quality reduces development costs." [P] pdf p511; NASA SEL: more quality assurance, fewer errors, no higher total cost (Card 1987 [S via book], pdf p511) | pdf p511 | cited study |
| CC4 | Fix the problem, not the symptom; one change at a time | "Fix the problem, not the symptom You should fix the symptom too, but the focus should be on fixing the underlying problem rather than wrapping it in programming duct tape." [P] pdf p589; "Keep it simple: make just one change at a time." [P] pdf p590 | pdf p589–590 (§23.3) | author opinion |
| CC5 | Debugging checklist: understand, test, sweep | "Understand the problem before you fix it. Understand the program, not just the problem." [P] pdf p597; "Add a unit test that exposes the defect. Look for similar defects." [P] pdf p597 | pdf p597 (Ch 23 checklist) | procedure |
| CC6 | Refactor small, retest each step; refactoring is not hacking | "Keep the refactorings small so that you fully understand all the impacts of the changes you make." [P] pdf p617; "Programmers who are tweaking broken code aren’t refactoring; they’re hacking." [P] pdf p619; target high-complexity modules (Henry and Kafura 1984 [S via book], pdf p620) | pdf p617–620 | author opinion + cited study |
| CC7 | Tune only after correctness and measurement | "Is your program fully correct before you begin code tuning? Have you measured performance bottlenecks before beginning code tuning?" [P] pdf p645; "Have you measured the effect of each code-tuning change? Have you backed out the code-tuning changes that didn’t produce the intended improvement?" [P] pdf p645; "You won’t know which code that is until you measure it." [P] pdf p645; architecture and algorithms usually matter more than code efficiency (pdf p645, p627) | pdf p627, p645 | procedure (checklist) |
| CC8 | Barricade: validate at the boundary of a safe area | Designate interfaces as boundaries to safe areas: "Check data crossing the boundaries of a safe" [P] area for validity, and respond sensibly if it is not (pdf p240) | pdf p240 (§8.5) | author opinion |
| CC9 | Assertions for contracts | "Use assertions to document and verify preconditions and postconditions" [P] pdf p229 (design by contract, Meyer 1997); "Assertions can help detect errors early, especially in large systems, high-reliability systems, and fast-changing code bases." [P] pdf p250 | pdf p229, p250 | author opinion |
| CC10 | Complexity first; low fan-out | "Managing complexity is the most important technical topic in software development." [P] pdf p115; "High fan-out (more than about seven) indicates that a class uses a large number of other classes and may therefore be overly complex." [P] pdf p118 (Card and Glass 1990; Basili, Briand, and Melo 1996 [S via book]) | pdf p115, p118 | author opinion + cited studies |
| CC11 | Information hiding, minimal interfaces, cohesion | "The interface to a class should reveal as little as possible about its inner workings." [P] pdf p130; each class is characterized by the decisions it hides (Parnas 1972, pdf p129); cohesion defined (pdf p142); routine checklist on cohesion, coupling and parameter order (pdf p222) | pdf p129–130, p142, p222 | author opinion + checklist |
| CC12 | Architecture names its risks and has several views | "The architecture should explicitly identify risky areas. It should explain why they’re risky and what steps have been taken to minimize the risk." [P] pdf p90; multiple views (Kruchten 1995 [S via book], pdf p90) | pdf p90 (§3.5) | checklist |
| CC13 | Prerequisites and their share of effort | "If the foundation hasn’t been laid well or the planning is inadequate, the best you can do during construction is to keep damage to a minimum." [P] pdf p61; a well-run project spends "about 10 to 20 percent of its effort and about 20 to 30 percent of its schedule" [P] on requirements, architecture and planning (pdf p92; McConnell 1998, Kruchten 2000 [S via book]); a requirements error found at architecture time costs about 3 times as much (pdf p76; Boehm and Turner 2004 [S via book]) | pdf p61, p76, p92 | cited data |
| CC14 | Conventions before construction | "Before construction begins, spell out the programming conventions you’ll use." [P] | pdf p103 (§4.2) | author opinion |
| CC15 | Systematic developer testing | "Plan the test cases for this step at the requirements stage or as early as possible—preferably before you begin writing the unit to be tested." [P] pdf p540; integrate one routine at a time so new errors are localized (pdf p540); test cases from basis testing, data-flow analysis, boundary analysis, bad and good data classes (pdf p570) | pdf p540, p570 | procedure |
| CC16 | Estimation | Estimate at a low level of detail; "Use several different estimation techniques, and compare the results" [P] pdf p709; small pieces let errors cancel (Law of Large Numbers, pdf p709); "Keep records of your organization’s experience on projects, and use them to estimate the time future projects will take." [P] pdf p710 | pdf p709–710 (§28.3) | author opinion |
| CC17 | Scale process to project size | "On large projects, unconscious choices are inadequate to the task." [P] pdf p694; start methods small and scale up (Boehm and Turner 2004 [S via book], pdf p695); smaller teams 39 percent more productive (Boehm, Gray, and Seewaldt 1984 [S via book], pdf p690) | pdf p690–695 | cited studies |
| CC18 | Humility: reviews and tests compensate for fallibility | "Conducting reviews, inspections, and tests is a way of compensating for anticipated human fallibilities." [P] pdf p858; 10-to-1 performance differences between programmers (seven studies [S via book], pdf p857) | pdf p857–858 | cited studies |
| CC19 | Program in problem-domain terms; process shapes the team | Level 4, "High-Level Problem-Domain Terms" (pdf p884); "The process the team uses determines whether one person’s work supports the work of the rest of the team or undercuts it." [P] pdf p877; incremental delivery when requirements will change (pdf p877) | pdf p877, p884 | author opinion |

## 3. Agent candidates (raw)

From `sources/gpt-mcconnell-candidates.md` (8 candidates, overlap with config not assessed there); mapped by the judge below.

## Agent candidates (judged against the Candidate test)

Judged against dotclaude 13b8bb2; `rg` queries in fetch-log.md "Searches" (2026-10-08, extract import). 8 outside candidates plus the 19 rows above → 0 new rows, 9 rows strengthened, the rest covered or rejected.

| Candidate (outline) or row | Verdict | Notes |
|---|---|---|
| Debugging investigator (CC4, CC5) | strengthens C35 | McConnell adds "fix the problem, not the symptom" and the checklist; engineering-discipline l.20 (candidate causes) covers part. |
| Look for similar defects (CC5) | strengthens C36 | Nothing in config (rg similar defect/same mistake: none). |
| Add a unit test that exposes the defect (CC5) | strengthens C29 | — |
| Defect-removal strategy (CC1, CC2, CC18) | strengthens C1 | The run's first measured case for a review step beside tests: unit tests ~30 %, inspections 55–60 % (Jones 1996, [S via book]). `decision-review` l.59 already runs a fresh-context reviewer on large diffs; no rule says tests alone are not enough. |
| Refactor small, retest each step (CC6) | strengthens C14 | — |
| Tune after measuring; back out what didn't help (CC7) | strengthens C39 and C66 | `static-performance` l.48 routes unmeasured cases to "Measure next" (static only). |
| Routine contract review (CC9) | strengthens C61 | Now 6 authors. |
| Barricade (CC8) | strengthens C40 | Same direction as Meyer's filter modules. |
| Complexity and cohesion/coupling review (CC10, CC11) | strengthens C45 (fan-out above about 7 as a trigger) | `codebase-design` and `clean-code` cover cohesion and information hiding. |
| Architecture nutrition check (CC12) | covered | `improve-codebase-architecture`, `codebase-design`; the risky-areas question is close to C34. |
| Incremental construction loop (CC19 incremental delivery) | covered by C58 | — |
| Estimate challenger (CC16, CC17) | rejected | Real advice, but no repeatable agent trigger; kept as background. |
| Prerequisites share, conventions first (CC13, CC14) | rejected | Project management for humans; no agent trigger. |

## Exemplar trace (Pocock-derived skills)

- `to-spec` and `grilling` (pin requirements before building) are the agent-side form of CC13's prerequisites; McConnell supplies the cost data (a requirements error found at architecture time costs about 3 times as much, [S via book]).
