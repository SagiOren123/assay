# Digest: Beck, Implementation Patterns

- **Identity:** Kent Beck, *Implementation Patterns*, Addison-Wesley (Pearson), © 2008, third printing January 2008, ISBN-13 978-0-321-41309-3 [P] (copyright page). File `sources/beck-implementation-patterns.epub`. Java examples.
- **Pages read:** all: preface, Ch 1–10, Appendix A (performance measurement), bibliography; index used to look up printed pages.
- **Citation note:** EPUB, cited as chapter/section; printed page added as "p N" where the book's own index lists it. Most code samples are images that the text extract lacks (e.g. the Symmetry example, Ch 3); the prose around them was read.
- **Evidence type overall:** experience and opinion, framed as values → principles → patterns. Two small measurements of his own: message vs loop overhead 20–30% (Ch 8 Composed Method) and the collection timings of Ch 9 / Appendix A, with the caveat to time it yourself [P].

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| B1 | Code is for readers | "What do I want to tell a reader about this code?" [P]; laws: "Programs are read more often than they are written." "There is no such thing as 'done'." [P] | Preface; Ch 2 (p 5) | opinion |
| B2 | Values → principles → patterns | Values: communication, simplicity, flexibility. Principles: local consequences, minimize repetition, logic and data together, symmetry, declarative expression, rate of change [P]. Laying style out in levels lets a team "identify the level of our disagreement" instead of arguing braces [P]. | Ch 3 (p 9–17) | framework |
| B3 | Hard to explain → rewrite | Literate-programming trial with Cunningham: "Every time a bit of logic was a little hard to explain, it was easier to rewrite the code than explain why the code was hard to understand." [P] | Ch 3 Communication (p 10) | anecdote |
| B4 | Flexibility only where it changes | "Programs should be flexible, but only in ways they change." [P]; "the flexibility of simplicity and extensive tests is more effective than the flexibility offered by speculative design" [P]; "the time to introduce flexibility is when it is definitely needed" [P]; every interface layer has a cost [P]. | Ch 3 Flexibility (p 12–13); Ch 5 Abstract Interface (p 24–25) | opinion |
| B5 | Cost of understanding dominates | cost_maintain = understand + change + test + deploy; "Learning what the current code does is the expensive part." [P]; defer costs (time value of money, uncertainty) [P]. | Ch 4 (p 19–20) | economic argument |
| B6 | Write the pattern down first (Smalltalk BPP story) | He refused to type code before writing the pattern he followed; slow for a week, faster than before by week three [P]. | Ch 4 (p 20) | anecdote |
| B7 | Naming: metaphor, conversation, role | Strong metaphor gives short precise names (Figure vs DrawingObject) [P]; better names come from conversation, a thesaurus, a walk [P]; name variables for role, not type or scope [P]; "If I have to struggle to find a name, it is generally because I don't understand the computation very well." [P]; long names → "Often this leads me to simplify the design" [P]. | Ch 5 Simple Superclass Name (p 23–24); Ch 6 Role-Suggesting Name (p 58–60) | experience |
| B8 | Subclass limits | Subclassing is "a card you can only play once"; parallel hierarchies are duplication; a subclass should override exactly one method; copied superclass code = implicit coupling [P]. | Ch 5 Subclass (p 32–34) | opinion |
| B9 | Try the other strategy | "Visualize the code expressed with conditionals, with subclasses, with delegation ... Take a few steps in that direction and see if you improve the code." [P] | Ch 5 Subclass (p 34) | procedure |
| B10 | Conditionals reduce reliability | More paths → lower probability all are correct; duplicated conditionals → polymorphic messages [P]. Argument, not data. | Ch 5 Conditional (p 35–38) | reasoning |
| B11 | Reflection hides callers | Pluggable selectors: people deleted code that "couldn't possibly be called" and the system broke [P]. | Ch 5 Pluggable Selector (p 40–41) | anecdote |
| B12 | State: same lifetime together | Fields in an object share scope and lifetime; a field used by a subset of methods belongs elsewhere; common prefix → helper object [P]; "Work hard to ensure that the lifetime of variables is close to their scope." [P] | Ch 6 (p 43–51) | opinion |
| B13 | Declared type: consistency over generality | He tried declaring everything as generally as possible; "The inconsistency between the declarations was a bigger problem for readers" [P]; same result in JUnit (Ch 9 Issues) [P]. "allow as little information as possible to spread as narrowly as possible" [P]. | Ch 6 Declared Type (p 60); Ch 9 Issues (p 101–102) | experience (self-reversal) |
| B14 | Main flow first; guard clauses | "clearly express the main flow of your program. Use exceptions and guard clauses to express unusual or error conditions." [P]; single-exit rule "needlessly conservative" in Java; "Nested conditionals breed defects." [P] | Ch 7 Main Flow (p 64), Guard Clause (p 70–72) | opinion |
| B15 | Exceptions are design leakage | "Exceptions cost. They are a form of design leakage." Prefer "sequence, messages, iteration, and conditionals (in that order)"; wrap low-level exceptions in higher-level ones keeping the cause [P]. | Ch 7 Exception, Exception Propagation (p 72–73) | opinion |
| B16 | No hook without variation | "If there is no possible variation in a computation, don't introduce a method just to provide the possibility of variation." [P]; hard-to-name decomposing message → wrong pattern [P]. | Ch 7 Choosing Message (p 65–66), Decomposing Message (p 67) | opinion |
| B17 | Explaining message over line comment | "Consider introducing an explaining message when you are tempted to comment a single line of code." [P] | Ch 7 Explaining Message (p 69) | opinion |
| B18 | Aesthetics as feedback | "the aesthetic impressions you receive of your code is valuable feedback about the quality of the code" [P]. | Ch 7 Reversing Message (p 67–68) | opinion |
| B19 | Compose from facts; inline and re-split | "Compose methods based on facts, not speculation. Get your code working, then decide how it should be structured." [P]; when the split reads badly, inline all methods and repartition [P]; no numeric length limit; browsing vs digesting [P]. | Ch 8 Composed Method (p 77–79), Helper Method (p 85–86) | experience |
| B20 | Intention-revealing names, restraint | Name for the caller's purpose; leave implementation strategy out ("restraint is required") [P]. | Ch 8 (p 79–80) | opinion |
| B21 | Visibility: start narrow | Restrict as much as possible, reveal slowly; public = "accept responsibility for maintaining it" [P]; Beck–Gamma disagreement, Beck "slowly coming around" to narrow [P]. | Ch 8 Method Visibility (p 80–81) | experience |
| B22 | Comments for the non-obvious; tests as docs | Most comments redundant in communicative code; ordering constraints better shown by a test; "If a method comment is the best possible medium for communication, write a good comment." [P] | Ch 8 Method Comment (p 85) | opinion |
| B23 | Debug print for programmers | Invest in `toString()` for debugging; it saves clicks in intense sessions [P]. | Ch 8 (p 86–87) | experience |
| B24 | Getters/setters signal misplaced logic | Visible getter → "logic should be elsewhere"; setters named for implementation, prefer `paragraph.centered()` [P]; "Believing and acting on the evidence of your eyes generally improves the design" [P]. | Ch 8 Query, Getting, Setting Method (p 93–97) | opinion |
| B25 | Safe copy is palliative | Banking system copied huge structures in every accessor; too slow, so clients used unsafe versions; the design problem was never addressed [P]. | Ch 8 Safe Copy (p 97–98) | anecdote |
| B26 | Performance: measure, localize, stop | Tune only when "measurement has shown where the bottlenecks are"; localize performance decisions; "when the performance is good enough again, I stop tuning" [P]; pre-allocating sets: his measurement within 10% — "Widely held beliefs ... deserve careful scrutiny" [P]. | Ch 9 Performance sidebar (p 102); Appendix A (p 131–143) | measurement (own, small) |
| B27 | Framework economics differ | When clients can't be changed, add complexity for future freedom; JUnit 4 spent "nearly half of our engineering budget on reducing the cost of deployment for our clients" [P]. | Ch 10 (p 117–118) | experience |
| B28 | Incompatible upgrades in stages | Deprecate and keep working; parallel architectures; new package, same class name; "change either the API or the implementation but not both in the same release" [P]; automated upgrade tools (Eclipse) [P]; keep argument order so find/replace works [P]. | Ch 10 Incompatible Upgrades (p 118–120) | experience |
| B29 | Every revealed detail is a promise | Styles of use: instantiation, configuration, implementation; each revealed detail is "a two-edged sword" [P]; keep fields private; prefer enums to booleans in published methods [P]; default parameters keep old calls working [P]. | Ch 10 (p 120–129) | experience |
| B30 | Frameworks from concrete examples | Framework as "the intersection of all the useful functionality in a domain rather than the union" [P]; JUnit came after "a half-dozen attempts" at concrete solutions [P]. | Ch 10 Conclusion (p 129–130) | experience |
| B31 | Match effort to return | "Dogmatic advice like 'Always include all flexibility you can imagine' or 'code for today, forget about tomorrow' is equally wrongheaded." [P]; "learning when to use them and when to leave them in the bag" [P]. | Appendix A (p 131, p 143) | opinion |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Hard-to-name stop signal** (B7, B16, B3) | rule | "the agent cannot find a short, accurate name for a new function/class/variable, or the explanation keeps growing" / stop and report the design question instead of picking a vague name / not covered as a rule | Converges: Ousterhout O21 "Hard to Pick Name" (§14), Fowler 2e Mysterious Name (Ch 3, pdf p85–86), Beck here. 3 authors. |
| **Change API or implementation, not both** (B28) | rule line | "changing a published interface (API, CLI flag, schema, config key)" / one release changes the interface over old code or the implementation behind the old interface, never both; old form deprecated, still working / partly covered: `to-tickets` expand–contract | Strengthens the parallel-change idea (Fowler 2e R14, R22; Fowler 1999 F99-26). |
| **Inline-and-re-split when structure reads badly** (B19) | step in `refactoring-pass` (C14) | "after an extraction the code reads worse" / inline the helpers back, look again, re-extract / not covered | Strengthens C14; Fowler 1999 Method Object needs the same inline-first move (pdf p111). |
| **Getter/setter review flag** (B24) | line in C1 review | "a diff adds a public getter/setter used by logic elsewhere" / flag possible misplaced logic / partly covered by Fowler Feature Envy (2e R18) | Fold into C1. |
| Measure before tuning (B26) | — | covered: `static-performance` (13b8bb2) routes unknown magnitude to "Measure next" | Not a new candidate. |

