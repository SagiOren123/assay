# Digest: Fowler, Refactoring, 2nd edition

- **Identity:** Martin Fowler (with Kent Beck), *Refactoring: Improving the Design of Existing Code*, 2nd ed., Pearson/Addison-Wesley, © 2019, ISBN 978-0-13-475759-9 [P] (pdf p2–4). File `sources/fowler-refactoring-2e.pdf`, 455 PDF pages. Examples in JavaScript.
- **Pages read:** pdf p1–453, all text pages (p454–455 blank). This copy is an online-reader export: no printed page numbers, and it lacks the bibliography, index and inside-cover smell/refactoring tables. Not a reading gap; noted as a property of the copy.
- **Citation note:** cited as chapter/section + pdf page. The book's own cross-references, e.g. "Extract Function (106)", are printed page numbers of the catalog.
- **Evidence type overall:** experience report and worked examples. Fowler calls the Design Stamina Hypothesis a hypothesis he "can't prove" [P] (Ch 2, pdf p61). One cited study: Forsgren et al. on CI [S via book] (pdf p71).

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| R1 | Refactor first, then add the feature | "When you have to add a feature to a program but the code is not structured in a convenient way, first refactor the program to make it easy to add the feature, then add the feature." [P] Change drives refactoring: code that never needs to change can be left alone [P]. | Ch 1, pdf p8–9 | experience |
| R2 | Self-checking tests first | "Before you start refactoring, make sure you have a solid suite of tests. These tests must be self-checking." [P] | Ch 1, pdf p10 | experience |
| R3 | Small steps, test and commit after each | "Refactoring changes the programs in small steps, so if you make a mistake, it is easy to find where the bug is." [P]; commit after each successful refactoring, squash before push [P]; when a test fails and the cause isn't obvious, "revert to my last good commit and redo what I just did with smaller steps" [P]. | Ch 1, pdf p13–14, p28; Ch 6 Inline Function pdf p135 | experience |
| R4 | Definition | Refactoring (noun): "a change made to the internal structure of software to make it easier to understand and cheaper to modify without changing its observable behavior." [P]; "If someone says their code was broken for a couple of days while they are refactoring, you can be pretty sure they were not refactoring." [P]; bugs noticed while refactoring stay until after [P]. | Ch 2, pdf p56–57 | definition |
| R5 | Two hats (Beck) | Adding functionality vs refactoring are distinct activities; always know which hat you wear [P]. | Ch 2, pdf p57–58 | experience |
| R6 | **Rule of three (Don Roberts)** | "Here's a guideline Don Roberts gave me: The first time you do something, you just do it. The second time you do something similar, you wince at the duplication, but you do the duplicate thing anyway. The third time you do something similar, you refactor." [P] | Ch 2 "When Should We Refactor?", pdf p62 | attributed guideline |
| R7 | Kinds of refactoring | Preparatory (Jessica Kerr), comprehension (move understanding from head into code), litter-pickup ("If it's easy to change, I'll do it right away. If it's a bit more effort to fix, I might make a note of it and fix it when I'm done") [P]; mostly opportunistic, planned refactoring rare [P]; Beck: "make the change easy (warning: this may be hard), then make the easy change" [P]. | Ch 2, pdf p62–65 | experience |
| R8 | Separate refactoring commits? | "I'm not convinced of this ... separating refactoring commits is not a self-evident principle—it's only worthwhile if it makes life easier." [P] | Ch 2, pdf p65 | opinion |
| R9 | Long-term refactoring; branch by abstraction | Move the code a little whenever anyone passes through the refactoring zone; introduce an abstraction to swap libraries [P]. | Ch 2, pdf p65 | experience |
| R10 | Economic, not moral, justification | "The point of refactoring isn't to show how sparkly a code base is—it is purely economic." [P] | Ch 2, pdf p68–69 | opinion |
| R11 | Published interfaces; ownership | Keep the old declaration as a pass-through and deprecate; prefer team code ownership [P]. | Ch 2, pdf p69–70 | experience |
| R12 | CI over long branches | Long feature branches make refactoring painful; integrate at least daily [P]; cites Forsgren et al. [S via book]. | Ch 2, pdf p70–71 | experience + cited study |
| R13 | Legacy code | No tests → "get a copy of Working Effectively with Legacy Code [Feathers]"; refactor in relevant pieces, more in areas visited often [P]. | Ch 2, pdf p72–73 | pointer |
| R14 | Database refactoring / parallel change | Small migrations; spread over releases: add new field, write both, move readers, remove old ("parallel change ... expand-contract") [P]. | Ch 2, pdf p73–74 | experience |
| R15 | YAGNI with refactoring | "any flexibility that complicates the software has to prove itself before I include it"; estimate how hard a later refactoring would be, add flexibility now only if substantially harder later [P]. | Ch 2, pdf p75 | opinion |
| R16 | Performance | Most of the time ignore performance while refactoring, tune after with a profiler; Ron Jeffries: "measure performance, don't speculate" [P]; back out tuning changes that don't help [P]. | Ch 1 pdf p27; Ch 2 pdf p77–80 | experience |
| R17 | Tools: syntax tree vs text | Text search/replace can't be trusted without tests; AST-based refactoring is reliable; static typing makes rename safe; language servers [P]. | Ch 2, pdf p81–83 | experience |
| R18 | Smells (Beck & Fowler) | 24 smells incl. Mysterious Name ("When you can't think of a good name for something, it's often a sign of a deeper design malaise"), Duplicated Code, Long Function, Global Data, Mutable Data, Divergent Change, Shotgun Surgery, Feature Envy ("put things together that change together"), Data Clumps (delete-one test), Primitive Obsession, Speculative Generality ("only users of a function or class are test cases"), Comments as deodorant [P]; "no set of metrics rivals informed human intuition" [P]. | Ch 3, pdf p85–99 | experience |
| R19 | Long functions vs semantic distance | "the programs that live best and longest are those with short functions"; "whenever we feel the need to comment something, we write a function instead"; the key is "the semantic distance between what the method does and how it does it" [P]; "any function with more than half-a-dozen lines of code starts to smell" [P]. | Ch 3 pdf p87; Ch 6 Extract Function pdf p123 | opinion |
| R20 | Building tests | "Make sure all tests are fully automatic and that they check their own results." [P]; "Always make sure a test will fail when it should." (inject a fault) [P]; risk-driven, not every public method; "It is better to write and run incomplete tests than not to run complete tests." [P]; placeholder → actual value → inject fault → revert [P]; fresh fixture per test [P]; probe boundaries (empty, zero, negative, blank) [P]; "When you get a bug report, start by writing a unit test that exposes the bug." [P]; coverage only shows untested areas [P]. | Ch 4, pdf p100–117 | experience |
| R21 | Catalog format | Name, sketch, motivation, mechanics, examples; mechanics double as a checklist; "the trickier the situation, the smaller the steps" [P]. | Ch 5, pdf p118–120 | format |
| R22 | Migration mechanics with searchable temp names | Extract new function under a temporary greppable name (zz_, xxNEW), inline callers one at a time, rename back; for published APIs, deprecate and wait [P]. | Ch 6 Change Function Declaration pdf p143–150; Ch 8 pdf p243, p248 | procedure |
| R23 | Assertion as hypothesis test | "It is my hypothesis is that I can just calculate it—I can test that hypothesis by using Introduce Assertion" [P]; run with an assertion or log before switching shared data [P]. | Ch 9 pdf p278; Ch 8 Move Field pdf p240 | procedure |
| R24 | Introduce Assertion | "Failure of an assertion indicates a programmer error. ... Assertions should be written so that the program functions equally correctly if they are all removed" [P]; only for things that need to be true; external data gets first-class validation, not assertions [P]. | Ch 10, pdf p338–341 | opinion |
| R25 | Command–query separation | "any function that returns a value should not have observable side effects" (caching is fine) [P]. | Ch 11, pdf p343 | principle |
| R26 | Pure core, I/O shell | Replace Query with Parameter to gain referential transparency; "modules consisting of pure functions which are wrapped by logic that handles the I/O" [P]. | Ch 11, pdf p366–367 | opinion |
| R27 | Inheritance first, delegation when it rubs | "Favor a judicious mixture of composition and inheritance over either alone" [P]. | Ch 12, pdf p424–425, p447–448 | opinion |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Refactoring pass with mechanics** (R3, R4, R5, R21, R22) | skill (`refactoring-pass`) | actionable / "restructure without behavior change" / output: named refactorings applied, tests green after each, commit per step / **not covered**: `clean-code` (13b8bb2) names a `refactoring-pass` skill that does not exist | The named catalog is the vocabulary; the rhythm (small step, test, commit, revert-to-green) is the procedure. |
| **Test can fail** (R20, R23) | rule | "after writing or keeping a test" / the test was seen to fail with an injected fault / converges with Feathers F18 ("mutate the code and see the test fail") / partly covered: `improve-codebase-architecture` reproduces defects; `verify` does not require a failing run | Strong, cheap, checkable. |
| **Revert-to-green on surprise** (R3) | rule | "a test fails during a refactoring and the cause isn't seen at once" / `git checkout` to last green, redo in smaller steps / not covered | Counters agents' tendency to debug forward through a broken refactor. |
| **Preparatory refactoring as a separate step** (R1, R7) | step in an implement skill | "a feature lands in awkwardly structured code" / output: a behavior-preserving commit first, then the feature / partly covered: `to-tickets` says "Make the change easy, then make the easy change" | Convergence: Beck (quoted), Fowler; check Tidy First?. |
| **Smell catalog review** (R18) | step in a review agent | "reviewing a diff" / each finding names a smell + the refactoring that addresses it / partly covered: `clean-code` lists some smells | Merge with C1 (Ousterhout red flags) as one named-vocabulary reviewer. |
| **Parallel change for published interfaces** (R11, R14, R22) | rule/skill step | "changing an API, schema or CLI flag others use" / old form kept as pass-through until callers migrate / covered: `to-tickets` "expand–contract" for wide refactors | Strengthens: extend from ticket planning to any single change touching a published interface. |

