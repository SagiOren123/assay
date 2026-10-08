# Digest: Ousterhout, A Philosophy of Software Design

- **Identity:** John Ousterhout, *A Philosophy of Software Design*, 1st ed. v1.01 (Nov 2018), Yaknyam Press, ISBN 978-1-7321022-0-0 [P] (pdf p3). File `sources/ousterhout-posd.pdf`, 188 PDF pages.
- **Pages read:** pdf p1–188, all. Index and the two back-matter summaries (Design Principles, Red Flags) read. No gaps.
- **Citation note:** this copy is an epub-derived PDF with no printed page numbers; the book's own cross-references ("see p. 22") use printed pages that do not map to a fixed offset. Cited here as §section + pdf page.
- **Evidence type overall:** author opinion and experience report (Stanford CS 190 code reviews, Tcl, Sprite, RAMCloud). The preface says so: "This book is an opinion piece" [P] (Preface, pdf p11). One cited study (Yuan et al. 2014, §10.1) and one measurement (RAMCloud Buffer, §20.4).

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| O1 | Complexity defined by the reader | Complexity is "anything related to the structure of a software system that makes it hard to understand and modify the system" [P]; it is weighted by how often each part is touched, and "more apparent to readers than writers" [P]. | §2.1, pdf p18–19 | opinion |
| O2 | Three symptoms, two causes | Symptoms: change amplification, cognitive load, unknown unknowns (worst) [P]; causes: dependencies and obscurity [P]. | §2.2–2.3, pdf p20–24 | opinion, worked example |
| O3 | Complexity is incremental → zero tolerance | Complexity accumulates in small chunks, so "you must adopt a 'zero tolerance' philosophy" [P]. | §2.4, pdf p24 | opinion |
| O4 | Strategic vs tactical programming | "Working code isn't enough"; the "tactical tornado" leaves messes; spend ~10–20% of development time on design investment [P]. The book's own figure has "no empirical measurements" behind it [P] (Fig 3.1 caption). | §3.1–3.3, pdf p25–28 | opinion (explicitly unmeasured) |
| O5 | Deep modules | Best modules "provide powerful functionality yet have simple interfaces"; depth is cost (interface) vs benefit (functionality) [P]. Unix I/O's five calls and GC are the examples. | §4.4, pdf p34–36 | opinion, examples |
| O6 | Interface includes informal parts | "if a developer needs to know a particular piece of information in order to use a module, then that information is part of the module's interface" [P]. | §4.2, pdf p33 | definition |
| O7 | False abstraction | An abstraction that omits important details "might appear simple, but in reality it isn't" [P]. | §4.3, pdf p33–34; §6.4 pdf p54 | opinion |
| O8 | Classitis / short-method rules harm | "Any method longer than N lines" rules produce many shallow classes and methods [P]; "length by itself is rarely a good reason for splitting up a method" [P]. | §4.6 pdf p37–38; §9.8 pdf p80 | opinion |
| O9 | Information hiding; leakage | Each module encapsulates design decisions (Parnas 1972; checked: confirmed, source-checks.md); leakage = one design decision reflected in several modules; back-door leakage (shared file format) is worse [P]. | §5.1–5.2, pdf p40–42 | opinion + cited classic |
| O10 | Temporal decomposition red flag | Structuring code by execution order leaks knowledge; "focus on the knowledge that's needed to perform each task, not the order in which tasks occur" [P]. | §5.3, pdf p42–43 | opinion |
| O11 | Defaults / make the common case simple | Classes should "do the right thing" without being asked; overexposure red flag [P]. | §5.7, pdf p46–47 | opinion |
| O12 | Somewhat general-purpose | "the module's functionality should reflect your current needs, but its interface should not" [P]; three self-check questions (simplest interface covering current needs; how many situations; easy to use for current needs) [P]. | §6.1, §6.5, pdf p50–55 | opinion |
| O13 | Different layer, different abstraction | Pass-through methods, decorators and pass-through variables are red flags; each added element must "eliminate some complexity that would be present in the absence of the design element" [P]. Context object as the least-bad fix for pass-through variables. | §7, pdf p56–64 | opinion |
| O14 | Pull complexity downward | "it is more important for a module to have a simple interface than a simple implementation" [P]; before exporting a config parameter ask whether users "will be able to determine a better value than we can determine here" [P]. Limits in §8.3. | §8, pdf p65–68 | opinion |
| O15 | Together or apart | Bring together if information is shared, if it simplifies the interface, or to remove duplication; separate general-purpose from special-purpose code; conjoined-methods red flag [P]. | §9, pdf p69–83 | opinion, examples (undo History class) |
| O16 | Define errors out of existence | Redefine semantics so there is no error (Tcl `unset` should "ensure that a variable no longer exists") [P]; then mask, aggregate, or just crash; "Taking it too far" when callers need the information [P]. Cites Yuan et al. 2014: >90% of catastrophic failures in distributed data-intensive systems came from incorrect error handling [S via book; checked against Yuan 2014: confirmed (92%), source-checks.md]. | §10, pdf p84–98 | opinion + cited study |
| O17 | Design it twice | Consider "radically different" alternatives for each major decision, even when sure; list pros and cons; ease of use for higher-level code is the main criterion [P]. | §11, pdf p99–101 | opinion |
| O18 | Comments describe what isn't obvious | Test: "could someone who has never seen the code write the comment just by looking at the code next to the comment?" [P]. Lower-level comments add precision (units, inclusive/exclusive, null, ownership, invariants); higher-level add intuition [P]. | §13.2–13.4, pdf p109–116 | opinion |
| O19 | Interface vs implementation docs | Interface comment: behavior, args, return, side effects, exceptions, preconditions [P]; red flag "Implementation Documentation Contaminates Interface" [P]. | §13.5, pdf p116–123 | opinion |
| O20 | Cross-module decisions: designNotes | Put cross-module rationale in one central place with "See X in designNotes" pointers [P]. | §13.7, pdf p124–127 | experience report |
| O21 | Names: precise, consistent; hard-to-name red flag | Consistency has three requirements (always, never-other, narrow purpose) [P]; Sprite `block` bug took six months [P]; "Hard to Pick Name" signals unclear design [P]. | §14, pdf p129–136 | experience report |
| O22 | Write the comments first | Class comment → method interface comments + signatures → iterate → bodies [P]; "If a method or variable requires a long comment, it is a red flag that you don't have a good abstraction" [P] ("Hard to Describe"). | §15, pdf p137–141 | opinion |
| O23 | Modifying code: stay strategic | After each change the system should have "the structure it would have had if you had designed it from the start with that change in mind" [P]; "If you're not making the design better, you are probably making it worse" [P]. | §16.1, pdf p142–143 | opinion |
| O24 | Comments belong in code, not commit log | Info a future developer needs goes in the code [P]; check the diffs before commit for stale docs [P]. | §16.3, §16.5, pdf p145–147 | opinion |
| O25 | Consistency; When in Rome; don't change conventions | Document, enforce with a pre-commit checker, follow local conventions; change a convention only with significant new information and an all-uses update [P]. | §17, pdf p148–151 | experience report |
| O26 | Obvious code; design for reading | "software should be designed for ease of reading, not ease of writing" [P] (generic containers like Pair as the example). | §18, pdf p152–158 | opinion |
| O27 | Increments are abstractions, not features; TDD critique | "the increments of development should be abstractions, not features" [P]; TDD "is tactical programming pure and simple" [P]; but write a failing test first when fixing a bug [P]. | §19.2–19.4, pdf p161–163 | opinion |
| O28 | Performance: measure, then design around the critical path | "Programmers' intuitions about performance are unreliable" [P]; build the "ideal" critical path, then the cleanest design close to it; one test for all special cases [P]. RAMCloud Buffer: 2x faster, 20% less code (8.8 → 4.75 ns) [P]. | §20, pdf p166–175 | experience report with measurement |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test (actionable / triggerable / checkable / not covered) | Notes |
|---|---|---|---|
| **Red-flag design review** (O7, O9, O10, O11, O13, O15, O18, O19, O21, O22: the 14 red flags, pdf p186–187) | agent or skill step in `decision-review` | yes / on diff review / each flag cites a line / partly covered: `codebase-design` has the deletion test (≈ shallow module, pass-through) but not leakage, temporal decomposition, conjoined methods, overexposure, special-general mixture, hard-to-name, hard-to-describe | Converges with Fowler's smells and Clean Code smells (check in those digests). |
| **Interface-comment-first** (O22, O19, O6) | skill (design step before code) or rule | yes / new module or public function / output: interface comment + signature before body, and its length as a depth gauge / not covered (no dotclaude item writes the contract before the body) | Gives the user a reviewable contract before code; Q1 (design by contract) links here. |
| **Define-errors-out-of-existence check** (O16) | rule (a few lines) or step in review | yes / adding an error path, exception, or "if not exists" branch / each new error path has a recorded choice: redefine, mask, aggregate, crash, or expose with reason / partly covered: engineering-discipline §2 "No error handling for impossible scenarios" and §5 "Never silently swallow an error"; the redefine-semantics move is not there | Book's own limit (§10.10) must travel with it: never mask what callers need. |
| **Leave-the-design-as-if-planned** (O23, O3) | rule | yes / any change to existing code / reviewer asks "would a fresh design have this shape?" / **conflicts** with engineering-discipline §3 "Don't refactor things that aren't broken" | Record as a disagreement (Beck *Tidy First?* separates the two; check there). |
| **Why-in-code, not in commit** (O24) | rule | yes / writing a commit for a subtle fix / the "why" appears as a code comment / not covered (git-workflow rule is format only) | Small; may merge into a "comments" rule. |
| **Config-parameter question** (O14) | rule line | yes / adding a flag or option / one question answered / partly covered by engineering-discipline "No configurability that wasn't requested" | Book adds the positive move: compute the value (retry interval example). |

