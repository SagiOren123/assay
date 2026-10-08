# Digest: Fowler, Refactoring, 1st edition (1999 PDF)

- **Identity:** Martin Fowler, with Kent Beck, John Brant, William Opdyke, Don Roberts, *Refactoring: Improving the Design of Existing Code*, 1st ed., Addison-Wesley, 1999 [P] (pdf p1, cover text). File `sources/fowler-refactoring-1999.pdf`, 337 PDF pages. Unofficial reflowed copy: the cover page says "Another stupid release 2002J"; no copyright page, no ISBN, no index. Examples in Java.
- **Pages read:** pdf p1–337, all. Cover blurb and table of contents (p1–5) skimmed; bibliography (p336–337) read.
- **Citation note:** footer numbers equal PDF pages throughout; cited as chapter + pdf page, as PROTOCOL asks. Not the printed book's pages (`programming_books/INDEX.md` notes the same).
- **Scope of this digest:** PROTOCOL plans this file for Q2 and the edition comparison. The 2e digest (`fowler-refactoring-2e.md`) holds the shared ideas; this digest lists what the 1999 text says differently or only here, plus the guest chapters (Ch 12–15) that 2e dropped.
- **Evidence type overall:** experience report and worked examples, as in 2e. Ch 13 (Opdyke) reports one case from his research group (Choices file system) [S via book] and cites Perry & Kaiser on testing inheritance [S via book].

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| F99-1 | **Rule of three (Q2)** | Same Don Roberts text as 2e ("The first time you do something, you just do it. The second time ... you wince at the duplication, but you do the duplicate thing anyway. The third time you do something similar, you refactor.") plus a tip box: "Three strikes and you refactor." [P] | Ch 2, pdf p49 | attributed guideline |
| F99-2 | No refactoring time set aside | "In almost all cases, I'm opposed to setting aside time for refactoring." Refactor when adding a function, fixing a bug, in code review [P]. | Ch 2, pdf p49–51 | opinion |
| F99-3 | Why refactoring works (Beck sidebar) | Programs are hard to modify when hard to read, duplicated, need new behavior in running code, or have complex conditionals [P]. | Ch 2, pdf p51 | experience |
| F99-4 | Indirection and parasitic indirection (Beck sidebar) | Indirection pays for sharing, intention vs implementation, isolating change, encoding conditionals; the second game is removing "parasitic indirection" that no longer pays [P]. Dropped in 2e. | Ch 2, pdf p52–54 | experience |
| F99-5 | Imagine the refactoring | For a design choice, "ask myself how difficult it would be to refactor from one design into another"; if easy, choose the simple design now [P]. 2e keeps the idea under YAGNI (R15). | Ch 2, pdf p56–58 | opinion |
| F99-6 | Debt metaphor (Cunningham) | Unfinished refactoring is debt that charges interest; "Not having enough time usually is a sign that you need to do some refactoring." [P] | Ch 2, pdf p56–57 | metaphor |
| F99-7 | Profile, don't guess (Garzaniti sidebar) | Payroll example: profiler found the slow spot; real measurements beat ideas [P]. | Ch 2, pdf p61–62 | anecdote |
| F99-8 | Tests made to fail first | "often when I'm writing tests, I start by making them fail ... I like to prove to myself that the test does actually run" [P]; a deliberate bug "to ensure the tests blow up" [P]. Same idea as 2e "Always make sure a test will fail when it should." | Ch 4, pdf p78; Ch 1, pdf p42 | experience |
| F99-9 | Bug report → unit test | Write a unit test that exposes the bug before fixing it [P]. Same in 2e. | Ch 4, pdf p80 | experience |
| F99-10 | Don't search and replace blindly | "Don't just search and replace blindly. Inspect each reference" [P]; the compiler misses inheritance, reflection, slow-compile cases [P]. | Ch 5, pdf p86–87 | experience |
| F99-11 | Patterns as targets | "Patterns are where you want to be; refactorings are ways to get there from somewhere else." [P] | Ch 5, pdf p87 | opinion |
| F99-12 | Semantic distance, not length | Extract Method: "length is not the issue. The key is the semantic distance between the method name and the method body" [P]. If you can't name it, don't extract [P]. | Ch 6, pdf p90 | opinion |
| F99-13 | Low-stakes decisions | "If it is difficult to make the decision, it probably does not matter that much." Choose by instinct; refactoring can change it later [P]. | Ch 7 Move Method, pdf p116 | opinion |
| F99-14 | Let the compiler find missed edits | Remove the old field/name so the compiler flags every reference you failed to redirect [P]. | Ch 7 Move Field, pdf p121; Ch 7 Inline Class, pdf p126 | procedure |
| F99-15 | Mark workarounds for search | Comment a foreign method "foreign method; should be in server" so a text search finds it later [P]. | Ch 7, pdf p132 | procedure |
| F99-16 | Check feasibility before you start | Bidirectional → unidirectional: "The most difficult part of this refactoring is checking that I can do it" [P]; "If it were complicated, I would give up on this refactoring." [P] | Ch 8, pdf p164, p166 | experience |
| F99-17 | Immutable values | Value objects should be immutable; a mutable value "causes no end of painful aliasing" [P]. | Ch 8, pdf p144, p149 | opinion |
| F99-18 | One client at a time | "The art is to work on one client at a time so that you can take small steps." [P] | Ch 8, pdf p180 | procedure |
| F99-19 | Guard clauses; one exit point rejected | Guard clause says "This is rare, and if it happens, do something and get out." [P]; "Clarity is the key principle: if the method is clearer with one exit point, use one exit point; otherwise don't." [P] | Ch 9, pdf p202 | opinion |
| F99-20 | Null object hides faults (Jeffries) | With null objects "things almost never blow up ... This can sometimes make it difficult to detect or find a problem" [P]. | Ch 9, pdf p211 | experience |
| F99-21 | Assertions: only what must be true | "Failure of an assertion indicates programmer error." [P]; "Use assertions only to check things that need to be true." [P]; "Always ask whether the code still works if an assertion fails. If the code does work, remove the assertion." [P] | Ch 9, pdf p217–218 | opinion |
| F99-22 | Command–query separation (Meyer cited) | "any method that returns a value should not have observable side effects. Some programmers treat this as an absolute rule [Meyer]. I'm not 100 percent pure on this" [P]. Concurrency: keep a third synchronized query-and-modify method (Doug Lea) [P]. | Ch 10, pdf p220, p225, p228 | principle (cites Meyer) |
| F99-23 | Precondition decides the exception type | Checked vs unchecked "hinges on whether it is the responsibility of the caller to test the balance"; if the caller must check, a violation is "a programming error ... I should use an unchecked exception" or an assertion [P]. | Ch 10, pdf p251–253 | principle |
| F99-24 | Exceptions are not conditionals | "Exceptions should be used for exceptional behavior ... They should not act as a substitute for conditional tests." [P]; put an assertion in the catch block to confirm it is unreachable before deleting it [P]. | Ch 10, pdf p255–257 | opinion + procedure |
| F99-25 | Don't freeze a poor interface | "Deal with the parameterization when you need it"; "Stable interfaces are good, but freezing a poor interface is a problem." [P] | Ch 10, pdf p236 | opinion |
| F99-26 | Back out to smaller steps | "If my tests throw a wobbly, I back out and make the changes the slow way." [P]; "If I run into a bug, I can back out and take the two smaller steps." [P] | Ch 10, pdf p222, p242 | experience |
| F99-27 | Look at the differences | Before pulling up near-duplicate methods, "look for the differences; often they show up behavior that I forgot to test for." [P] | Ch 11, pdf p260 | experience |
| F99-28 | Big refactorings (Beck & Fowler): nibble | Big refactorings take months; "nibble around the edges"; "Do as much as you need to achieve your real task. You can always come back tomorrow." [P]; the whole team must know a big refactoring is "in play" [P]. | Ch 12, pdf p293 | experience |
| F99-29 | Half-understood decisions choke code | "Accumulation of half-understood design decisions eventually chokes a program as a water weed chokes a canal." [P] | Ch 12, pdf p294 | metaphor |
| F99-30 | One step, not ten | "it is safer to take the refactoring one step at a time than to jump ten steps ahead to the already simplified design." [P] | Ch 12 Tease Apart Inheritance, pdf p299 | opinion |
| F99-31 | Biggest risk first | Separate domain from presentation: "pay attention to where your risk is"; address the biggest risk first [P]. | Ch 12, pdf p305–306 | opinion |
| F99-32 | Opdyke: safety by preconditions | Each refactoring has preconditions that preserve program properties; complex refactorings are composed of safe low-level ones; a tool refuses when it can't be sure and flags the reference to the user [P]. Limits of tests: "Testing all possible execution paths in a program is a computationally undecidable problem." [P] | Ch 13, pdf p321–322 | research summary |
| F99-33 | Opdyke: why developers don't refactor | Four reasons: don't know how, benefits are long-term, seen as overhead, might break the program [P]; Choices file system case: clone, then refactor shared code into abstract superclasses, later formats cheaper [S via book]. | Ch 13, pdf p313, p318–319 | case report |
| F99-34 | Roberts & Brant: tools change design | Cheap refactoring makes design mistakes cheap, so "less design needs to be done up front" [P]; tools need a program database (not grep, which "cannot differentiate between a variable named foo and a function named foo"), parse trees, speed, undo, IDE integration ("no one used it ... Once we integrated ... we used them extensively") [P]. | Ch 14, pdf p328–332 | experience |
| F99-35 | **Beck: stop when unsure, backtrack** | "Stopping is the strongest move in the refactorer's repertoire." [P]; "Stop when you are unsure." If the code is better, release; if not, throw away [P]; on a failing test after several unverified steps: "Go back to your last known good configuration. Replay your changes one by one." — replay ≈ ten minutes vs unbounded debugging [P]. | Ch 15, pdf p333–334 | experience |
| F99-36 | Beck: pick a goal; keep a list | "Get used to picking a goal." [P]; while refactoring, keep the code "computing exactly the same answers"; "Keep a list ... of things to change later" [P]; "A big refactoring is a recipe for disaster." [P] | Ch 15, pdf p334–335 | experience |
| F99-37 | Beck: refactor in pairs | Partner keeps steps small, sees consequences, signals when to quit: "When your partner doesn't understand what you are doing, it is a sure sign that you don't either." [P] | Ch 15, pdf p334–335 | experience |

