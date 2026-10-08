# Digest: Feathers, Working Effectively with Legacy Code

- **Identity:** Michael C. Feathers, *Working Effectively with Legacy Code*, Prentice Hall PTR, © 2005, first printing September 2004, ISBN 0-13-117705-2 [P] (pdf p5). Robert C. Martin series. File `sources/feathers-welc.pdf`, 457 PDF pages.
- **Pages read:** pdf p1–449 (all chapters, Part III catalog, appendix, glossary); index p450–457 skimmed. No gaps in body chapters.
- **Citation note:** printed page = PDF page − 23 (pdf p54 shows printed 31). Cited as printed page "p31".
- **Evidence type overall:** experience report (consulting at Object Mentor, examples "fabricated because I work under nondisclosure agreements", Preface pxvii) [P]. No measured data.

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| F1 | Legacy code = code without tests | "To me, legacy code is simply code without tests." [P] | Preface pxvi | opinion (working definition) |
| F2 | Three risk questions | What changes do we have to make; how will we know we've done them correctly; how will we know we haven't broken anything [P]. | p8 | opinion |
| F3 | Edit and Pray vs Cover and Modify | Cover code with tests before changing it; tests as a "software vise" that detect change [P]. | p9–10 | experience |
| F4 | Unit-test qualities | Run fast, localize problems; "A unit test that takes 1/10th of a second to run is a slow unit test"; not a unit test if it touches DB, network, file system, or needs environment edits [P]. | p12–14 | opinion + arithmetic |
| F5 | Legacy Code Dilemma | "When we change code, we should have tests in place. To put tests in place, we often have to change code." [P] | p16 | opinion |
| F6 | Legacy Code Change Algorithm | 1 identify change points; 2 find test points; 3 break dependencies; 4 write tests; 5 make changes and refactor [P]. | p18–20 | procedure |
| F7 | Sensing vs separation | Break dependencies to sense values you can't access, or to separate code you can't run in a harness [P]. | p21 | definition |
| F8 | Seam + enabling point | "A seam is a place where you can alter behavior in your program without editing in that place." [P]; "Every seam has an enabling point, a place where you can make the decision to use one behavior or another." [P]. Types: preprocessing, link, object; object seams preferred [P]. | p31, p36, p44 | definition |
| F9 | Automated refactoring isn't proof | Tools can change behavior (inline variable that duplicates a side effect); test them; "use the tool exclusively" with no manual edits mixed in when refactoring without tests [P]. | p46–47, p294 | experience |
| F10 | Sprout Method / Sprout Class / Wrap Method / Wrap Class | When you can't test the existing code, write new code in a new tested method or class, or rename-and-wrap; steps given [P]; trade-offs: old code left "in limbo", conceptual complexity [P]. | p59–76 | procedure + experience |
| F11 | Feedback lag | Compile and test any class in its own harness in under ~10 s; short feedback changes the quality of mental work [P]. | p78–79 | opinion |
| F12 | TDD for legacy | TDD algorithm plus step "0. Get the class you want to change under test"; "We are either writing code or refactoring; we are never doing both at once." [P] | p88, p94 | procedure |
| F13 | Programming by difference + LSP + normalized hierarchy | Subclass to add a feature fast, then refactor under tests; avoid overriding concrete methods [P]. | p94–104 | procedure |
| F14 | Try to instantiate first | "The best way to see if you will have trouble instantiating a class in a test harness is to just try to do it." [P] (construction test). Pass Null in tests only; never in production [P]. | p107, p111 | heuristic |
| F15 | Testability and design | "If we need to test a private method, we should make it public. If making it public bothers us, in most cases, it means that our class is doing too much" [P]; "Good design is testable, and design that isn't testable is bad." [P]; don't keep reflection-based private-access tests [P]. | p138–141 | opinion |
| F16 | Effect sketches and reasoning forward | Trace from change points: effects propagate via return values, mutated parameters, static/global data; six-step heuristic incl. superclasses/subclasses [P]. "one measure of goodness in software is that rather complicated effects on the outside world are the sum of a much simpler set of effects in the code" [P]. | p151–171, heuristic p165 | procedure |
| F17 | Encapsulation as a means | "Encapsulation isn't an end in itself; it is a tool for understanding." Bias toward test coverage when they conflict [P]. | p171 | opinion |
| F18 | Interception points and pinch points | Pick interception points close to change points (each step is a step in an argument; mutate code to confirm the test fails) [P]; pinch point = "a narrowing in an effect sketch, a place where tests against a couple of methods can detect changes in many methods" [P]; pinch point ≈ natural encapsulation boundary [P]; tests at pinch points are temporary [P]. | p173–184 | procedure |
| F19 | Characterization tests | "A characterization test is a test that characterizes the actual behavior of a piece of code." Algorithm: harness → assertion you know will fail → let failure show behavior → change test to expect it → repeat [P]. "what the system does is more important than what it is supposed to do" [P]. Suspicious behavior: mark and escalate, don't silently fix (deployed code may be depended on) [P]. | p186–190 | procedure |
| F20 | Targeted testing | "When you write a test for a branch, ask yourself whether there is any other way that the test could pass, aside from executing that branch." [P]; exercise each type conversion on the path [P]; 3-step heuristic [P]. | p190–195 | procedure |
| F21 | Library dependency | Avoid littering direct library calls; wrap; Skin-and-Wrap vs Responsibility-Based Extraction with selection criteria [P]. | p197–207 | experience |
| F22 | Understanding unfamiliar code | Notes/sketching; listing markup; **Scratch refactoring**: refactor freely to learn, "just don't check it in again. Throw that code away." [P]; risks: false view, attachment [P]; delete unused code (VCS keeps it) [P]. | p209–213 | procedure |
| F23 | Telling the story of the system | Explain the architecture in two or three concepts, then list the simplifications ("lies"); prefer changes that make the brief story "less of a lie" [P]. Architecture "too important to be left exclusively to a few people" [P]. | p215–220 | procedure |
| F24 | Naked CRC; conversation scrutiny | Cards are instances, overlap = collection [P]; "Are the concepts you're using in conversation the same as the concepts in the code?" [P]; "One of the worst mistakes a team can make is it to feel that design is over" [P]. | p220–225 | experience |
| F25 | Procedural code | Bias toward new functions over adding to old ones; split pure logic from the dependency call (form_command / send_command) [P]. | p236–238 | procedure |
| F26 | Seeing responsibilities in big classes | Seven heuristics: group methods; hidden methods ("another class in the class dying to get out"); decisions that can change; internal relationships via feature sketches; primary responsibility in one sentence; scratch refactoring; focus on current work [P]. Extract Class without tests: 7 steps with a MOVING prefix [P]. Avoid refactoring binges; don't chase the ideal [P]. | p245–268 | procedure |
| F27 | Duplication removal → orthogonality | Start small; "When two methods look roughly the same, extract the differences to other methods." [P]; "designs emerge" [P]. | p269–287 | worked example |
| F28 | Monster methods | Bulleted vs snarled; sensing variables; Extract What You Know (2–5 lines, low "coupling count"); gleaning dependencies (test the critical behavior, extract the rest); skeletonize vs find sequences; extract to the current class first; be prepared to redo extractions [P]. | p289–307 | procedure |
| F29 | Single-goal editing | "Programming is the art of doing one thing at a time." Partner asks "What are you doing?"; if more than one thing, pick one; write the side task down [P]. | p311–312 | experience |
| F30 | Preserve Signatures; Lean on the Compiler | Copy whole argument lists when breaking dependencies without tests [P]; let compile errors find the change sites, knowing their blind spots (inheritance shadowing) [P]. | p312–316 | procedure |
| F31 | Pairing for dependency breaking | "working in legacy code is surgery, and doctors never operate alone" [P]. | p317 | opinion |
| F32 | Greenfield rewrite trap | The rewrite team chases a moving target; "The grass isn't really much greener in green-field development." [P] | p319–320 | experience |
| F33 | Dependency-breaking catalog | 24 techniques meant to be done without tests to get tests in place; "Safety first." [P]; "Move toward interfaces that communicate responsibilities rather than implementation details." [P]. | p325–413 | procedure catalog |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Legacy change procedure** (F2, F5, F6, F16, F18, F19, F20, F30) | skill (`legacy-code-changes`) | actionable / "change code that has no tests covering the change" / output: change points, chosen test points with the effect trace behind them, characterization tests, then the change / **not covered**: `clean-code` (13b8bb2) names a `legacy-code-changes` skill that does not exist in dotclaude | Highest-yield item in this book. Combines the 5-step algorithm, effect reasoning, characterization-test algorithm, and targeted-testing checks. |
| **Characterization-first rule** (F19) | rule | "before changing untested code" / a test pinning current behavior exists and was seen to fail first / partly covered: `shell-testing` has "Legacy scripts: characterize before you change" (heading only checked) | Agents tend to write tests from what code *should* do; F19 says what it *does* is the baseline; mismatches are flagged, not fixed silently. |
| **Single-goal editing** (F29, F12) | rule | "while working on a task, a second change suggests itself" / side items go to a written list, not the diff / partly covered by engineering-discipline §3 ("mention it — don't delete it") | Adds the positive move: write the side task down and finish the first goal. |
| **Scratch refactoring to understand** (F22) | skill step (throwaway worktree) | "code too tangled to understand by reading" / output: notes on what was learned; worktree discarded / not covered (`prototype` answers design questions with new code, not comprehension of old code) | Agent analogue: git worktree, refactor freely, record findings, delete. |
| **Story of the system** (F23, F24) | skill (or step in `improve-codebase-architecture` / `handoff`) | "onboarding to a repo, choosing between two change designs" / output: 2–3 concept story + list of its simplifications; pick the change that keeps the story true / not covered | Gives the user a readable architecture summary and a criterion for choices. |
| **Change-impact sketch** (F16, F18) | skill step | "before modifying a function in code you didn't write" / output: callers, mutated params, globals, subclasses; nearest pinch point / partly covered: codegraph gives call paths; no skill asks for the effect list | Checkable: the list of effect paths and chosen test points. |
| **Mechanical vs manual edits separated** (F9) | rule | "using a codemod/rename tool" / mechanical edits in their own step/commit, no hand edits mixed / not covered | Converges with Beck's structure/behavior separation (check *Tidy First?*). |

