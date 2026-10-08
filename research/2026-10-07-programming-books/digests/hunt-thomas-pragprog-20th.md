# Digest: Thomas & Hunt, The Pragmatic Programmer, 20th Anniversary Edition

- **Identity:** David Thomas, Andrew Hunt, *The Pragmatic Programmer: Your Journey to Mastery*, 20th Anniversary Edition (2nd ed.), Pearson/Addison-Wesley, © 2020, ebook Version P1.0 (September 13, 2019), ISBN-13 978-0-13-595705-9 [P] (pdf p2–4). File `sources/hunt-thomas-pragprog-20th.pdf`, 497 PDF pages.
- **Pages read:** pdf p1–497, all, including foreword, exercise answers (p476–497) and bibliography (p474–476).
- **Citation note:** reflowed ebook PDF without printed page numbers; cited as Topic number + pdf page. Tips are numbered 1–100 in the book.
- **Evidence type overall:** experience and opinion, many anecdotes from the authors' consulting. Cited research is thin and passed through: trust meta-analysis (pdf p38 fn 4), broken windows [WH82] and contagious depression [Joi94] (pdf p43), NIST SP 800-63B on passwords (pdf p391), Stroop [Str35] (pdf p396), test-coverage study [ADSS18] (pdf p458 fn), Conway [Con68] (pdf p425) — all [S via book].

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| P1 | Provide options, not excuses | Before reporting a problem, rehearse it (rubber duck), check what else can be tried, and bring options; "I don't know — but I'll find out." [P] (Tip 4) | T2, pdf p40–41 | opinion |
| P2 | No broken windows | Fix bad designs, wrong decisions, poor code when found; if no time, "board it up" (comment out, "Not Implemented", dummy data) [P] (Tip 5) | T3, pdf p43–45 | analogy + cited research [S via book] |
| P3 | Quality is a requirement | Discuss scope and quality with users as part of requirements; know when to stop polishing [P] (Tip 8) | T5, pdf p51–52 | opinion |
| P4 | Critical reading | Five whys, who benefits, "best for who?", second-order effects [P] (Tip 10) | T6, pdf p60–61 | checklist |
| P5 | Comments say why; API comments | Comment modules and exported functions; non-API comments only for why, trade-offs, discarded alternatives [P] (Tip 13) | T7, pdf p68–69 | opinion |
| P6 | ETC: easier to change | "Good Design Is Easier to Change Than Bad Design"; every design principle is a special case of ETC; ask after each change "did the thing I just did make the overall system easier or harder to change?" [P] (Tip 14); when unsure, make code replaceable; note the choice and tag the source for later feedback [P] | T8, pdf p75–77 | value (opinion) |
| P7 | DRY is about knowledge | "Every piece of knowledge must have a single, unambiguous, authoritative representation within a system." [P] (Tip 15); acid test: one facet changes → edits in several places/formats [P]; "Not All Code Duplication Is Knowledge Duplication" — same validation code for age and quantity is "a coincidence, not a duplication" [P] | T9, pdf p80–85 | principle |
| P8 | Representational duplication | Interfaces to the outside duplicate knowledge unavoidably; mitigate with API specs (OpenAPI), schema introspection, maps + table-driven validation [P] | T9, pdf p88–89 | procedure |
| P9 | Orthogonality test | "If I dramatically change the requirements behind a particular function, how many modules are affected? ... 'one.'" [P] (Tip 17); a unit test that needs much of the system signals coupling [P]; tag bug fixes, track files touched per fix [P] | T10, pdf p94–100 | heuristic |
| P10 | No final decisions | Hide third-party APIs behind your own abstractions; split into components even if deployed together [P] (Tips 18–19) | T11, pdf p106–108 | opinion |
| P11 | Tracer bullets vs prototypes | Tracer: thin end-to-end path through all layers, production quality, kept; prototype: disposable, answers a few questions; "Prototyping generates disposable code. Tracer code is lean but complete" [P] (Tips 20–21) | T12–13, pdf p111–122 | procedure |
| P12 | Prototype to learn | Prototype anything risky; ignore correctness, completeness, robustness, style; "make it very clear that this code is disposable" [P]; architecture prototype checklist ending with "Does every module have an access path to the data it needs?" [P] | T13, pdf p119–122 | procedure |
| P13 | Estimation discipline | Units signal precision; ask someone who has done it; model → components → parameters (multipliers matter most) → ranges; record estimates and find out why they were wrong; "I'll get back to you." [P] (Tips 23–24) | T15, pdf p133–141 | procedure |
| P14 | Debugging procedure | Fix the problem, not the blame; don't panic; "that's impossible" is wrong; build without warnings first; watch the reporter reproduce [P]; Tip 31 "Failing Test Before Fixing Code" — reproducible with one command; "The act of writing the test informs the solution." [P]; Tip 32 "Read the Damn Error Message"; confirm the bad value in the debugger before chasing [P]; binary chop over stack frames, input data, releases [P]; "select isn't broken" (Tip 33) [P]; Tip 34 "Don't Assume It—Prove It" [P] | T20, pdf p168–180 | procedure + anecdotes |
| P15 | After a surprising bug | Ask why tests missed it and amend them; check parameter validation upstream; look for the same bug elsewhere; ask why the fix took long; tell the team if an assumption was wrong [P] | T20, pdf p178–179 | checklist |
| P16 | Engineering daybook | Notes beat memory; a place to park ideas unrelated to the current task; writing acts as a rubber duck [P] | T22, pdf p185–186 | experience |
| P17 | **Design by Contract (Q1)** | Preconditions (caller's responsibility), postconditions, class invariants (Meyer) [P]; "failure to live up to the contract is a bug" — so preconditions are not for user-input validation [P]; "lazy" code: "be strict in what you will accept before you begin, and promise as little as possible in return" [P] (Tip 37); without language support, write the contract as comments or unit tests [P]; semantic invariants ("Err in favor of the consumer") vs policies [P] | T23, pdf p191–201 | principle (cites Meyer) |
| P18 | DbC vs TDD (Q1, Q3) | "DBC and testing are different approaches to ... program correctness"; DbC covers all cases where a test covers one; assertions live in production; TDD is black-box and "might invite you to concentrate on the 'happy path'" [P] | T23 sidebar, pdf p196 | opinion |
| P19 | Crash early | Every switch has a default; don't catch-log-reraise (couples caller to the callee's exception list); "A dead program normally does a lot less damage than a crippled one." [P] (Tip 38) | T24, pdf p203–206 | opinion |
| P20 | Assert the impossible; keep assertions on | "Whenever you find yourself thinking 'but of course that could never happen,' add code to check it." [P] (Tip 39); not for user input; no side effects; "LEAVE ASSERTIONS TURNED ON" except those that hurt performance [P] | T25, pdf p207–210 | opinion + anecdote |
| P21 | Finish what you start | The routine that allocates a resource frees it; reduce scope; allocate outside the try [P] (Tips 40–41) | T26, pdf p212–220 | procedure |
| P22 | **Take small steps — always** | "the rate of feedback is your speed limit"; feedback = anything that independently confirms or disproves your action (REPL, unit test, user demo); a task is too big if it needs "fortune telling" [P] (Tips 42–43) | T27, pdf p222–225 | opinion |
| P23 | Decoupling | Tell, Don't Ask ("not a law of nature; it's just a pattern") [P]; one dot per access except stable stdlib [P]; avoid global data incl. singletons and external resources; "If It's Important Enough to Be Global, Wrap It in an API" [P] (Tips 44–48) | T28, pdf p228–238 | opinion |
| P24 | Transformations | Start from input and output, find the steps; "Don't Hoard State; Pass It Around"; ok/error wrappers through pipelines [P] (Tips 49–50) | T30, pdf p255–271 | design style |
| P25 | Inheritance tax | Use interfaces, delegation, mixins; "Has-A Trumps Is-A" [P] (Tips 51–54) | T31, pdf p272–283 | opinion |
| P26 | Configuration, not too much | External config behind a thin API [P] (Tip 55); one client had 40,000 config variables; "Don't push decisions to configuration out of laziness ... try it out one way and get feedback" [P] | T32, pdf p284–287 | opinion + anecdote |
| P27 | Concurrency | Shared state is incorrect state; make the resource transactional; "Random Failures Are Often Concurrency Issues" [P] (Tips 56–60) | T33–36, pdf p292–322 | experience |
| P28 | Listen to your lizard brain | When code fights you, stop: it may be the wrong design or problem; walk, externalize, then prototype with "I'm prototyping" on a note, one-sentence goal, delete after [P] (Tip 61) | T37, pdf p327–333 | experience |
| P29 | **Don't program by coincidence** | Spurious calls left in because "it works now" [P]; "For routines you call, rely only on documented behavior. If you can't ... document your assumption well." [P]; deliberate programming: explain the code to a junior, proceed from a plan, test assumptions with assertions, "Don't be a slave to history" [P] (Tip 62) | T38, pdf p334–340 | opinion + anecdotes |
| P30 | Algorithm speed | Estimate order; run at several sizes and plot; test estimates; fastest isn't always best; check it's a bottleneck first [P] (Tips 63–64) | T39, pdf p343–351 | procedure |
| P31 | Refactoring daily | Refactor when you learned something; "The Tests Pass" is a trigger [P]; "You shouldn't need 'a week to refactor' ... that's a full-on rewrite" — schedule and announce it [P]; Fowler's three rules restated; when changing an interface, deliberately break the build so old callers fail to compile [P] (Tip 65) | T40, pdf p354–360 | opinion |
| P32 | **Testing is feedback** | "Testing Is Not About Finding Bugs"; the benefit is in thinking about and writing the tests [P] (Tip 66); "A Test Is the First User of Your Code" — thinking about the test changed the API before any code [P] (Tip 67) | T41, pdf p361–363 | opinion |
| P33 | **TDD cautions (Q3)** | TDD cycle including "Verify that the only failure is the one you just wrote" [P]; "slaves to TDD": 100% coverage, redundant tests, bottom-up design [P]; "Build End-to-End, Not Top-Down or Bottom Up" [P] (Tip 68); Jeffries' TDD Sudoku stalled on representation vs Norvig's constraint propagation: "unless you have a destination in mind, you can end up going in circles" [P] | T41, pdf p364–367 | opinion + public example |
| P34 | Test against contract | Derive tests from pre/postconditions (sqrt: reject negative, accept zero, check epsilon); test subcomponent contracts first [P] (Tip 69); formalize ad hoc debugging tests [P]; Dave's sidebar: months without writing tests changed his code "not a lot", but he writes tests for shared code [P] | T41, pdf p368–372 | procedure + anecdote |
| P35 | Test culture | "Test Later" means "Test Never"; "all the tests pass all the time"; avoid fragile tests on widget positions, timestamps, error wording [P] (Tip 70) | T41, pdf p373 | opinion |
| P36 | **Property-based testing (Q3)** | Same author of code and tests can share a wrong assumption; let the computer generate cases from contracts and invariants [P] (Tip 71); warehouse example found an `in_stock` bug unrelated to the targeted property [P]; "when a property-based test fails ... use those values to create a separate, regular, unit test" (focus + regression) [P]; complementary to unit tests [P] | T42, pdf p375–383 | procedure + worked example |
| P37 | Security basics | Minimize attack surface, least privilege, secure defaults, encrypt sensitive data, patch quickly; no secrets in VCS; never write your own crypto [P] (Tips 72–73) | T43, pdf p385–394 | checklist + NIST [S via book] |
| P38 | Names reveal intent | Name by role; asking "what is my motivation to create this?" often shows "what we were about to do made no sense, all because we couldn't come up with an appropriate name" [P]; rename when needed; can't rename = ETC violation [P] (Tip 74) | T44, pdf p395–400 | opinion |
| P39 | **Requirements as a feedback loop (Q4)** | "No One Knows Exactly What They Want"; the initial need is "an invitation to explore"; ask edge-case questions ($50 free shipping: tax? shipping included? ebooks?) [P]; "Deliver facts, and let the client make the decisions" [P]; "Requirements Are Learned in a Feedback Loop" [P]; "Policy Is Metadata" [P]; "Requirements are not architecture ... Requirements are need." [P]; index-card stories; "Use a Project Glossary" [P] (Tips 75–80) | T45, pdf p405–416 | opinion + example dialogue |
| P40 | Find the box | List every avenue, then explain why each is impossible ("Can you prove it?"); most restrictive constraints first [P] (Tip 81) | T46, pdf p418–423 | procedure |
| P41 | Agility recipe | "1. Work out where you are. 2. Make the smallest meaningful step towards where you want to be. 3. Evaluate where you end up, and fix anything you broke." — recursively, from variable names to the project [P] | T48, pdf p431–433 | procedure |
| P42 | Do what works | Pilot ideas with a small team, keep what works [P] (Tip 87) | T50, pdf p446–451 | opinion |
| P43 | **Test the tests** | "After you have written a test to detect a particular bug, cause the bug deliberately and make sure the test complains." [P] (Tip 92 "Use Saboteurs to Test Your Testing"); "Test State Coverage, Not Code Coverage" [P] (Tip 93); "Find Bugs Once": every human-found bug gets an automated test [P] (Tip 94); "Coding Ain't Done 'Til All the Tests Run" (Tip 91); no manual procedures (Tip 95) | T51, pdf p452–461 | procedure |
| P44 | **Success question (Q4)** | "How will you know that we've all been successful a month (or a year ...) after this project is done?"; stated requirements are often "an amateur implementation plan dressed up as a requirements document" [P] (Tip 96) | T52, pdf p462–464 | opinion |
| P45 | Moral compass | "Have I protected the user?" "Would I use this myself?" [P] (Tips 98–99) | Postface, pdf p471–472 | ethics |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Test must be seen to fail** (P43, P33) | rule | covered as C15 | Strengthens C15 to 3 books by different authors (Fowler, Feathers, Thomas & Hunt). |
| **Property test from the contract; pin failing cases** (P36, P34, P17) | skill step in a testing skill | "code has a stateable invariant (round-trip, ordering, conservation, idempotence)" / write ≥1 property test; when it fails, add a plain unit test with the shrunk input / partly covered: `python-engineering/py-testing` (13b8bb2) line 37 "`hypothesis` for the space you can't enumerate" (Python only) | Q3 answer material; language-agnostic version not covered. |
| **Contract before code** (P17, P34) | skill step | "writing a new function/module" / state pre/postconditions and what it does not promise, then derive tests from them / partly covered by C2 | Strengthens C2 (Ousterhout interface comment) + Fowler precondition owner (F99-23) → 3 authors. Q1. |
| **Don't keep coincidental fixes** (P29, P14) | rule | "a change made a symptom go away but the agent can't say why" / find the cause or revert the extra changes; rely only on documented behavior or record the assumption / not covered | Agent-specific risk: shotgun edits that "work". Check Agans in this batch for convergence. |
| **Success-criteria question** (P44, P39) | grilling question | "starting a spec or feature request" / ask how success will be judged after delivery; feed back consequences, let the user decide / not covered by name in `to-spec`, `grill-me`, `grilling` (rg, 13b8bb2) | Q4 material. |
| **Find bugs once** (P43, P14) | — | covered: engineering-discipline §4 "Write a test that reproduces it, then make it pass" | Not new; P15's "why did tests miss it / same bug elsewhere" extends it. |
| **Delete-able prototype** (P12, P28) | — | covered: `prototype` (13b8bb2) | See exemplar trace. |

