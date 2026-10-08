# Digest: Beck, Test-Driven Development: By Example

- **Identity:** Kent Beck, *Test-Driven Development: By Example*, Addison-Wesley (Pearson), © 2003, first printing October 2002, ISBN 0-321-14653-0 [P] (pdf p2, p8–9). File `sources/beck-tdd.pdf`, 217 PDF pages.
- **Pages read:** pdf p1–217, all. p201–217 repeat earlier sections (Appendix I, Darach's Challenge, XP relation, name, Fibonacci, Afterword, "Why does TDD work?") from a RuBoard-marked copy; read and confirmed as duplicates.
- **Citation note:** reflowed ebook PDF without printed page numbers; cited as chapter + pdf page.
- **Evidence type overall:** worked examples and experience. Beck states the evidence status himself: "No studies have categorically demonstrated the difference between TDD and any of the many alternatives in quality, productivity, or fun. However, the anecdotal evidence is overwhelming" [P] (Ch 32, pdf p189). Small own measurements: 125 test runs, about one a minute, one surprise (Ch 17, pdf p90); statement coverage and Jester defect insertion on the money example (pdf p93); 6 tests vs Binder's 65 for the triangle problem (pdf p183); LifeWare system 250k LOC + 250k test LOC, 4,000 tests under 20 min [S via book] (pdf p185).

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| T1 | Two rules | "Write new code only if an automated test has failed" and "Eliminate duplication" [P]; red/green/refactor [P]. | Preface, pdf p10 | rule |
| T2 | TDD as gap control | "an awareness of the gap between decision and feedback during programming, and techniques to control that gap" — a week of paper design then test-driving still counts [P]; "the tougher the programming problem, the less ground that each test should cover" [P]. | Preface, pdf p12 | definition |
| T3 | Limits of TDD | Security and concurrency can't be shown by tests alone (human judgment; subtle concurrency can't be reliably reproduced) [P]; TDD tests don't replace performance, stress, usability testing [P]. | Preface pdf p12; Ch 17 pdf p92 | opinion |
| T4 | **Test list** | Before starting, list every test you know you'll need, null cases, and refactorings; new ideas go on the list ("now", "later", or drop): "Put it on the list. We'll get to it before we check in." [P]; never more than one change from green [P]. | Ch 25 Test List, pdf p122–123; Ch 26 Another Test, pdf p132 | procedure |
| T5 | Interruption rule | "I will entertain a brief interruption, but only a brief one, and I will never interrupt an interruption" (Coplien) [P]. | Ch 9, pdf p54 | rule |
| T6 | **Run it and see it fail** | Cycle step "Run all tests and see the new one fail" [P]; Beck's own "don't bother" advice is undercut by his anecdote: a test written for a transaction rollback "passed. Duh." after two hours of work [P]; defect insertion (Jester) as a test-quality check [P]. | Part I intro pdf p19; Ch 25 pdf p121; Ch 17 pdf p93 | experience + own measurement |
| T7 | Three ways to green | Fake It (constant, then generalize by removing test/code duplication), Triangulate (generalize only with two examples; "only ... when I'm really, really unsure"), Obvious Implementation; "As soon as I get an unexpected red bar, I back up, shift to faking implementations" [P]; "Keep track of how often you are surprised by red bars" [P]. | Ch 2 pdf p30; Ch 3 pdf p32–33; Ch 28 pdf p143–146 | procedure |
| T8 | **Step size is steerable** | "TDD is not about taking teeny-tiny steps, it's about being able to take teeny-tiny steps." [P]; "TDD is a steering process ... There is no right step size, now and forever." [P]; after a mistake in a bigger step: "I unwound a minute's-worth of changes, shifted to a lower gear, and did it over with little steps" [P]; xUnit bootstrap in big steps: two restarts, "both times I thought I had the code working when I didn't" [P]. | Ch 1 pdf p26; Ch 9 pdf p55; Ch 18 pdf p99 | experience |
| T9 | Back out to green on red | On a red bar caused by an experiment, "The conservative course is to back out the change that caused the red bar so we're back to green", then write the missing test [P]; a test that turns out too big: delete it, write a smaller Child Test, reintroduce [P]. | Ch 10 pdf p59–60; Ch 27 Child Test pdf p136 | procedure |
| T10 | Ask the computer | Engineers spend "5 to 10 minutes reasoning about a question that the computer could answer in 15 seconds"; with tests, try the change and run them [P]. | Ch 10, pdf p58 | experience |
| T11 | Dependency vs duplication | "Dependency is the key problem ... If dependency is the problem, duplication is the symptom." (Freeman) [P]; duplication between test data and code drives generalization [P]. | Ch 1 sidebar, pdf p25 | principle |
| T12 | **Duplication threshold (Q2)** | Refactors on early uses even if later undone: "Some folks wait until they have three or four uses before refactoring ... I prefer to spend my thinking cycles on design" [P]; "The second time you see a conditional, it is time to pull out ... the Pluggable Object" [P]; but "Unify them only when they are absolutely identical" (Reconcile Differences) [P]. | Ch 20 pdf p104; Ch 30 pdf p161; Ch 31 pdf p170 | opinion |
| T13 | Retrofit tests before refactoring | "Write the tests you wish you had ... retroactively test before refactoring" [P]; "It's no excuse to say, 'I knew there was a problem, but the tests all passed so I checked the code in.' Write more tests." [P] | Ch 6 pdf p43; Ch 31 pdf p170 | rule |
| T14 | Assert First; evident data | Write the asserts first, work backward to setup (Newkirk) [P]; test data with meaningful differences, never one constant for two meanings (3 + 4, not 2 + 2) [P]; expected value shown as visible computation [P]. | Ch 25, pdf p124–127 | procedure |
| T15 | Starter / One Step test | "Pick a test that will teach you something and that you are confident you can implement." [P]; start with an operation that does nothing to settle where it belongs [P]; programs grow "known-to-unknown", not top-down or bottom-up [P]. | Ch 26, pdf p128–130 | procedure |
| T16 | **Explanation Test (Q4)** | Ask for and give explanations as test cases: "if I have a Foo like this and a Bar like that, then the answer should be 76?" [P] | Ch 26, pdf p130 | procedure |
| T17 | Learning Test | Before first use of an external API, write a test that checks your understanding; rerun on each new release [P]. | Ch 26, pdf p131 | procedure + reported project |
| T18 | Regression test | "Write the smallest possible test that fails and that, once run, will be repaired"; ask how you could have known to write it originally; a defect means "You aren't quite done designing me yet" [P]. | Ch 26, pdf p132 | procedure |
| T19 | Do Over | "What do you do when you are feeling lost? Throw away the code and start over." — the one time he pressed on, 25 pages of manuscript were lost [P]. | Ch 26, pdf p134 | experience |
| T20 | Break test / clean check-in | Solo: end the session with one failing test as a bookmark; team: all tests pass before check-in; if integration breaks, throw away or fix within minutes; "commenting out tests to make the suite pass is strictly verboten" [P]. | Ch 27, pdf p141–142 | procedure |
| T21 | Isolated tests | "If I had one test broken, I wanted one problem."; isolation pushes cohesion and loose coupling [P]. | Ch 25, pdf p121–122 | experience |
| T22 | **Test pain is design feedback** | "Wishing for white box testing is not a testing problem, it is a design problem." [P]; long setup, setup duplication, long-running suites (ten-minute limit), fragile tests each signal a design problem [P]. | Ch 29 pdf p149; Ch 32 pdf p181 | opinion |
| T23 | Mocks and their risk | Mocks for expensive resources and readability; global singletons resist them; risk that the mock differs from the real object — run the same tests against both [P]. | Ch 27, pdf p136–137 | experience |
| T24 | What to test / how many | "Write tests until fear is transformed into boredom" (Phlip); test conditionals, loops, operations, polymorphism you wrote [P]; MTBF reasoning for unlikely cases [P]; "If our knowledge of the implementation gives us confidence even without a test, then we will not write that test." [P] | Ch 32, pdf p180–183 | opinion |
| T25 | Deleting tests | Never delete a test that reduces confidence; keep redundant tests that communicate different scenarios [P]. | Ch 32, pdf p184 | rule |
| T26 | Design emerges, don't force patterns | Pattern-driven TDD research with Martin: "the design keeps surprising you ... Better just to think about what you want the system to do, and let the design sort itself out later" [P]; "Code for tomorrow, design for today" [P]. | Ch 32, pdf p181–182, p188 | experience |
| T27 | Switching midstream (legacy) | Limit scope; don't test everything first; get feedback other ways (careful pairing, coarse system tests); parts that change will become test-driven [P]. | Ch 32, pdf p186 | opinion |
| T28 | Inline to see, re-extract | When decomposition goes too far or cleverness takes over, inline layers, look, re-abstract "according to its actual needs, not my preconceptions" [P]. | Ch 31, pdf p174–175 | procedure |
| T29 | Migrate Data | Temporarily duplicate data: add new form, write both, read new, delete old (or API-first variant) [P]. | Ch 31, pdf p171–173 | procedure |
| T30 | Fowler afterword: one mode at a time | TDD gives "rapid unhurriedness" by keeping "just one ball in the air"; test-first and refactoring are separate "monological" modes [P]. | Afterword, pdf p199–200 | experience |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| Test seen to fail (T6) | — | C15 | Strengthens C15: Beck's cycle step and his own counter-anecdote; 4 books. |
| Test list / side ideas to list (T4, T5) | — | C9 | Strengthens C9 (Feathers, Fowler, Beck XP-era, Thomas & Hunt daybook): now with concrete form (now/later/drop list; never interrupt an interruption). |
| Back out to green (T9, T8, T19) | — | C16 | Strengthens C16 with "do over" when lost. |
| **Test pain → design question** (T22) | review rule | "a new test needs long setup, many mocks, or private access" / stop and report the coupling as a design problem before adding more setup / not covered | Converges: Thomas & Hunt P9 ("a unit test that needs much of the system signals coupling", pdf p100), Feathers (testing dependency pain); GOOS is the primary source to check. |
| **Learning test for an unfamiliar API** (T17) | skill step | "about to use a library call/flag/API the agent has not verified in this repo" / write a tiny test or REPL check of the assumed behavior first / partly covered: C22 (rely on documented behavior), `verify` | Agent-relevant: hallucinated API behavior. Converges with Thomas & Hunt P29 (rely only on documented behavior). |
| Explanation test (T16) | grilling technique | "the user describes behavior in prose" / restate as a concrete example ("given X and Y, the answer is 76?") / partly covered by `grill-me` question style (Inference) | Q4 material; pairs with C23. |
| Never comment out failing tests (T20) | rule line | "a test fails and the fix isn't obvious" / do not skip, delete or weaken it to get green; report instead / not covered explicitly | Agent-relevant failure mode. |