## Edition comparison (1999 vs 2e)

- **Rule of three:** identical Don Roberts text in both [P] (1999 Ch 2 pdf p49; 2e Ch 2 pdf p62). Only the tagline differs: 1999 tip box "Three strikes and you refactor."; 2e "Or for those who like baseball: Three strikes, then you refactor." [P]
- **Dropped in 2e:** Beck's indirection sidebar (F99-4), the guest chapters Big Refactorings, Opdyke, Roberts & Brant, and Beck's "Putting It All Together" (F99-28 to F99-37) [P by absence in the 2e copy read]. Inference: the stop/backtrack advice (F99-35) survives in 2e only as "revert to my last good commit" (2e R3).
- **Kept with new framing:** test-must-fail (F99-8 → 2e R20), CQS (F99-22 → 2e R25; Meyer no longer named in what was read of 2e), assertions (F99-21 → 2e R24), semantic distance (F99-12 → 2e R19).
- **Changed:** smells: 22 in 1999 (incl. Switch Statements, pdf p68) vs 24 in 2e (Mysterious Name, Global Data, Mutable Data, Loops, Repeated Switches added; Switch Statements dropped) [P]. Catalog: Java/OO type-code refactorings (Ch 8) are partly replaced in 2e.

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Stop-when-unsure checkpoint** (F99-35, F99-36) | rule | "mid-refactor, the agent can no longer say why the next step preserves behavior" / stop; if the tree is better and green, keep it; else discard and report what was learned / not covered | Strengthens C16 (revert to green): adds the stop decision and the "release or flush" choice. Beck + Fowler 2e R3 + Feathers. |
| **Side-task list during a refactor** (F99-36) | rule line | "a bug or another improvement is spotted while refactoring" / write it to the list, keep behavior identical / covered by C9 (single-goal editing) | Strengthens C9: third author (Beck), same idea. |
| **Precondition owner decides error handling** (F99-23, F99-24) | rule line | "adding an error path" / state whose responsibility the check is; caller-owned violations are assertions/crashes, callee-owned are typed errors / partly covered by C3 | Strengthens C3; also Q1 material. |
| **Assertion review** (F99-21) | review checklist line | "an assertion is added" / it states a must-hold invariant; code would break if it failed / not covered | Small; may fold into C3. |
| **Feasibility check before a wide refactor** (F99-16, F99-30) | skill step | "a refactoring touches many readers of a field/function" / list all readers first; give up if complicated / partly covered by C12 (change-impact sketch) | Strengthens C12. |