## Disagreements recorded

- Long functions: Fowler/Beck "much more aggressive about decomposing functions" (R19, pdf p87) vs Ousterhout O8 ("length by itself is rarely a good reason for splitting up a method"). `clean-code` (13b8bb2) sides with Ousterhout ("Split when it mixes phases ... not because it exceeds an arbitrary line count").
- Comments: Fowler "first try to refactor the code so that any comment becomes superfluous" (R18, pdf p99) vs Ousterhout comments-first (O22). Partial: Fowler keeps "why" and "not sure" comments (pdf p99).
- Separate refactoring commits: Fowler "not convinced" (R8, pdf p65) vs Feathers F9 (tool-only refactors kept apart) and Beck *Tidy First?* (to check).

## Exemplar trace

- `to-tickets` (13b8bb2) "Make the change easy, then make the easy change" and its "expand–contract" sequencing for wide refactors match R7 (Beck quote, pdf p64) and R14 ("parallel change ... expand-contract", pdf p74) [P]. Inference: these two skill rules come from this book's lineage.
- `codebase-design` "deletion test" resembles Fowler's data-clump "delete one" test (pdf p92) and Extract Class "remove a piece of data or a method" test (pdf p209) in form, but its source is Ousterhout (see that digest) — Inference.

## Aged badly or does not transfer (Inference)

