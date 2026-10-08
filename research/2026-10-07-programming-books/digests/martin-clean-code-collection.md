# Digest: Martin, The Robert C. Martin Clean Code Collection

- **Identity:** Robert C. Martin, *The Robert C. Martin Clean Code Collection*, Pearson, © 2012, ISBN-13 978-0-13-291122-1. It bundles two books:
  - *Clean Code: A Handbook of Agile Software Craftsmanship*, with chapters by Object Mentor co-authors (Ottinger, Feathers, Grenning, Langr, Wampler, Schuchert), © 2009, ISBN-13 978-0-13-235088-4, ninth printing April 2011
  - *The Clean Coder: A Code of Conduct for Professional Programmers*, © 2011, ISBN-13 978-0-13-708107-3, second printing August 2011

  [P] (front matter of each book). File `sources/martin-clean-code-collection.epub`.
- **Pages read:** all of the `.txt` (lines 1–8809): both books, front matter, every chapter and appendix, the epilogue and the footnotes. Both indexes were skimmed. *Clean Code* Appendix B (SerialDate listings) and Appendix C (cross-references) survive in this extract as titles only.
- **Citation note:** this is an EPUB with no pages. Cited as **CC** (*Clean Code*) or **Coder** (*The Clean Coder*) + chapter + section, e.g. "CC Ch 3 §Small!".
- **Evidence type overall:** strong opinion from long practice. The book says so itself:
  - "We will present these opinions as absolutes"; also "don't make the mistake of thinking that we are somehow 'right' in any absolute sense" [P] (CC Ch 1 §Schools of Thought)
  - "This is not an assertion that I can justify. I can't provide any references to research that shows that very small functions are better." [P] (CC Ch 3 §Small!)

  Data that appears:
  - the author's own file-length and line-width measurements of 7 Java projects, flagged in a footnote as not statistically precise [P] (CC Ch 5 §Vertical Formatting, fn 1)
  - FitNesse coverage and bug counts [P] (Coder Ch 1, Ch 5)
  - ConTest instrumentation failure rates [P] (CC App A)
  - TDD defect-reduction studies cited in a bibliography: Maximilien & Williams; George & Williams 2003; Janzen & Saiedian 2005; Nagappan et al. 2008 [S via book] (Coder Ch 5); Nagappan 2008 checked: partly (40–90% fewer defects, i.e. 1.6×–11×, plus 15–35% more time), source-checks.md
  - "The jury is in ... TDD works" is asserted, not argued [P] (Coder Ch 5 §The Jury Is In).

  The case studies (CC Chs 14–16) are worked refactorings with every step shown.

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| M1 | Boy Scout Rule | "Leave the campground cleaner than you found it": one name, one function, one duplication per check-in [P]. | CC Ch 1 §Boy Scout Rule; Coder Ch 1 §Do No Harm to Structure | rule |
| M2 | Names reveal intent | "If a name requires a comment, then the name does not reveal its intent." [P]. Also: no disinformation or noise words, one word per concept, no puns, length ∝ scope, names describe side effects (`createOrReturnOos`) [P]. | CC Ch 2; Ch 17 N1–N7 | rules |
| M3 | Small, one thing, one level | Functions do one thing: "if you can extract another function from it with a name that is not merely a restatement of its implementation" it does more than one [P]. Stepdown rule; 0–2 arguments; no flag arguments [P]. | CC Ch 3; Ch 17 G30, G34, F1–F3 | opinion |
| M4 | Write dirty, then clean | "When I write functions, they come out long and complicated ... I also have a suite of unit tests that cover every one of those clumsy lines ... I don't write them that way to start." [P] "To write clean code, you must first write dirty code and then clean it." [P] | CC Ch 3 §How Do You Write; Ch 14 | experience |
| M5 | Comments are failures | "Comments are always failures" [P]. Good kinds: legal, intent, warning, amplification, TODO, public API docs. Commented-out code: "Just delete the code. We won't lose it." [P] | CC Ch 4; Ch 17 C1–C5 | opinion |
| M6 | Error handling | Exceptions over error codes; write the try-catch-finally first and test-drive the exception path; give context in exceptions; wrap third-party APIs; Special Case objects; don't return or pass null [P]. | CC Ch 7 (Feathers) | rules |
| M7 | Learning tests at boundaries | Learning tests are "controlled experiments that check our understanding of that API"; rerun them on each new release; write the interface you wish you had for code that doesn't exist yet, plus an adapter and a fake [P]. | CC Ch 8 (Grenning) | procedure |
| M8 | Test code is production code | A team that let its tests rot threw the suite away, then saw defects rise and the code rot [P]. F.I.R.S.T.; one concept per test [P]. | CC Ch 9 | anecdote + rules |
| M9 | Single concept exposes missing cases | Rewriting a mixed `addMonths` test as given/when/then statements revealed the general rule and a missing case (Feb 28) [P]. | CC Ch 9 §Single Concept per Test | example |
| M10 | Small classes; 25-word description | Describe the class in about 25 words "without using the words 'if,' 'and,' 'or,' or 'but'"; "If we cannot derive a concise name for a class, then it's likely too large" [P]. | CC Ch 10 | heuristic |
| M11 | Change prompts the redesign | "the primary spur for taking action should be system change itself ... as soon as we find ourselves opening up a class, we should consider fixing our design" [P]. | CC Ch 10 §Organizing for Change | rule |
| M12 | Not a rewrite: tests then tiny steps | Splitting PrintPrimes was "not a rewrite": first a test suite pinning the old behavior, then "a myriad of tiny little changes ... After each change the program was executed" [P]. Args took about 30 steps, tests green between each [P]. | CC Ch 10; Ch 14 | worked example |
| M13 | Stop adding features when the mess grows | "So I stopped adding features and started refactoring" [P]. "One of the best ways to ruin a program is to make massive changes to its structure in the name of improvement" [P]. | CC Ch 14 §So I Stopped, §On Incrementalism | worked example |
| M14 | Run all test layers | Unit tests missed a behavior that the FitNesse acceptance tests caught; fix: "I added a new unit test that invoked all the FitNesse tests" [P]. | CC Ch 14 §String Arguments, fn 2 | anecdote |
| M15 | Understand the algorithm | "It is not good enough that it passes all the tests. You must know that the solution is correct." [P] "Being unsure what your code does is just laziness." [P] | CC Ch 17 G21, fn 10 | rule |
| M16 | Overridden safeties | "Turning off failing tests and telling yourself you'll get them to pass later is as bad as pretending your credit cards are free money." [P] | CC Ch 17 G4 | rule |
| M17 | Boundary conditions; bugs congregate | "Don't rely on your intuition. Look for every boundary condition and write a test for it." [P] "When you find a bug in a function, it is wise to do an exhaustive test of that function." [P] Patterns of failure and of coverage are revealing [P]. | CC Ch 17 G3, T5–T8; Ch 16 | rules + example |
| M18 | Ignored test as a question | A test that is commented out or `@Ignore`d can express an open question about unclear requirements [P]. | CC Ch 17 T4; Ch 16 §First, Make It Work | rule |
| M19 | Duplication | "one of the most important rules in this book"; similar algorithms count too (Template Method / Strategy) [P]. Eliminate it "even in just a few lines of code" [P]. | CC Ch 17 G5; Ch 12 | rule |
| M20 | Concurrency testing | Keep thread code separate; get the non-threaded code working first; "Do not ignore system failures as one-offs"; jiggle; Monte Carlo test runs [P]. Debug output that makes a race "disappear" leaves the bug in place [P]. | CC Ch 13; App A, fn 4 | rules |
| M21 | QA should find nothing | Releasing code you don't know works is unprofessional. When QA finds something, "figure out why those bugs managed to escape your notice and do something to prevent it from happening again" [P]. | Coder Ch 1, Ch 8 | rule |
| M22 | Saying no; no "try" | "OK, I'll try" without a new plan "is fundamentally dishonest" [P]. Instead negotiate the best outcome, e.g. "What part of the login page do you need working by tomorrow?" plus an explicit list of what the mock-up won't do [P]. | Coder Ch 2 | dialogue examples |
| M23 | Language of commitment | Noncommitment words: need/should, hope/wish, let's. Commitment: "I will ... by ..." Commit only to actions you control; "raise a red flag as soon as possible" [P] (Osherove). | Coder Ch 3 | rule |
| M24 | Don't trade disciplines for a date | "He won't get done faster if he doesn't write his tests ... breaking disciplines only slows us down" [P]. Crisis discipline: follow the same disciplines in a crisis, or you don't believe in them [P]. | Coder Ch 3 §Committing with Discipline; Ch 11 | opinion |
| M25 | False delivery; define done | "Perhaps the worst of all is saying you are done when you know you aren't"; a client defined done as "checked-in", code not even compiling [P]. Done means automated acceptance tests pass [P]. | Coder Ch 4 §False Delivery; Ch 7 | rule + anecdote |
| M26 | Lateness | "Early detection and transparency"; three dates (best / nominal / worst) updated daily; "Do not incorporate hope into your estimates!" [P]. | Coder Ch 4 §Being Late, §Hope | procedure |
| M27 | Acceptance tests remove ambiguity | A log-backup dialogue shows each side leaving with a different meaning [P]. DeMarco: "An ambiguity in a requirements document represents an argument amongst the stakeholders." [S via book]. The tester's questions plus given/when/then tests resolve it [P]. Never pass a test you think is wrong in silence; negotiate with its author [P]. | Coder Ch 7 | dialogue example |
| M28 | Stop the presses | A broken CI build is an emergency. A team pulled failing tests from the build, forgot them, and the customer found the bugs [P]. "we never check in code that doesn't pass all the tests" [P]. | Coder Ch 7; App A | rule + anecdote |
| M29 | Rule of Holes; mess inflection point | "When you are in one, stop digging" [P]. Once you see the design was wrong, "going back will never be easier than it is now" [P]. | Coder Ch 9 §Blind Alleys, §Marshes | opinion |
| M30 | Settle arguments with data | Beck: "Any argument that can't be settled in five minutes can't be settled by arguing" [S via book]. Get data, or pick one path with a deadline and abandonment criteria [P]. | Coder Ch 9 §Arguments | heuristic |
| M31 | Estimates are distributions | "An estimate is not a number. An estimate is a distribution." [P] PERT: μ = (O+4N+P)/6, σ = (P−O)/6 [P]. | Coder Ch 10 | method |
| M32 | Know the domain, challenge the spec | "the worst kind of unprofessional behavior to simply code from a spec without understanding why that spec makes sense ... recognize and challenge specification errors" [P]. | Coder Ch 1 §Know Your Domain; Ch 4 §Preparedness | rule |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Say no with an offer** (M22, M23, M26) | rule | "the request can't be met as asked: scope, date, or feasibility" / no "I'll try"; state what can't be done, offer the part that can ("what part do you need?") with an explicit list of what's missing, and raise the flag at once / partly covered: failure-evidence (report honestly), engineering-discipline §1 (push back) | New C30. Agent failure mode: agreeing, then delivering a partial result silently. |
| **Escaped-defect follow-up** (M21, M17) | strengthens C29 | — | Adds "exhaustively test near the bug" (T6). |
| **Understand before done** (M15, M20 fn 4) | strengthens C22 | — | — |
| **Never weaken a failing test** (M16, M28) | strengthens C26 | — | M18 is a nuance: a *new* test for an open requirement question may be ignored if it is labeled as a question; an existing failing test may not. |
| **Stop adding features; tests then tiny steps** (M12, M13, M29) | strengthens C16, C19, C20 | — | — |
| **Boy Scout Rule** (M1) | strengthens C4 | — | Sharpens the conflict with engineering-discipline §3. |
| **Concise name / 25-word description** (M10) | strengthens C17 | — | Converges with GOOS "No And's, Or's, or But's" (p51). |
| **Learning tests** (M7) | strengthens C25 | — | — |
| **All test layers run before done** (M14, M25) | strengthens C27 | — | — |