Background knowledge (fails the test, kept as vocabulary): O1–O2 (complexity vocabulary), O4 (investment ratio, unmeasured), O26.

## Exemplar trace (Pocock-derived skills)

- `codebase-design` glossary: **Module** = O5/§4.1 ("any unit of code that has an interface and an implementation", pdf p32) [P]; **Interface** includes "invariants, ordering constraints, error modes" = O6 (§4.2, pdf p33) [P]; **Depth**, deep vs shallow diagram = §4.4 Fig 4.1 (pdf p34–35) [P]. **The deletion test** restates §7.6: an element must "eliminate some complexity that would be present in the absence of the design element" (pdf p64) [P] — Inference: the deletion test is Ousterhout's net-gain rule turned into a thought experiment.
- `codebase-design` "Rejected framings" says Ousterhout defines depth as "ratio of implementation-lines to interface-lines". The book does not: it frames depth as functionality (benefit) vs interface (cost) (§4.4, pdf p35) [P], and §2.2 explicitly rejects lines of code as a complexity measure (pdf p20) [P]. Inference: the rejected framing is a misattribution; `codebase-design`'s "depth-as-leverage" is close to Ousterhout's own cost/benefit framing.
- `DESIGN-IT-TWICE.md` cites Ousterhout and follows §11 (radically different alternatives; compare; hybrid) [P] (pdf p99–100). The skill adds parallel sub-agents with fixed constraints (minimize interface, maximize flexibility, common caller, ports & adapters); the book's comparison criteria are ease of use for higher-level code, simplicity, generality, efficiency [P]. Inference: the conversion pattern is "principle → fixed procedure with roles and an output template".
- `improve-codebase-architecture` explore questions ("bouncing between many small modules", "shallow modules", "leak across their seams") map to classitis (§4.6), conjoined methods (§9.8) and information leakage (§5.2) [P].
- **Seam**, **adapter**, "one adapter = hypothetical seam" are not from this book (Seam is credited to Feathers in the skill; check the Feathers digest).