- JavaScript-specific details (getters/setters, `Object.assign`, lodash `cloneDeep`) date to 2018; the mechanics transfer.
- "Don't tell [your manager]" (pdf p67) is advice for human professionals; for an agent the opposite holds: every refactoring should be visible and reviewable by the user.
- Rule of three is stated as a human heuristic; for an agent writing code in one session, "third time" is often within minutes, so the rule needs a scope (same session vs codebase history).

## Side questions

- **Q2 (rule of three):** "Here's a guideline Don Roberts gave me: The first time you do something, you just do it. The second time you do something similar, you wince at the duplication, but you do the duplicate thing anyway. The third time you do something similar, you refactor." [P] (Ch 2, pdf p62). Whose rule: Don Roberts', as given to Fowler. Compare with the 1999 edition in that digest.
- Q1 (design by contract): related material only — Introduce Assertion (R24, pdf p338–341) and CQS (R25, pdf p343), both [P]; Meyer is not cited by name in what was read. Q3: Ch 4 test practice (R20) [P]; TDD described in one paragraph and "warmly recommend[ed]" (pdf p102) [P]; no property-based testing. Q4–Q8: not stated in the source.

## INDEX.md check

Row "Main points [U]": "Same as the 1st ed., examples in JavaScript; revised catalogue and smells" — confirmed (JS examples throughout; new smells e.g. Mutable Data, Loops, Global Data, Repeated Switches; "Switch statements" smell replaced, pdf p93) [P]. Identity (Pearson, © 2019, ISBN 978-0-13-475759-9, 455 pp.) confirmed (pdf p3–4).
