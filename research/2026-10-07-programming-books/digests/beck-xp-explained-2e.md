# Digest: Beck with Andres, Extreme Programming Explained, 2nd ed.

- **Identity:** Kent Beck with Cynthia Andres, *Extreme Programming Explained: Embrace Change*, 2nd ed., Addison-Wesley, pub. date 2004-11-16, first printing November 2004, text © 2005 Pearson, ISBN 0-321-27865-8 [P] (pdf p1, p14–15). File `sources/beck-xp-explained-2e.pdf`, 294 PDF pages.
- **Pages read:** pdf p1–294, all: front matter, Chs 1–25, annotated bibliography.
- **Citation note:** this is a reflowed ebook PDF with no printed page numbers. Cited as chapter + pdf page.
- **Evidence type overall:** values/principles/practices framework, argued from the author's consulting experience. Data that appears:
  - one team's defect audit: all post-development defects came from solo programming (pdf p128) [P]
  - a client's cost/defect/release numbers (pdf p220) [P], which the bibliography sources to Poole & Huisman, IEEE Software 2001 (pdf p289) [S via book]
  - a Sabre interview with defect densities (pdf p227) [P; interviewee's claim]

  "Defect Cost Increase" is called "one of the few empirically verified truths" with no citation in the text (pdf p193) [P]. The author: "Practices are theories, predictions" (pdf p96) [P].

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| X1 | Values → principles → practices | Practices are concrete and checkable ("You either write a test before you change code or you don't."); values give them purpose; principles bridge [P]. | Ch 3, pdf p52–55 | framework |
| X2 | Simplest thing that could possibly work | "I'm not asking you to think about what is too simple to work, just to bias your thinking toward eliminating wasted complexity." [P]; simplicity depends on the audience [P]. | Ch 4, pdf p60 | opinion |
| X3 | Baby steps | "What's the least you could do that is recognizably in the right direction?" [P] | Ch 5, pdf p86 | heuristic |
| X4 | Failure as cheap learning | "If you're having trouble succeeding, fail." Kitchen timer: 15 minutes of design talk, then implement the options [P]. | Ch 5, pdf p83 | anecdote |
| X5 | Quality is not a control variable; scope is | Lowering quality only shifts work later; scope is the lever [P]; when no clean way fits the time, "do the job as well as you have time for now. Resolve to finish doing it the clean way later." [P] | Ch 5 pdf p84–85; Ch 12 pdf p184 | opinion |
| X6 | Self-similarity: test first at every scale | Quarter (themes), week (stories → system tests), hours (test list) [P]; the 1st edition's weekly cycle "was much more like a waterfall"; "Having the system-level tests before you begin implementation simplifies design, reduces stress, and improves feedback." [P] | Ch 5, pdf p75 | own revision |
| X7 | Weekly cycle: tests first, fully done | "Start the week by writing automated tests that will run when the stories are completed"; "fully implement the stories, not just do enough work to get the tests to pass" [P]. | Ch 7, pdf p110 | practice |
| X8 | Slack | Include droppable tasks; meet commitments; habitual overcommitment creates "unmanageable defect loads, dismal morale" [P]. | Ch 7, pdf p114–115 | practice + anecdote |
| X9 | Ten-minute build; CI within hours | Build and all tests in 10 minutes; partial test runs carry "the risk of error" [P]; integrate after no more than a couple of hours; integrate the complete product [P]. | Ch 7, pdf p116–119 | practice |
| X10 | Test-first | Fights scope creep ("code 'just in case'"); "If it's hard to write a test, it's a signal that you have a design problem, not a testing problem." [P]; static analysis/model checking could be used test-first ("no deadlocks") [P]. | Ch 7, pdf p120–121 | practice |
| X11 | Incremental design; once and only once | "the question is not whether or not to design, the question is when" [P]; "If I have the same logic in two places, I work with the design to understand how I can have only one copy." [P]; "Once and Only Once: data, structure, or logic should exist in only one place" [P]. | Ch 7 pdf p122–124; Ch 14 pdf p207 | heuristic |
| X12 | Light the lamps where you walk | "As you modify code, clean up a little. Resist the temptation to take your design improvements too far afield. ... Make a public list of bigger improvements" [P]; stage big changes by concentrating leaked assumptions as you touch code, until the change fits in a week [P]. | Ch 14, pdf p207–208; Ch 15 pdf p220 | procedure |
| X13 | Root-cause analysis for each escaped defect | (1) system-level test showing the defect, (2) smallest-scope unit test reproducing it, (3) fix until both pass ("If not, return to 2."), (4) "figure out why the defect was created and wasn't caught" and prevent the class; Five Whys [P]. | Ch 9, pdf p142–143 | procedure |
| X14 | Single code base | Temporary branches only, "never let it live longer than a few hours" [P]. | Ch 9, pdf p146 | practice |
| X15 | Incremental deployment | Big cut-over: "That trick never works."; the 9,000-contract migration story: 80% working, none deployed [P]. | Ch 9, pdf p138–139 | anecdote |
| X16 | Plan by scope with fixed estimates | List, estimate, budget, agree; "As you negotiate, don't change the estimates or the budget." [P]; "Plans are not predictions" [P]; yesterday's weather [P]; when behind: "Without the adjustment, you are working under a lie." [P]; "If the numbers are wrong, fix the numbers and communicate the consequences." [P] | Ch 12, pdf p183–188 | procedure |
| X17 | Testing as double-checking | "You say what you want a computation to do once when you write a test. You say it quite differently when you implement" [P]; "it is dangerous to copy the results of a calculation as its expected value. You've only thought it through once." [P]; two test sets (programmer, customer) [P]. | Ch 13, pdf p192–195 | principle |
| X18 | One broken test at a time | "I try to have only one broken test at a time."; tests built on unvalidated assumptions all have to change [P]. | Ch 13, pdf p198 | rule |
| X19 | End-to-end is further than you think | C3 payroll: "Our tests only went as far as the numbers" and the output files were wrong [P]. | Ch 17, pdf p236 | anecdote |
| X20 | Tests communicate architectural intent | Improve stress tests until the system breaks, then improve the architecture "just enough"; "If he saw a hole in a design he should write a failing test to point it out." [P] | Ch 10, pdf p159–160 | anecdote |
| X21 | Look for where work piles up | Theory of Constraints: "Draw your current process as a series of linked activities and look for where work piles up." [P] | Ch 11, pdf p175–180 | heuristic |
| X22 | Metrics are speedometers | "Trying to 'game' the numbers directly will not result in improvement of anything but the numbers" [P]. | Ch 10, pdf p165 | opinion |
| X23 | Rosetta Stone for paused projects | Brief guide: how to run build-and-test, where to start learning [P]. | Ch 15, pdf p218 | practice |
| X24 | Traceability chain | line ← test ← system test ← story ← dates; XP has it but doesn't record it [P]. | Ch 15, pdf p222 | procedure |
| X25 | Requirements as just-in-time activity | Overproduction waste: fat requirements, unused architecture, unintegrated code, unread documentation [P]. | Ch 19, pdf p245 | opinion (TPS analogy) |
| X26 | Reversion | "Programmers who know better still change code without writing a failing test first." [P] | Ch 20, pdf p248 | observation |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Escaped-defect follow-up** (X13) | skill step (debug/fix) | "fixing a bug that reached the user or main" / write the system-level repro, then the smallest unit repro, fix, then answer "why was it created and why wasn't it caught?" and propose one prevention / partly covered: engineering-discipline §4 l.75 "Write a test that reproduces it, then make it pass" covers steps 1–3; no step 4 | New C29. Check Agans (Batch 1) for convergence. |
| **Don't copy computed output into the expected value** (X17) | rule (testing) | "writing an expected value for a test" / derive it independently (by hand, from the spec), never by running the code under test / not covered | Related: GOOS "Double-Entry Values" p109 ("The critical question is, what do we think we're testing?") and its computed-vs-literal discussion p127 (see GOOS notes); 2 books. Folded into C28 as a clause. |
| **Light the lamps / leave a public list** (X12) | strengthens C9 (list) and conflicts with C4 scope | — | Same tension as C4 vs engineering-discipline §3: XP says clean up "a little" where you work, but not "too far afield". |
| **Fix the numbers, don't hide the slip** (X16) | strengthens failure-evidence | — | Restates the user's rule for plans; no new candidate. |
| End-to-end is further than you think (X19) | strengthens C27 | — | Independent anecdote for acceptance-test-first. |
| Test-first, one broken test at a time (X10, X18) | covered by C15/C26 and Beck TDD | — | — |
| Rewrite/start-over (Ch 17) | strengthens C19 | — | C3 restart was chosen with three options laid out for the CIO (pdf p234). |

## Disagreements recorded

- Duplication (Q2): XP removes duplication at two copies ("same logic in two places", pdf p123; Once and Only Once, pdf p207); the rule of three (Roberts via Fowler) waits for the third. Beck is consistent across Implementation Patterns, TDD and here.
- Design up front: XP treats McConnell's "Little Design Up Front / Enough Design Up Front" as a strawman. Its alternative to design-first is "designing after implementing" (pdf p202) [P]. This is Q5 material (see below).
- Shared code: "If something is wrong with the system and fixing it is not out of scope for what I'm doing right now, I should go ahead and fix it" (pdf p144). engineering-discipline §3 says mention, don't fix. Same tension as C4.
- Documentation: "Extensive internal documentation" violates mutual benefit (pdf p72), yet "We don't have to write documentation because we're extreme" is called contempt for communication (pdf p257). Beck also gives a Rosetta Stone document (pdf p218).

## Exemplar trace

- `to-tickets` vertical slices that each deliver "the end-to-end behaviour ... from the user's perspective" match XP stories as "units of customer-visible functionality" (pdf p108) [P XP] — Inference on lineage.
- engineering-discipline §4 "Fix the bug → Write a test that reproduces it" matches X13 steps 1–3; it lacks the system-level test and the why-not-caught step.

## Aged badly or does not transfer (Inference)

- Index cards on a wall ("Every attempt I've seen to computerize stories has failed", pdf p108, p188) predates modern trackers; the point (interaction around stories) transfers, the medium doesn't.
- Pair programming, sit together, energized work, HR, pay-per-use: team/organizational practices with no direct agent analogue. Pairing's "keep each other on task" and "hold each other accountable" map loosely to a reviewer agent.
- Defect densities and productivity numbers come from interviewees and clients, not controlled studies.

## Side questions

- **Q4 (intent handover):**
  - stories are "units of customer-visible functionality", estimated early, and "requirement" is called the wrong word (pdf p108)
  - stories are turned into system-level tests at the start of the week, and testers ask "what if login fails three times?" (pdf p157)
  - the bibliography names Jacobson et al. 1992: "My source for driving development from stories (use cases)." (pdf p288) [P]
  - a proxy customer leads to "tests that don't reflect the real acceptance criteria" (pdf p136) [P]
  - no goal levels
- **Q2:** two copies trigger the refactoring (X11) [P]; no rule of three.
- **Q1:** bibliography: Meyer OOSC: "Design by contract is an alternative or extension to unit testing." (pdf p292) [P].
- **Q5:** McConnell *Code Complete* 2nd ed. appears twice. The construction metaphor and the LDUF/ENUF quote are criticized (pdf p202), and the bibliography calls it "What you need to know to be a professional developer" (pdf p292) [P]. No McConnell data is used.
- **Q3:** testing as double-checking with independent expected values (X17) [P]; static checks and model checking used test-first (pdf p120, p196–197) [P]. Property-based testing is not mentioned [P by absence].
- **Q6–Q8:** not stated in the source.

## INDEX.md check

Row "`Extreme-programming-explained-embrace-change-2.pdf`": "Beck, *Extreme Programming Explained*, 2nd ed. | 294 | Values and practices; short feedback loops; pair programming | Mistake log (feedback loops)":
- content confirmed [P]
- 294 pages confirmed (pdfinfo)
- could add: co-author Cynthia Andres; ISBN 0-321-27865-8; root-cause analysis (pdf p142–143), which fits the "Mistake log" item better than pair programming
