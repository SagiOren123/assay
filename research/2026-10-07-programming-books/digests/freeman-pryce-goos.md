# Digest: Freeman & Pryce, Growing Object-Oriented Software, Guided by Tests

- **Identity:** Steve Freeman, Nat Pryce, *Growing Object-Oriented Software, Guided by Tests*, Addison-Wesley, © 2010, first printing October 2009, ISBN-13 978-0-321-50362-6 [P] (pdf p7). File `sources/freeman-pryce-goos.pdf`, 385 PDF pages (watermarked copy, "From the Library of Lee Bogdanoff").
- **Pages read:** pdf p1–385: front matter, Parts I–V, afterword, Appendices A–B, bibliography, index p349–353 read; index pdf p379–385 skimmed.
- **Citation note:** printed page = pdf page − 25 (pdf p28 = p3); cited by printed page ("p N"; front matter "p xv").
- **Evidence type overall:** practitioner experience. One worked example (Auction Sniper, Part III, p75–226) shows each step, including backtracking [P] (p73, p189). Claims rest on the authors' projects and anecdotes (e.g. a system whose entry point held only `// TODO implement this`, p8–9; logs deleted after a week, p235) [P]. No studies; one cited study on new graduates (Begel & Simon 2008, p5 fn) [S via book]. Beck's foreword: "The style of test-driven development presented here is different from what I practice. I can't yet articulate the difference" [P] (p xv).

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| G1 | Golden rule; nested loops | "Never write new functionality without a failing test." [P]; an outer acceptance-test loop wraps the inner unit-test loop; failing unit tests are never committed [P]. | Ch 1, p6–8 | rule |
| G2 | Acceptance test first, end to end | Start each feature with an acceptance test written in domain terms, exercising the system end to end (build and deploy included), not internal objects [P]; horror story: acceptance tests built internal objects, while `main` held only `// TODO implement this` [P]. | Ch 1 p7–9; Ch 5 p39–40 | rule + anecdote |
| G3 | Walking skeleton | "the thinnest possible slice of real functionality that we can automatically build, deploy, and test end-to-end" [P]; flushes "unknown unknown" risks; make "the smallest number of decisions we can" [P]; brownfield: automate build/deploy and add e2e tests over the area to change first [P]. | Ch 4, p31–37; Ch 10, p83–88 | procedure |
| G4 | One command builds, deploys, tests | "We only start coding once we have an automated build and test working." [P] | Ch 11, p95 | rule |
| G5 | Watch the test fail; check the message | "We always watch the test fail before writing the code ... If the test fails in a way we didn't expect, we know we've misunderstood something" [P]; improve the diagnostic until it guides [P]. Four-step cycle: fail, report, pass, refactor [P]. | Ch 5 p42–43; Ch 23 p271–272 | rule |
| G6 | Simplest success case first; notepad | Start with the simplest success case, not degenerate cases; keep a list of failure cases and refactorings; a feature is finished "only when we've crossed off everything on the list—either we've done each task or decided that we don't need to" [P]. | Ch 5, p41 | procedure |
| G7 | Unit-test behavior, not methods | Name tests by feature (TestDox sentence with the class as subject); a test per method makes tests unreadable [P]. | Ch 5 p43–44; Ch 21 p248–250 | rule + anecdote |
| G8 | Listen to the tests | "when code is difficult to test, the most likely cause is that our design needs improving" [P]; ask not only how to test it "but also why is it difficult to test" [P]; catalogue: singletons/time (inject a Clock), mocking concrete classes, bloated constructor, confused object, too many dependencies, too many expectations [P]. | Ch 5 p44; Ch 20 p229–246 | heuristic catalogue |
| G9 | Don't use magic to break dependencies in tests | Bytecode/classloader tricks that let tests sidestep poor dependency management "waste a valuable source of feedback" [P]. | Ch 20, p233 | rule |
| G10 | Only mock types you own | Don't mock third-party APIs; write a thin adapter layer and test it "with focused integration tests to confirm our understanding of how the third-party API works" [P]; mock the adapter's role in unit tests [P]; Logger mocked "just this once", never internal classes [P]. | Ch 8 p69–71; Ch 19 p223–224; Ch 20 p237; Afterword p332 | rule |
| G11 | Mock roles, not objects; don't mock values | Extracting an interface forces a name for the relationship [P]; values are created, not mocked [P]; "Impl Classes Are Meaningless" [P]. | Ch 7 p58–63; Ch 20 p236–238 | rule |
| G12 | Allow queries; expect commands | Stubs (`allowing`) set up state; expectations are only for calls with side effects; more than a few expectations means the unit is too large or the test locks down too much [P]. | Ch 14 p146; Ch 20 p242–243; Ch 24 p277–279 | rule |
| G13 | Specify precisely what should happen and no more | Assert only what the scenario drives; don't reassert what other tests cover; test information, not representation (named constant `NO_CUSTOMER_FOUND` instead of literal `null`) [P]; order constraints only when they matter [P]. | Ch 24, p273–283 | rule |
| G14 | Self-describing failures | Assertion messages name the value; self-describing values (`namedDate`), obviously canned values, tracer objects [P]; undiagnosable failures lead to "debug hell" and "the temptation will be high to just delete the test—and lose our safety net" [P]. | Ch 23, p267–271 | procedure |
| G15 | Stay close to home | Sync every few minutes; "Sometimes it's quicker to roll back and restart with a clear head than to keep digging." [P] | Ch 23, p267 | rule |
| G16 | No And's, Or's, or But's | Describe an object without conjunctions, else split it [P]; split a test class whose slices share nothing, then the object [P]. | Ch 6 p51–52; Ch 20 p240–241 | heuristic |
| G17 | Peer stereotypes | Dependencies via constructor; notifications and adjustments defaulted and set later [P]. | Ch 6 p52–53; Ch 20 p241–242 | heuristic |
| G18 | Breaking out / budding off / bundling up | Three ways new types appear; spike code is not sacred: "the second time won't take as long" [P]; "If this worked, who would know?" names a missing collaborator [P]. | Ch 7, p59–62 | procedure |
| G19 | Domain types over strings | Wish they had made `Item` earlier; a value type gives new data somewhere to land [P]. | Ch 18, p209, p213 | rule + own example |
| G20 | Thin slices, keyhole surgery, three-point contact | Add behavior in slices all the way through; "Once we start a major rework, we can't stop until it's finished" [P]; when unsure, scale down the change, "never straying more than a few minutes from working code" [P]. | Ch 15 p172; Ch 17 p202; Ch 19 p225 | procedure |
| G21 | Working is not finished | "We don't believe that 'working' is the same thing as 'finished.'" [P]; first-cut code is "like carpentry without sanding" [P]. | Ch 12 p121; Ch 16 p189 | rule |
| G22 | Logging is a feature | Support logging is a tested interface driven by its readers; diagnostic logging is scaffolding; a test per report avoids "log it and carry on" [P]. | Ch 19 p226; Ch 20 p233–235 | opinion + anecdote |
| G23 | Test readability | Five readability problems (unclear names, many features per test, varied structure, buried logic, unexplained literals) [P]; write tests backwards: name, call, assertions, setup — "Then we run it and watch it fail." [P]; don't catch exceptions in a passing-path test [P]. | Ch 21, p247–256 | checklist |
| G24 | Test data builders | Builders with safe defaults; the test states only relevant values [P]; pass builders, not args, to helpers [P]. | Ch 22, p257–265 | pattern |
| G25 | Guinea-pig objects | Test generic adapters with test-only types; with domain types, tests can stop covering a path "but do not fail" [P]. | Ch 24, p284–285 | pattern |
| G26 | Persistence test isolation | Clean persistent state at test start, not end; explicit transaction boundaries (rollback-per-test never tests commit) [P]; round-trip every mapped type [P]. | Ch 25, p290–299 | procedure |
| G27 | Separate function from concurrency policy | Inject an Executor; test logic on the test thread; stress-test observable invariants: "Watch the test fail, and tune the stress test until it reliably fails on every test run" [P]. | Ch 26, p302–313 | procedure |
| G28 | Asynchronous tests | Wait for success with one shared timeout; every tested activity needs an observable effect [P]; flickering tests "can mask real defects" [P]; runaway tests that return to the start state pass "testing nothing at all" — assert the intermediate state [P]; test "no effect" by a later detectable event, not a sleep [P]. | Ch 27, p315–327 | procedure |
| G29 | Emergent design by following the code | "trying hard to follow what the code is telling us instead of imposing our preconceptions" [P]; arrived at ports and adapters "by adding features and repeatedly following heuristics" [P]; other modeling (state diagrams, CRC cards) still used [P]. | Ch 13 p137; Ch 17 p201; Ch 18 p212–213 | experience |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Outside-in acceptance test through the real entry point** (G2, G3) | skill step (implement) | "a new user-visible feature is started" / first a failing test that drives the real entry point (CLI, HTTP route, `main`) in domain words; done only when it passes / not covered: `implement` runs tests but has no test-first or acceptance step (l.11); `to-tickets` asks for end-to-end slices but not an e2e test | Agent failure mode it targets: units pass, nothing wires them (p7–9). New C27. |
| **Walking skeleton before features** (G3, G4) | skill step | "a new project or a new component with no build/deploy/test path" / first slice is build + deploy + one e2e test / partly covered: `to-tickets` tracer bullets | Converges with Thomas & Hunt Topic 12 tracer bullets (already traced to `to-tickets`). Folded into C27 notes. |
| **Listen to the tests** (G8, G9, G12, G16) | strengthens C24 | — | GOOS gives the catalogue C24 lacked. |
| **Watch it fail, check the message** (G5, G23) | strengthens C15 | — | Adds "and the failure message is the one you expected". |
| **Adapter + focused integration test; mock only your own types** (G10) | strengthens C25 | — | DEEPENING.md category 4 has the mock adapter but no adapter integration test (Inference from lines 23–25). |
| **Precise assertions; no flaky async waits** (G13, G28) | rule | "writing or changing a test" / assert only what the scenario drives; no fixed sleeps; assert the intermediate state / partly covered: `py-testing` l.37, l.47 (rg hits only) | Agent-relevant: runaway tests are green and vacuous. New C28. |
| **Working is not finished** (G21) | — | partly covered: C14 refactoring pass | Fold into C14 notes. |
| Stay close to home / roll back (G15) | strengthens C16 | — | — |
| Single list (G6) | strengthens C9 | — | — |