## Aged badly or does not transfer (Inference)

- O4's 10–20% investment figure has no data behind it (the book says so). An agent cannot apply a time ratio; it can apply O23 per change.
- O8/O13 examples are Java-centric (getters/setters, decorators); the principle transfers, the examples less so.
- O27's TDD critique is contested by Beck (TDD, Tidy First?) and GOOS; recorded as a disagreement, not resolved.
- O22 comments-first may conflict with the user's "match comment density of surrounding code" instruction in repos with few comments; a skill would need to write the interface comment as a design artifact (in chat or a spec) when the repo style is comment-light.

## Disagreements recorded

- Ousterhout O23 ("If you're not making the design better, you are probably making it worse", §16.1) vs dotclaude engineering-discipline §3 ("Don't refactor things that aren't broken").
- Ousterhout O27 (TDD is tactical) vs Beck *TDD* (to check in that digest).
- Ousterhout O8 (long methods fine if deep) vs Martin *Clean Code* small functions and Clausen *Five Lines* (to check).

## Side questions

- Q1 (design by contract): not this book's subject; O19 lists preconditions in interface comments ("It is a good idea to minimize preconditions, but any that remain must be documented", §13.5 pdf p117) [P]. Footnote on formal specs: "an interface described in English is likely to be more intuitive" than a formal specification language (§4.8 fn 1, pdf p39) [P].
- Q3 (TDD claims): Ousterhout's view only (O27). Q2, Q4–Q8: not stated in the source.

## INDEX.md check

Row "Main points [U]": "Complexity as the enemy; deep vs shallow modules; information hiding; define errors out of existence; design it twice" — all confirmed (§2, §4, §5, §10, §11) [P]. Identity (1st ed. v1.01, Yaknyam, 2018, 188 pp.) confirmed (pdf p3).
