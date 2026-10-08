# Digest: Beck, Tidy First?

- **Identity:** Kent Beck, *Tidy First? A Personal Exercise in Empirical Software Design*, O'Reilly, © 2024 (first release 2023-10-17), ISBN 978-1-098-15124-9, foreword by Larry Constantine [P] (pdf p6). File `sources/beck-tidy-first.pdf`, 125 pages (pdfinfo); .txt 160930 bytes.
- **Pages read:** pdf p1–125, all. Front matter, Chs 1–33 and the annotated reading list (p93–96) were read. The index (p97–99) was skimmed. Read via `bin/prep-read`, 3 chunks.
- **Citation note:** printed page = pdf page − 24 (pdf p27 = printed p3; pdf p101 = p77). Claims are cited by printed page.
- **Evidence type overall:** experience and opinion. Beck flags his weak spots himself. The cost graphs are "not actual data" [P] (p81). The claim that some coupling is inevitable rests on "confident assertion" [P] (p85). The coupling trade-off is "something I believe but can't prove" [P] (p86). The theory comes from Yourdon & Constantine's *Structured Design* (1979): "Everything in Tidy First? restates points made in Structured Design" [P] (p96). The foreword says the theory has been validated by "hundreds of research studies" [S, uncited] (p xii).

## Patterns and guidelines