## Disagreements recorded

- Starter test: GOOS starts with the simplest success case (p41); Beck TDD's starter test is an operation that does nothing (see beck-tdd digest). Both agree on a test list.
- Mocks vs real collaborators: GOOS mocks roles heavily and rejects mocking classes (p235–237); `clean-code` reference.md l.159 calls mocking "every concrete collaborator behind a new interface" DIP cargo-cult and prefers real fakes. Both reject mocking third-party code directly. Recorded, not resolved.
- Beck's foreword says the style differs from his own TDD (p xv).
- Test granularity: GOOS has acceptance, integration and unit levels (p9–10); DEEPENING.md says old unit tests on shallow modules "become waste ... delete them" once interface tests exist. GOOS never discusses deleting unit tests (Inference from absence).

## Exemplar trace

- `codebase-design/DEEPENING.md` category 4 "True external (Mock)" (l.23–25): an injected port with a mock adapter matches G10 (adapter layer, mock your own role) [P GOOS p69–71]. GOOS also asks for focused integration tests of the adapter itself. DEEPENING.md does not mention these — Inference.
- DEEPENING.md "Tests should survive internal refactors" matches G13 (Ch 24) in idea; it cites no source.
- `to-tickets` tracer-bullet vertical slices: same idea as the walking skeleton (G3), which GOOS takes from Cockburn [S via book, p32]. The wording follows Thomas & Hunt ("tracer bullet"), not GOOS — Inference.