## Disagreements recorded

- Assertions in production: Thomas & Hunt "LEAVE ASSERTIONS TURNED ON" (pdf p209) vs Fowler 1999 "assertions usually are removed for production code" (Ch 9, pdf p217).
- TDD: Thomas & Hunt warn against "slaves to TDD" and bottom-up design (pdf p365–367); Beck's *TDD* (later in this batch) is the primary source to compare.
- DRY strength: P7 says identical code may be coincidence; Fowler/Beck rule of three counts textual repetition. P7 is closer to Kanat's "any piece of information" (K15) and the user's single-source-of-truth rule.
- Inheritance: "never need to use inheritance again" (pdf p276) vs Fowler 2e R27 "judicious mixture".

## Exemplar trace

- `prototype` (13b8bb2) "A prototype is **throwaway code that answers a question**" and "Throwaway from day one, and clearly marked as such" match P12: "Prototypes are designed to answer just a few questions" (pdf p119), "Its value lies not in the code produced, but in the lessons learned" (pdf p120), "make it very clear that this code is disposable" (pdf p122) [P]. Inference: the skill encodes Topic 13 (possibly via later sources).
- `domain-modeling` glossary files (13b8bb2 GLOSSARY-FORMAT) match Tip 80 "Use a Project Glossary" (pdf p416) [P]; the skill's wording is DDD's ubiquitous language (Inference; Evans not in this batch).
- The user's rule `single-source-of-truth.md` restates P7's DRY definition in different words (Inference).