## Aged badly or does not transfer (Inference)

- Java 1.1/AWT detail (Vector, Enumeration, `Class.forName` factories, Duplicate Observed Data for AWT) is dated; the mechanics generalize.
- Ch 14's claim that tool refactorings need no testing assumes a provably correct tool; agent edits are not that, so tests stay mandatory.
- Pairing (F99-37) maps to a second agent or the user as reviewer, not literally.
- Opdyke's adoption advice (Moore's chasm, pdf p324) is about humans and organizations; out of scope for agent rules.

## Side questions

- **Q2 (rule of three):** answered above. Owner: Don Roberts, reported by Fowler. Both editions carry the same text; the 1999 tip reads "Three strikes and you refactor." [P] (Ch 2, pdf p49).
- **Q1 (design by contract):** Meyer is cited by name for CQS [P] (pdf p225, bibliography pdf p337: "Includes a thorough discussion of design by contract"). The precondition rule for exceptions (F99-23) and assertions (F99-21) are contract ideas without the DbC name [P]. Primary Meyer text is not in Batch 1.
- **Q3:** test practice same as 2e; no TDD procedure, no property-based testing [P by absence]. Q4–Q8: not stated in the source.

## INDEX.md check

Row "`Refactoring-Improving-...-1999.pdf`": "1st ed., 1999. Unofficial reflowed copy: its page numbers are this file's ... 337 ... Same as the 1st ed. epub" — 337 pages and reflowed copy confirmed [P] (pdfinfo; cover text pdf p1). The epub was not opened (not in Batch 1), so "same as the epub" is not checked here [U].