## Exemplar trace

- `codebase-design` **Seam** "_(Michael Feathers)_: a place where you can alter behaviour without editing in that place" matches F8 (p31) verbatim apart from spelling [P]. The skill's second clause ("the *location* at which a module's interface lives") is Pocock's extension, not in the book. Feathers' **enabling point** (p36) is not in the skill.
- "One adapter means a hypothetical seam" is not in Feathers. The nearest is p134: when classes and interfaces reach "nearly a one-to-one relationship ... the design gets cluttered" [P]. Inference: same direction, different rule.
- "The interface is the test surface" agrees with F15 (test through public methods first, p138) [P]. It disagrees in emphasis with F17: Feathers will break encapsulation to get tests in ("I bias toward test coverage", p171) [P]; `DEEPENING.md` "replace, don't layer" deletes tests past the interface. Inference: Feathers' moves are a legacy-stage scaffold; codebase-design describes the target state.
- `improve-codebase-architecture` "Verify before you write ... reproduce it at the CLI" echoes F18's advice to mutate the code and see the test fail before trusting an interception point (p178) [P] — Inference, the skill does not cite it.
- `clean-code` references `legacy-code-changes` "when tests/seams are the blocker"; that skill does not exist at 13b8bb2 (skills listing). Inference: this book is its natural source.