## Disagreements recorded

- Q2 duplication threshold: Beck refactors on the first or second occurrence (pdf p104, p161) while his own XP-era quote in Fowler is the Don Roberts rule of three; Beck also requires "absolutely identical" before unifying (pdf p170).
- Run new test before code: Beck says "don't bother" then shows why you should (pdf p121); Fowler 2e, Feathers, Thomas & Hunt all require seeing it fail.
- TDD scope: Thomas & Hunt warn of TDD going in circles without a destination (Jeffries Sudoku, pdf p366–367); Beck: TDD is "an analysis technique, a design technique" and design should "sort itself out later" (pdf p188, p190).
- White-box testing: Beck tests public protocol only and calls the wish for white-box tests a design problem (pdf p149); Thomas & Hunt want assertions on internal invariants via DbC (pdf p196).

## Exemplar trace

- No Pocock-derived skill read so far is traced to this book directly. `to-tickets` "make the change easy" is Beck's line but quoted via Fowler 2e (see that digest). Engineering-discipline §4 "Write a test that reproduces it, then make it pass" matches T18 (Regression Test) [P] — Inference about lineage.

## Aged badly or does not transfer (Inference)

- Java 1.x/JUnit 3 mechanics, Smalltalk Refactoring Browser praise; xUnit-in-Python example uses Python 2.
- Ergonomics (chair, water bottle, vacations) and pairing are human practices.
- "Fake It" (return a constant) is cheap for a human with a fast loop; for an agent it can leave fake code behind if the session ends — pair it with T20's bookmark/clean check-in.

## Side questions

- **Q3 (TDD discipline vs property tests):** TDD cycle, test list, fake/triangulate/obvious, step-size steering, test smells as design feedback (T1–T22) [P]; no property-based testing in the book [P by absence]; Fibonacci appendix uses a table-driven test (pdf p196–198) [P]. Evidence status: no studies, anecdotal (pdf p189) [P].
- **Q2:** see T12 and disagreement above.
- **Q4:** Explanation Test (T16) and application-level tests (ATDD) with the social problem of users writing tests first (pdf p185–186) [P].
- Q1: test outlines "become documentation of the contract for the class" (pdf p153) [P]; no DbC discussion. Q5–Q8: not stated.

## INDEX.md check

Row "`Test-Driven Development By Example (Kent Beck).pdf`": "217 | Red-green-refactor; small steps; test list; fake it until you make it" — confirmed [P] (pdfinfo 217; T1, T4, T7, T8). Add: Addison-Wesley © 2003, ISBN 0-321-14653-0; note p201–217 duplicate earlier sections in this copy. "Property-based tests item" in the INDEX's "feeds" column: the book has no property-based testing [P by absence]; the item is fed by Thomas & Hunt T42 instead.