## Disagreements recorded

- **Function length:** "Functions should hardly ever be 20 lines long" (CC Ch 3) vs Ousterhout's deep modules and his warning against over-splitting (see that digest). Martin admits he has no research for the claim.
- **Comments:** "always failures" (CC Ch 4) vs Ousterhout's interface comments first. Closer to Fowler and Beck.
- **Disabling tests:** G4 says turning off failing tests is like treating credit cards as free money. Yet T4 allows ignored tests as questions, and Ch 16 keeps new desired-behavior tests commented out while refactoring. Beck TDD says commenting out tests is "strictly verboten". C26 keeps the strict form for *existing* tests.
- **Dead code:** "Give it a decent burial" (G9) and the Boy Scout Rule vs engineering-discipline §3 ("mention it — don't delete it").
- **Coverage:** Coder demands "100% test coverage" (Ch 1) and calls ~90% the floor (Ch 5, fn 3). Most other Batch 1 books treat coverage as a diagnostic.
- **Overtime and hours:** Coder recommends 60-hour weeks (40 employer + 20 career, Ch 1). XP Explained calls for energized work; Coder Ch 11 tells the author's own story of quitting overwork.
- **Duplication (Q2):** G5 has no threshold, and Ch 12 removes "even just a few lines"; Fowler's rule of three waits for the third copy.