## Aged badly or does not transfer (Inference)

- jMock2/Hamcrest/Swing/XMPP mechanics (Appendices A–B, Chs 10–19) are tool-specific; the heuristics transfer, the code does not.
- Heavy interaction testing with mock roles fits Java-style OO. In languages with first-class functions, or with fast in-memory fakes, other approaches may be cheaper. The book itself trades fidelity for speed explicitly (p327).
- Stress tests "offer only a degree of reassurance" (p313); modern race detectors and property-based concurrency testers aren't covered.

## Side questions

- **Q3 (test discipline vs property tests):**
  - What it claims: tests drive design and are a design signal (G8); tests must be seen to fail with a useful message (G5, G14); acceptance tests must run end to end (G2) [P].
  - Closest to property thinking:
    - boundary examples before/on/after a deadline (p295)
    - stress tests built on "observable invariants" (p306), which the authors separate from design-by-contract invariants (p306 fn) [P]
  - No property-based or generated-input testing [P by absence].
  - Evidence: experience only.
  - Compared with the property-based-tests item (Inference): GOOS's discipline is example-based and protocol-focused; it complements property tests rather than conflicting. Its "test the test" stance (p308) is the same check C15 asks for.
- **Q4 (intent handover):**
  - glossary agreed with the buyers (p75)
  - acceptance criteria clarified by writing the acceptance test ("how we can tell when we're done", p6)
  - tests written to be readable "with someone else, even someone non-technical" (p264) [P]
  - no goal levels or use cases
- **Q1:** pre- and postconditions mentioned for narrow assertions (p255); DbC invariants (p306 fn); [Meyer91] *Eiffel: The Language* in the bibliography (p348) [P]. No DbC procedure.
- **Q2:** no number for duplication; "Programmer Hyper-Sensitivity" calls refactoring repeated code a judgment call: "I'm about to repeat this code with minor variations" vs "I don't understand it yet" (p172) [P].
- **Q5–Q8:** not stated in the source. Ports and adapters (p48, p201) touches Q8's architecture but not event sourcing or idempotency.

## INDEX.md check

Row "`Growing Object-Oriented Software, Guided by Tests.pdf`": "385 | Outside-in TDD; walking skeleton; mock roles, not objects; listen to the tests | Property-based tests item":
- content confirmed [P]
- 385 pages confirmed (pdfinfo)
- could add: test diagnostics/flexibility (Chs 23–24), async/concurrency testing (Chs 26–27), ISBN 978-0-321-50362-6