## Aged badly or does not transfer (Inference)

- C/C++ link and preprocessor seams, `#include` dependencies, CppUnitLite, FIT/Fitnesse (p33–54, p127–130, p231–244, p337–338, p408–413) are language- and era-specific. Their modern analogues (dependency injection, Python monkeypatching ≈ Text Redefinition p412) transfer.
- "Lean on the Compiler" (p315) transfers weakly to dynamic languages; type checkers (mypy --strict, tsc) are the modern stand-in.
- The 1/10 s unit-test threshold (p13) is a judgment of 2004 hardware; the principle (fast and localizing) holds.
- Pair programming (p317) maps to a second agent or a reviewer, not to literal pairing.

## Side questions

- Q3 (test discipline): Feathers advocates TDD to add features (p88) and characterization tests to preserve legacy behavior (p186) [P]; no claim about property-based testing — not stated in the source.
- Q1: Command/Query Separation is attributed to Meyer (p147) and Open/Closed to Meyer (p287) [S via book]; no design-by-contract content. Q2, Q4–Q8: not stated in the source.

## INDEX.md check

Row "Main points [U]": "Legacy code = code without tests; seams; characterization tests; dependency-breaking techniques catalogue" — all confirmed (Preface pxvi, p31, p186, Ch 25) [P]. Identity (© 2005, first printing 2004, 457 pp.) confirmed (pdf p5).