## Exemplar trace

- `config/skills/clean-code/SKILL.md` (read in full at 13:31) is a critical reading of this book plus *Clean Architecture*. It keeps M2 (intent-revealing names) and M3 read as "one abstraction level", and it explicitly rejects "split ... because it exceeds an arbitrary line count", "micro-functions" and "TDD theater". reference.md l.3 says it is "Distilled from Clean Code, Clean Architecture, and SOLID". This matches the Inference under "Aged badly" below.
- The skill covers design judgment only. The *Clean Coder* half (M21–M32: honesty about done, saying no, estimates, acceptance tests) has no counterpart in it (Inference from SKILL.md content).
- The C27 "acceptance test defines done" idea in Coder Ch 7 matches `to-tickets`' "end-to-end behaviour" acceptance criteria in idea; no citation in the skill (Inference).

## Aged badly or does not transfer (Inference)

- Java-specific heuristics (J1 wildcard imports, J2, javadoc rules, EJB/AOP in CC Ch 11) are dated.
- The absolutist tone ("The jury is in", 60-hour weeks, writing the company a check for a bug) is advocacy, not evidence.
- Pairing, meetings and focus-manna (Coder Chs 9 and 12) are about team habits; there's no direct agent analogue beyond "ask for help".
- "Small functions" without data is not a safe agent rule on its own. M3 is best read as "one level of abstraction", which several other books support.