| # | Item | What it says | Where | Evidence type |
|---|---|---|---|---|
| TF1 | Tidyings catalog | 15 tiny structure moves: guard clauses, dead code, normalize symmetries, new interface/old implementation, reading order, cohesion order, move declaration and initialization together, explaining variables and constants, explicit parameters, chunk statements, extract helper, one pile, explaining comments, delete redundant comments [P]. | Chs 1–15, p3–32 | experience |
| TF2 | Don't mix | When reordering for reading order: "Resist the temptation to apply any other tidyings at the same time ... Don't mix." [P] "As always, separate the tidying commit from the behavior change commit." [P] | p11, p17 | opinion |
| TF3 | Separate tidying PRs | Tidyings "go in their own PRs, with as few tidyings per PR as possible" [P]. Each switch between tidying and changing behavior opens a new PR [P]. | Ch 16, p35–36 | experience |
| TF4 | Tidy only for the next change | "Tidying is not looking toward a far-ahead future. Tidying meets an immediate need." [P] Bigger batches raise collision, interaction and speculation costs [P]. | Ch 18, p43–45 | opinion ("directionally accurate" numbers) |
| TF5 | Rhythm: minutes to an hour | "More than an hour of tidying at a time before making a behavior change likely means you've lost track of the minimum set of structure changes needed" [P]. Tidyings cluster where changes cluster (Pareto 80/20, asserted) [P]. | Ch 19, p47–48 | opinion |
| TF6 | Untangle, or discard and restart | When tidyings and behavior changes get tangled: ship as is, untangle, or "Discard your work in progress and start over, tidying first". Beck encourages trying the last [P]. "The sooner you realize the need to untangle, the smaller the job is" [P]. | Ch 20, p49–50 | opinion |
| TF7 | First / after / later / never | Never: the code will never change again. Later: keep a Fun List. After: you'll change the same area soon, it's cheaper now, and the cost is in proportion. First: it pays off immediately and "You know what to tidy and how" [P]. "Bias away from speculation." [P] | Ch 21, p51–54 | opinion |
| TF8 | Tidy-first inequality | If cost(tidying) + cost(change after tidying) < cost(change without tidying), "absolutely tidy first", and "set and maintain boundaries for how far you'll go" [P]. Otherwise tidying is a matter of judgment (amortization, options) [P]. | Ch 27, p73; Ch 25, p68 | model |
| TF9 | Stop after one | "When you're tidying first, resist the urge to eat the next one. Tidy to enable the next behavior change. Save the tidying binge for later" [P]. "Managing the urge to keep tidying is a key tidying skill." [P] | Ch 33, p91; Ch 17, p39 | opinion |
| TF10 | Reversible vs irreversible | Structure changes are generally reversible: "Because there is so little value to avoiding mistakes, we shouldn't invest much in doing so" [P]. Irreversible decisions get slow, repeated checks. Code review that treats both alike is "a waste" [P]. Make an irreversible step reversible: put a prototype in production behind a feature flag, after tidying so it needs only a few flag checks [P]. | Ch 28, p75–76 | opinion |
| TF11 | Coupling is relative to a change, and visible in history | Two elements are coupled "with respect to a particular change". "Analyzing coupling cannot be done simply by looking at the source code ... see which pairs of files tend to show up together in commits. Those files are coupled." [P] Before a messy change, check which tidyings reduce coupling [P]. | Ch 29, p77–79 | definition + suggested experiment |
| TF12 | Constantine's Equivalence | cost(software) ≈ cost(change) ≈ cost(big changes) ≈ coupling [P]. Change costs follow a power law (asserted, deferred to the next book) [P]. | Ch 30, p81–83 | model (no data) |
| TF13 | Don't squeeze out all coupling | Reducing coupling for one class of changes raises it for others, "something I believe but can't prove" [P]. | Ch 31, p86 | opinion (flagged) |
| TF14 | Cohesion, one move at a time | Put coupled elements in one container and move uncoupled ones out. "Make no sudden moves ... Move one element at a time." [P] | Ch 32, p89–90 | opinion |
| TF15 | Dead code: log before deleting | "Delete it." If you suspect it's unused, log its use in production first; "delete only a little code in each tidying diff" [P]. | Ch 2, p5 | opinion |
| TF16 | Explaining comments at the defect | "Immediately upon finding a defect is a good time to comment", e.g. "// Be sure to change ../foo if you add another case" [P]. | Ch 14, p29 | opinion |
| TF17 | One pile | When code is split in a way that hinders understanding, inline it into one pile, then re-split [P]. "The biggest cost of code is the cost of reading and understanding it" [P]. | Ch 13, p27 | experience |
| TF18 | New interface, old implementation | Implement the interface you wish you could call, by calling the old one; migrate callers later. "the micro-scale essence of software design" [P]. | Ch 4, p9 | opinion |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Separate structure and behavior commits** (TF2, TF3, TF6) | strengthens C13 | — | Beck is a second author for C13. Adds: if the work is already tangled, the cheapest clean history may be to restart with the tidying first. The user's gain: structure-only commits can be reviewed fast or skipped (TF10). |
| **Tidy for the next change only, timeboxed** (TF4, TF5, TF7, TF8, TF9) | strengthens C20 (+ C9) | — | Adds a decision rule (the TF8 inequality; first/after/later/never), a bound (stop after the tidying that enables this change; "more than an hour" is a stop signal) and a parking place (Fun List = C9's later list). Fowler, Kanat, XP and Beck all converge on preparatory refactoring. |
| **Co-change coupling check** (TF11) | strengthens C12 | Use when: about to change a file in an unfamiliar repo. Do: `git log --name-only` co-change counts for the target file; list the top partners as likely ripple sites. Check: the list is in the plan. Not covered (C12 traces code paths only). | Adds history to C12's code-path trace. Clausen §2.1.2 converges on the idea: "things that change together should be together". |
| **Reversibility triage** (TF10; Petre D8) | rule | Use when: choosing between designs or about to make a change that is hard to undo (schema, public API, data migration, service extraction). Do: label it reversible or irreversible; reversible → proceed in small steps with light checks; irreversible → slow down, ask, or first make it reversible (flag, adapter, dual-write). Check: label in the plan. Partly covered: engineering-discipline §1 ("before anything destructive ... ask") covers actions, not design decisions | New C34. 2 authors (Beck, Petre D8 "keep options open"). |
| **Explaining comment at the defect** (TF16) | strengthens C5, C32 | — | The rung "write a comment naming the invariant" in C32, with the defect as the trigger. |
| **One pile** (TF17) | strengthens C14 | — | Same move as Beck IP (inline all, re-split) and Clausen §13.5.8. |

## Disagreements recorded

- **With Ousterhout, explicitly:** *A Philosophy of Software Design* is "presented dogmatically—always keep your code as clean as you possibly can. The question mark in Tidy First? is a direct response." [P] (p95). Ousterhout's investment mindset (strategic programming) vs Beck's "it depends", weighed by time value and options.
- **Dead code:** Beck says "Delete it" (p5). So do Martin (G9) and Clausen (§2.2.2, Ch 9), three authors in all, against engineering-discipline §3 ("mention it — don't delete it"). Beck's safeguard: when unsure, log use in production first, and delete a little per diff. The config rule is about *unrelated* dead code during a change. Beck's tidying is about code in the area you're changing (Inference). This is a scope difference, not a direct contradiction.
- **Separate commits:** Beck and Feathers (C13) vs Fowler 2e, who is "not convinced" (pdf p65).
- **Code review:** Beck suggests not reviewing tidying PRs once trust exists (p37, p46). Most other Batch 1 books assume review or pairing.

## Exemplar trace

- `to-tickets` cites "Make the change easy, then make the easy change" (C20 overlap): Beck's tweet idea, given its book-length treatment here (Inference). No dotclaude skill cites *Tidy First?*.

## Aged badly or does not transfer (Inference)

- The PR and code-review economics (Chs 16, 18) assume human reviewers with latency. For an agent, a separate commit still lowers the user's review cost, so the advice transfers in a changed form.
- The finance chapters (NPV, options) are framing, not procedure. At the scale of tidying Beck says not to calculate (p74).

## Side questions

- **Q2:** not stated (no rule of three).
- **Q3:** not stated beyond the aside that TDD-ing options pricing showed the need for an epsilon in float comparisons (p69) [P].
- **Q1, Q4–Q8:** not stated in the source.

## INDEX.md check

Row "`dokumen.pub_tidy-first-…-6847419.pdf`": "Beck, *Tidy First?*, 1st ed., O'Reilly, © 2024 | 125 | Small tidyings; separate structure changes from behaviour changes; coupling, cohesion and the economics of when to tidy":
- all confirmed [P]: 125 pages (pdfinfo); © 2024 (p6; first release Oct 2023); 15 tidyings (Part I); separate structure and behavior (Ch 16); coupling and cohesion (Chs 29–32); economics (Chs 24–27).
- could add: "reversible vs irreversible decisions (Ch 28)".