## Disagreements recorded

- Comments: Beck B17/B22 (explaining message instead of a line comment; most comments redundant) sides with Fowler against Ousterhout's comments-first (O22). Beck keeps a comment when it is "the best possible medium" (B22).
- Generality: Beck B4/B16 (no flexibility until needed) vs Ousterhout's "somewhat general-purpose" modules (see that digest). Fowler 2e R15 and Beck agree.
- Visibility: Beck reports his own disagreement with Gamma and a partial change of mind (B21).
- Method length: Beck refuses numeric limits (B19), between Fowler's "half-a-dozen lines" smell (2e R19) and Ousterhout's depth argument.

## Exemplar trace

- No Pocock-derived skill read so far cites this book. `codebase-design` (13b8bb2) "Interface" = everything a caller must know overlaps B29 ("every revealed detail is a promise") in idea; the skill's wording follows Ousterhout (Inference).

## Aged badly or does not transfer (Inference)

- Java 5/6 specifics (Vector, checked exceptions, anonymous inner classes, final fields) are dated; principles transfer.
- B6 (write the pattern before typing) is a human learning exercise; for an agent it could map to "state which pattern/skill applies before editing", which no evidence here tests.
- Ch 9 timing numbers are from one machine and JVM, 2007 [P: "you should time the operations yourself"].

## Side questions

- Q1: no design-by-contract discussion; Complete Constructor "communicates prerequisites" and funnels to one constructor to keep invariants (Ch 8, p 89–90) [P] — related only. Q2: no rule of three; minimize repetition, "Duplication isn't evil, it just raises the cost of making changes." (Ch 3, p 14) [P]. Q3: tests as documentation of ordering constraints (B22) and "Writing them is a valuable design exercise, especially when done before implementation" (Ch 8 Method Comment) [P]; no TDD procedure, no property tests. Q4–Q8: not stated.

## INDEX.md check

Row "`Implementation Patterns - Kent Beck.epub`": "Pearson, 2008 (epub date) ... About 77 small patterns for code that communicates; values: communication, simplicity, flexibility" — confirmed: "This book contains 77 explicitly named patterns" (Ch 1) and the three values (Ch 3) [P]. Add to the row: © 2008, third printing Jan 2008, ISBN-13 978-0-321-41309-3 (copyright page) [P]; "(epub date)" can be dropped.