## Side questions

- **Q2:**
  - duplication is "one of the most important rules", with no rule of three (G5) [P]
  - Jeffries' quote in CC Ch 1 puts duplication first among the qualities he looks at (§What Is Clean Code) [P]
- **Q3:**
  - TDD via the Three Laws (CC Ch 9, Coder Ch 5), F.I.R.S.T., and coverage as a target [P]
  - closest to generated testing: concurrency "Monte Carlo Testing", randomly changing tuning values on a test server (CC App A) [P]
  - no property-based testing [P by absence]
- **Q4:**
  - acceptance tests written collaboratively define done; late precision (acceptance tests are written a few days before the work) [P]
  - "the more precise you make your requirements, the less relevant they become" [P]
  - an ambiguity in requirements is an unresolved stakeholder argument [S via book: DeMarco]
  - know the domain and challenge the spec (Coder Ch 7, Ch 1)
  - no use cases or goal levels
- **Q5:**
  - PERT's beta-distribution assumption is cited to McConnell, *Software Estimation* (2006), Fig. 1-3 (Coder Ch 10, fn 3) [S via book]
  - no *Code Complete* data
- **Q1:** assertions as "good documentation" that don't stop a runtime null (CC Ch 7 §Don't Pass Null) [P]; no DbC.
- **Q6–Q8:** not stated in the source.

## INDEX.md check

Row "`Clean Code Collection - Robert C. Martin.epub`": "Martin, *The Clean Code Collection* (*Clean Code* + *The Clean Coder*), 2011 | epub | Naming, small functions, smells; professionalism and saying no | Explore item":
- content confirmed [P]
- the collection's copyright is 2012; the component books are 2009 and 2011 [P]
- could add: collection ISBN 978-0-13-291122-1; acceptance testing and estimation (Coder Chs 7 and 10)