## Aged badly or does not transfer (Inference)

- Editor-fluency drills, engineering daybook on paper, team branding: human-ergonomics advice; the daybook's "park ideas outside the current task" does transfer (C9).
- Pair/mob programming (Tip 82) maps to user-in-the-loop review for an agent, not literally.
- Concurrency chapter is general and correct but not an agent-procedure source.

## Side questions

- **Q1 (Design by Contract):** answered in substance from a secondary source: Meyer's pre/postconditions/invariants, caller owns preconditions, contract violations are bugs not input validation, "lazy code" [P] (T23, pdf p191–201); DbC vs TDD trade-off [P] (pdf p196). Primary Meyer: the "Design by Contract" chapter, read in full; source-checks.md Q1 confirms caller-owned preconditions (p9) and violations as bugs, not input validation (p15) [P].
- **Q3 (TDD vs property tests):** TDD cycle and its failure modes (pdf p364–367), property-based testing as complement, failing PBT input pinned as unit test (pdf p375–383) [P]. 
- **Q4 (intent handover):** requirements as feedback loop with consequences fed back, "policy is metadata", success question (pdf p405–416, p462–463) [P].
- Q2: no rule of three; DRY-of-knowledge position above. Q5–Q8: not stated (Brooks and Conway mentioned only in passing).

## INDEX.md check

Row "`The Pragmatic Programmer ... 20th Anniversary Edition ....pdf`": "Hunt & Thomas, 20th Anniversary ed. | 497 | DRY; tracer bullets; orthogonality; design by contract; broken windows" — all confirmed (T9, T12, T10, T23, T3) and 497 pages (pdfinfo) [P]. Add: Pearson © 2020, ISBN-13 978-0-13-595705-9 (pdf p4). The cover lists "Dave Thomas, Andy Hunt" in that order (pdf p2) [P]. Missing from the "main points": property-based testing (T42) and requirements as a feedback loop (T45), both relevant to Q3/Q4.
