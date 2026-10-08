# Digest: Kanat-Alexander, Code Simplicity

- **Identity:** Max Kanat-Alexander, *Code Simplicity: The Science of Software Development*, 1st ed., O'Reilly, © 2012, first release 2012-03-22, ISBN 978-1-449-31389-0 [P] (pdf p4, p8). File `sources/kanat-code-simplicity.pdf`, 90 PDF pages (it-ebooks watermark copy).
- **Pages read:** pdf p1–90, all.
- **Citation note:** printed page = pdf page − 10 (pdf p11 = p1); cited by printed page ("p N"; preface "p v").
- **Evidence type overall:** opinion stated as "laws". The book says its laws are "eternal, unchanging, and fundamentally true" [P] (p9) but presents no experiments. Evidence actually shown: one table of change history for four files of one long-lived project (Table 5-1, p32) and Bugzilla case stories by the author, who was its chief architect (p37–38 fn, p67–68 fn) [P]. Defect rates (1 per 100 / 1,000 lines, p43) are asserted without a source [P]. The equation (p19–24) is a ranking heuristic, illustrated with invented dollar tables [P: "You should not use the equation this way in the real world", p23].

## Patterns and guidelines

| # | Name | What it says | Where | Evidence type |
|---|---|---|---|---|
| K1 | Purpose: help people | "To help people." is the purpose of all software [P]; rank feature requests by "How much does it help our users?" [P]. | Ch 3, p13–14 | opinion |
| K2 | One sentence per feature | For each request write "How would this feature help <purpose>?"; it resolves the feature's description, builds agreement, sets priority, and shows what to remove [P]. | Ch 3 Real-World Application, p15 | procedure |
| K3 | Equation of software design | D ∝ (Vn + Vf)/(Ei + Em); over time reduces to Vf/Em; "It is more important to reduce the effort of maintenance than it is to reduce the effort of implementation." [P] Value = probability × potential, minus harm; unreleased features have no value [P]. | Ch 4, p19–26 | heuristic |
| K4 | Design quality ∝ expected lifetime | "The quality level of your design should be proportional to the length of future time in which your system will continue to help people." [P] | Ch 4, p27 | rule (opinion) |
| K5 | Don't predict the future | "The most common and disastrous error that programmers make is predicting something about the future when in fact they cannot know." [P]; decide on present information; designing for change ≠ predicting change [P]. | Ch 4 Unforeseeable Consequences, p27–29 | opinion |
| K6 | Law of Change + data | "The longer your program exists, the more probable it is that any piece of it will have to change." [P]; Table 5-1: four files over 5–13 years, total changes 1.6×–36× their original line count; unchanged lines mostly comments/blank [P]. | Ch 5, p31–33 | one-project data |
| K7 | Study a file's history | Read a long-lived file's change history; for each change ask whether it was predictable and whether the original could have made it simpler [P]. | Ch 5 tip, p34 | procedure |
| K8 | Three flaws | In order of frequency: writing code that isn't needed, not making code easy to change, being too generic [P]. | Ch 5, p34 | opinion |
| K9 | Write only needed code; delete unused | "Don't write code until you actually need it, and remove any code that isn't being used." [P]; the author's own unused "active" field caused bugs for years [P]. | Ch 5, p34–35 | rule + anecdote |
| K10 | Design on what you know now | "Code should be designed based on what you know now, not on what you think will happen in the future." [P]; rigid design from too many assumptions (1-year spec, 3-year build) or too little design (`process_bug.cgi`, 3,000→5,000 lines, two developers a year to redesign) [P]. | Ch 5, p36–38 | rule + case stories |
| K11 | Generic only as needed | "Be only as generic as you know you need to be right now." [P]; plug-in system for background email nobody asked for, removed by the chief architect, unused four years later [P]. | Ch 5, p38–40 | rule + case |
| K12 | Incremental development and design | Plan the smallest feature, implement it, "fix up the design" so the next feature is easy, implement it, repeat; pick the simplest next step [P]. | Ch 5, p40–41 | procedure |
| K13 | Law of Defect Probability | "The chance of introducing a defect into your program is proportional to the size of the changes you make to it." [P]; best design allows "the most change in the environment with the least change in the software" [P]. | Ch 6, p43 | asserted law |
| K14 | Evidence before fixing | "Never 'fix' anything unless it's a problem, and you have evidence showing that the problem really exists." [P]; premature optimization as the famous case [P]. | Ch 6, p44–45 | rule |
| K15 | DRY | "any piece of information should, ideally, exist only once" [P]. | Ch 6, p45 | rule |
| K16 | Law of Simplicity | Ease of maintenance ∝ simplicity of individual pieces (not the whole) [P]; simplicity is relative to audience; add "New to This Code?" sections to developer docs [P]; "Stupid, dumb simple." [P] | Ch 7, p47–52 | opinion |
| K17 | Consistency | "If you do something one way in one place, do it that way in every place." [P]; "if you can't be totally simple, at least be consistent" [P]. | Ch 7, p53–54 | rule |
| K18 | Readable first when buggy | "if you have some very buggy code that is also hard to read, the first thing you should do is make it more readable" [P]. | Ch 7, p55 | rule |
| K19 | Comments say why | Not what the code does; if what isn't obvious, simplify the code; comments explain non-obvious why so others don't remove it [P]. | Ch 7, p56 | rule |
| K20 | Sources of complexity | Expanding purpose, adding programmers, changing things that needn't change, bad technologies, misunderstanding, poor design, reinventing the wheel (four exceptions listed) [P]. | Ch 8, p59–61 | opinion |
| K21 | Technology choice test | Survival potential (release history, responsiveness, one vendor?), interoperability (standard interface, switch cost), attention to quality [P]. | Ch 8 Bad Technologies, p62–64 | checklist |
| K22 | Complexity points below | Mounting complexity usually means a design error below where it shows; "What problem are you trying to solve?" — discard assumptions, ask how it should be solved in general, then rework the code [P]. | Ch 8, p64–65 | rule |
| K23 | Write it down | "Most difficult design problems can be solved by simply drawing or writing them out on paper." [P] | Ch 8 Complex Problems, p65 | opinion |
| K24 | Redesign in small steps, tied to a feature | Fix complexity piece by piece; the danger is that fixes add complexity; redesign "with the goal of making some specific feature easier to implement, and then implementing that feature"; same for bugs [P]; Bugzilla multi-database redesign in four staged steps, tested on the old DB after each change [P]. | Ch 8 Handling Complexity, p66–68 | procedure + case |
| K25 | Wrap unfixable complexity | Hide unavoidable complexity (hardware, external) behind a simple wrapper [P]. | Ch 8, p68 | rule |
| K26 | Rewrite only if all five hold | (1) estimate from actual redesign experiments shows rewrite is cheaper, (2) much time, (3) better designer than the original, (4) new system built in simple steps with user feedback, (5) resources to keep maintaining the old system meanwhile [P]. | Ch 8 Rewriting, p69 | checklist |
| K27 | Law of Testing | "The degree to which you know how your software behaves is the degree to which you have accurately tested it."; "Unless you've tried it, you don't know that it works." [P]; each test asks a precise question with a specific expected answer; inaccurate tests (false pass or false fail) are worthless; results must be observed [P]. | Ch 9, p71–72 | law (definition-like) |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Rewrite gate** (K26) | rule / review step | "the agent or user proposes rewriting a module or system rather than changing it" / answer the five conditions, with at least one attempted redesign step as evidence of cost / not covered | Converges: Fowler 1999 Ch 2 (rewrite only when the code doesn't work, pdf p56) and Opdyke Ch 13 (rewrite vs copy-modify vs refactor, pdf p313); Beck 1999 Ch 15 "A big refactoring is a recipe for disaster" (pdf p335). |
| **Redesign for the next feature** (K12, K24) | step in an implement skill | "a feature is hard to add to current code" / first a behavior-preserving restructure aimed at that feature, tested on the old behavior, then the feature / partly covered: `to-tickets` "make the change easy" | Converges with Fowler 2e preparatory refactoring (R1, R7) and Beck's quote; 3 authors. |
| **"What problem are you trying to solve?" when complexity grows** (K22, K2) | rule / grilling question | "the solution keeps growing special cases" / stop, restate the underlying problem in one sentence, check it with the user / partly covered: `grill-me`, `to-spec` ask about intent up front | Q4 material (intent handover). Strengthens existing grilling skills mid-task, not new. |
| Evidence before fixing (K14) | — | covered: engineering-discipline §2 rung 1 ("Does this need to exist?"), `static-performance` "Measure next" | Not new. |
| Precise test question (K27) | — | partly covered: `verify` asks for evidence; C15 adds the seen-to-fail half | Fold into C15 notes. |

## Disagreements recorded

- Dead code: K9 says remove unused code; the user's engineering-discipline §3 says "If you notice unrelated dead code, mention it — don't delete it." Both agree for code the change itself orphaned. Recorded, not resolved.
- Rewrites: Kanat's "rewriting ... is essentially an admission of failure as a designer" (p69) is stronger than Fowler's "code has to work mostly correctly before you refactor" (1999 pdf p56), which allows rewrite of broken code.
- Generality: K10/K11 side with Beck and Fowler (YAGNI) against Ousterhout's "somewhat general-purpose" modules; K4 ("when in doubt, design ... like it's going to be used for a long, long time ... keep it flexible", p27) pulls the other way inside the same book.
- Comments: K19 (why only) is between Ousterhout (interface comments first) and Fowler/Beck (extract instead).

## Exemplar trace

- No Pocock-derived skill read cites this book. `to-tickets` "make the change easy" matches K24 in idea; its wording follows Beck (see Fowler 2e digest) — Inference.

## Aged badly or does not transfer (Inference)

- "Laws ... eternal, unchanging" (p9) is overclaimed; treat every law here as opinion unless another source carries data.
- Design-is-not-a-democracy with veto power (p7) is team management; for an agent the user holds the veto.
- "Stupid, dumb simple" is a slogan, not checkable; K16's "New to This Code?" doc section is the checkable part.

## Side questions

- Q4 (use cases / intent handover): K2 per-feature "How would this feature help <purpose>?" sentence and K22 "What problem are you trying to solve?" [P] (p15, p65) — a lightweight intent statement, not use cases.
- Q3: K27 test as precise question + expected answer; no TDD or property testing [P by absence]. Q1, Q2, Q5–Q8: not stated in the source.

## INDEX.md check

Row "`Code Simplicity - Max Kanat-Alexander.pdf`": "1st ed., O'Reilly, 2012 | 90 | Laws of software design; cost of change; simplicity and maintainability" — content confirmed [P]; 90 pages confirmed (pdfinfo). ISBN 978-1-449-31389-0 can be added [P].
