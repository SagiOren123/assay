# Digest: Clausen, Five Lines of Code

- **Identity:** Christian Clausen, *Five Lines of Code: How and when to refactor*, Manning, © 2021, ISBN 9781617298318, foreword by Robert C. Martin [P] (front matter). File `sources/clausen-five-lines.epub` (sha256 e0ce93c1…459391), text `sources/clausen-five-lines.txt` (636498 bytes).
- **Pages read:** all. Front matter, Chs 1–14, Appendix A and the inside-cover rules card were read in full. The index was skimmed (an `rg` shape check confirmed that chunk 013 holds only index lines and the rules card). Read via `bin/prep-read`, 13 chunks.
- **Citation note:** this is an EPUB with no page markers. Claims are cited as chapter + section, with `[Lnnn]` = the line in the .txt where the quote sits. Rules (R) and refactoring patterns (P) carry the book's own numbers.
- **Evidence type overall:** practitioner opinion and teaching experience, drawn from consulting stories. Part 1 is a worked refactoring of one TypeScript game. The rules are "distilled" from Fowler's and Martin's code smells (§13.3.2) and simplified for teaching juniors (Preface). There is almost no data. The few cited studies are Hsee 1998 "Less Is Better" (§9.0), Google's Project Aristotle (§13.1) and Knight Capital 2012 via Doug Seven's blog (§10.8), all [S via book]. Checked 2026-10-07 in source-checks.md: Hsee partly (the effect reverses in joint evaluation), Knightmare partly (8 years, not 7), Aristotle consistent but secondary only. The author says broken-window theory is "disputed, if not disproven entirely" [P] (§13.2.1, [L13601]) and keeps it as a metaphor only.

## Patterns and guidelines

| # | Item | What it says | Where | Evidence type |
|---|---|---|---|---|
| CL1 | Rules as training wheels | The rules have absolute names, and their descriptions carry the exceptions; "follow the rules until you know better" [P]. Rules must be "so simple that we can apply them without thinking": "if we want behavior change, we should err on the side of simplicity" [P]. | §1.2, §1.7, §14.2.5 [L14222] | opinion (cites System 1/2) |
| CL2 | Six-step workflow | Explore, Specify (ideally an automated test), Implement, Test, Refactor, Deliver; refactor "before delivering" [P]. Don't refactor a spike, code about to be retired, or strict performance code [P]. | §1.3, §1.3.2 | opinion |
| CL3 | Safety without tests: step-by-step + compiler + commits | Patterns are "adapted to take advantage of the compiler instead of relying on strong test suites" [P]. "We would rather produce unusual-looking code safely than pretty code with less confidence" [P]. Commit whenever the compiler is happy [P]. | Preface; §3.2.1 [L1780]; §1.4 | opinion |
| CL4 | Five lines; Either call or pass; `if` only at the start | Functions no longer than one pass over the fundamental data structure; one level of abstraction; an `if` chain is atomic [P]. | R3.1.1, R3.3.1, R3.5.1 | opinion |
| CL5 | Temporary rename to enumerate uses (compiler as todo list) | Rename the enum, method or class (e.g. append `_handled`) so compile errors list every use. "This is why we use a temporary name; otherwise, we probably would not have spotted the issue" [P]. It "works well, but only when we don't have other errors" [P]. | §4.1.3, §4.1.7, §4.2 [L3395], §7.2.1 [L10593] | experience |
| CL6 | Never use `if` with `else`; no `switch` with `default`; only inherit from interfaces | Defaults and base-class methods mean "the compiler does not remind us" when a new case is added; map third-party types to your own at the edge [P]. | R4.1.1, R4.2.4, R4.3.2, §7.2.2 [L10793] | opinion |
| CL7 | Specialize method; check the real arguments | Look at the actual call-site arguments before keeping a general parameter; log runtime arguments to find generality you can remove [P]. | §4.2.1–4.2.2, §12.2.3 | opinion |
| CL8 | Try delete then compile | Delete a method, compile, and undo if it errors. Not "while implementing new features" [P]. | P4.5.1 [L4351] | procedure |
| CL9 | Unify only what should change together | "Some connections discovered this way are coincidental ... could also expose some nasty bugs" [P]. Before unifying, ask "Should this be coupled with the source? When this changes, should the source change? Is my team owning the unified code?" [P]. Don't unify the new with the old until both have "reached similar stability" [P]. | §5.6 [L7784]; §10.5 [L11772]; §12.2.2 [L13108] | opinion |
| CL10 | Duplicate, adapt, unify | "Duplicate the code. Work with it and adapt it. If doing so makes sense, unify the code with the source." [P] Sharing raises global change velocity and fragility; duplication raises local velocity [P]. | §10.6 [L11782]; §10.5 [L11766] | opinion |
| CL11 | Enforce sequence (instance as proof) | Put the first step in a constructor: "the instance of the class becomes proof that the code was run" [P]. The author knows of no prior source for this ("I have not come across such a discussion") [P]. | P6.4.1 [L9770], [L9932] | opinion (self-described as novel) |
| CL12 | Invariant ladder | "Eliminate them. If you can't, then teach the compiler ... teach the runtime ... with an automated test ... teach the team ... by documenting ... test them manually ... start praying" [P]. Tests beat docs because tests say when they drift [P]. | §7.3.1 [L10978] | opinion |
| CL13 | Don't fight the compiler | "Needing a cast is a symptom that either we don't understand the types or someone else didn't" [P]. No `any`, no Map-of-strings configs, no defaults ("have the developer take responsibility every time") [P]. | §7.2.2 [L10718], [L10793] | opinion |
| CL14 | Zero warnings, with a ratchet | "only one number of warnings is healthy: zero" [P]. In a legacy codebase, set a cap and lower it monthly, then make warnings errors [P]. | §7.3.2 [L10990] | opinion (alarm-fatigue analogy) |
| CL15 | Five comment categories | Delete outdated, commented-out and trivial comments; turn a comment into a method name; keep one that documents a non-local invariant. The test: "Will this comment ever prevent someone from introducing a bug?" [P] TODO/FIXME/HACK are process invariants: keep their count visible and falling [P]. | Ch 8, §8.5 [L11193], §8.5.1 | opinion (cites Pike, Fowler, Henney) |
| CL16 | Four kinds of incidental complexity | Ignorance, waste ("there is absolutely no occasion for skipping best practices"), debt (fine "as long as it has an expiry date"), drag [P]. | §9.2.1–9.2.4 [L11312], [L11318] | opinion |
| CL17 | Expiry by default | For a frozen project, revert to a tag and delete it in six weeks: "unless deliberate action is taken, the code will disappear" [P]. Feature-flag removal is scheduled "at most six weeks" out; experimental config gets its removal reminder up front [P]. | §9.5.1 [L11482], §9.9.1, §10.8 [L11936] | opinion (Dan North's six-week figure, anecdotal) |
| CL18 | Strangler fig with a monitoring gate | Route all calls to legacy code through one gate class that logs success and failure per call. Migrate the most-called parts, delete the least-called [P]. | §9.4.1–9.4.2 | procedure |
| CL19 | Documentation algorithm | "If the subject changes often, then there is nothing to be gained by documenting it. Else if we will use it rarely, then document it. Else if we can automate it, then automate it. Else learn it by heart." [P] Docs need to be relevant, accurate and discoverable [P]. | §9.7, §9.7.1 [L11538] | opinion |
| CL20 | Delete bad tests | Optimistic: "Never trust a test you have not seen fail" [P]. Pessimistic: zero tolerance for always-red tests. Flaky: "We act if and only if a test is red" [P]. Complicated: "If the test is more complicated than the code, how do we know whether the code or the test is wrong?" Refactor the code, not the test [P]. | §9.8.1–9.8.5 [L11562], [L11570], [L11574] | opinion |
| CL21 | Spike, and the product is knowledge | Never let spike code into production; summarise a spike's outcome on one slide [P]. 80:20 production code to tooling (from DevOps Handbook) [S via book]. | §10.2, §10.3 | opinion |
| CL22 | Observe, don't predict | "If it doesn't change, do nothing. If it changes unpredictably, refactor only to avoid fragility. Otherwise, refactor to make accommodations for the types of changes that have happened in the past." [P] Code's solidity should match confidence in its direction [P]. | §11.3, §11.4 [L12533] | opinion (chess story) |
| CL23 | Build minimally; optimize only on a failing performance test | "only solve the problem we have, not the problem we can imagine" [P]. Benchmark, load and performance-approval tests; "code is efficient until proven otherwise" [P]. Profile; work on the bottleneck only; isolate tuned code [P]. | §12.2.1 [L13098], §12.3 [L13126], §12.3.2–12.3.6 | opinion (Goldratt for the theory of constraints) |
| CL24 | Make bad code look bad | When you can't do it properly, don't polish to "good enough": "If you cannot make it good, make it stand out" [P]. Three rules: "Never destroy correct information. Do not make future refactoring harder. The result should be eye-catching." [P] | §13.1–13.2 [L13593], §13.4 [L13691] | opinion |
| CL25 | Green to green; switch context only at green | "We should only ever switch context from and to green states" [P]. On an urgent interrupt, `git reset` to the last green state instead of parking a half-done refactoring [P]. | §14.2.1 [L14176] | opinion |
| CL26 | Rules are tools, not laws | Don't "use them to police your teammates" [P]. Ask the team: do they understand it, are they happy with it, is there a simpler version [P]. | §14.2.3–14.2.4 [L14192] | opinion |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| **Lean on the compiler: temporary rename to enumerate uses** (CL5, CL8, CL13; Feathers F30) | rule line in a refactoring skill | Use when: changing every use of a type, enum, method or field across files. Check: the build must be clean first; temporarily rename the symbol, use the compiler error list as the worklist, then restore the name; report how many sites were found. **not covered** (no rename/compiler-worklist step in `clean-code` or `implement`) | New C31. Two authors (Feathers, Clausen). For agents it beats grep, which misses dynamic or aliased uses. Caveat from both books: it only works in a typed build that currently compiles. |
| **Invariant placement ladder** (CL11, CL12, CL15) | rule | Use when: the agent writes a comment, doc line or review note that states a constraint ("must be called before", "never null", "keep in sync with"). Do: try in order to make the illegal state impossible, then put it in the type system, then a test, then a comment that names the invariant, then a manual check; record which rung was reached. Check: rung named in the reply. **partly covered:** C3 (errors out of existence), C5 (why goes in the code) | New C32. Single source; similar ideas elsewhere: Ousterhout "define errors out of existence", Martin and Fowler on comments vs code. |
| **Temporary things carry an expiry** (CL16, CL17, CL15 TODOs) | rule | Use when: the agent adds a workaround, feature flag, TODO/FIXME, compatibility shim, or "for now" code. Do: write the removal condition, plus a date or trigger, next to it and in the task list. Check: `rg TODO\|FIXME\|HACK` lines carry a condition. **not covered** | New C33. Single source (opinion). Tidy First? is next and may converge. |
| **Never silence the checker** (CL13, CL14) | strengthens C26 | Same rule, compiler side: no casts or `any`, no `# type: ignore` or `eslint-disable`, no new warning, made only to get green. | C26 is about tests; this adds types, warnings and lints. Partly covered for TypeScript only: `ts-annotations-and-assertions` (no `as any`, `@ts-expect-error` + reason, l.34–35). Not language-general. |
| **Delete bad tests; refactor code, not tests** (CL20) | strengthens C15, C24 | — | "Never trust a test you have not seen fail" (C15); a complicated test means a design problem in the code (C24). |
| **Green to green** (CL25, CL3 commit when compiler happy) | strengthens C16 | — | Adds: on an interrupt, reset to the last green state rather than switching away mid-refactoring. |
| **Unify only what should change together** (CL9, CL10) | strengthens C14 | — | A pre-unification check of three questions. Feeds the duplication disagreement. |
| **Observe, don't predict; build minimally** (CL22, CL23, CL7) | covered | engineering-discipline §2 ("No features beyond what was asked", "Nothing speculative") | Adds a usable test: refactor toward change that has *already happened*. |
| **Make bad code look bad** (CL24) | covered in spirit | failure-evidence ("Report ... not a success story") | For agents: when out of budget, leave visible markers (a FIXME naming the invariant, blank lines where a split would go) rather than a half-polish that hides the gap (Inference). |
| **Documentation algorithm** (CL19) | background | single-source-of-truth already says "omit if the agent can look it up cheaply" | Close match to the dotclaude rule (Inference). |

## Disagreements recorded

- **Duplication:** Clausen duplicates first, then unifies "if doing so makes sense", and only once both copies are equally stable (§10.6, §12.2.2). Fowler and Beck's rule of three unifies on the third copy. Martin (G5) is against any duplication. Clausen keeps coincidental duplication on purpose (draw code, §4.3.3).
- **Dead code:** "delete unused code as quickly as possible" [P] (§2.2.2 [L1260]) and all of Ch 9 ("Love deleting code") vs engineering-discipline §3 ("mention it — don't delete it"). Clausen agrees with Martin's G9. He adds one limit: don't Try-delete-then-compile while implementing a feature (P4.5.1).
- **Comments:** Clausen keeps only invariant-documenting comments (Ch 8), close to Martin and Fowler. Ousterhout writes interface comments first.
- **Tests vs compiler:** Clausen leans on the compiler where others lean on tests (Preface: patterns adapted "instead of relying on strong test suites"). Fowler and Feathers require tests before refactoring. Clausen says his no-test stance comes from the teaching setting: "this probably is not true for real systems" [P] (§1.7).
- **Getters/setters:** no disagreement. R6.1.1 converges with Beck IP B24 (a visible getter means "logic should be elsewhere") and Fowler's Feature Envy.

## Exemplar trace

- `clean-code` (dotclaude) critiques Martin. Clausen calls his own rules simplified Martin and Fowler smells (§13.3.2) [P]. No dotclaude skill cites Clausen.
- CL1 (rules must be simple enough to apply without thinking; names absolute, exceptions in the body) is a conversion-pattern rule for writing agent rules, not a code rule (Inference). It matches how dotclaude rules are written: short headline, then the exceptions.

## Aged badly or does not transfer (Inference)

- The OO and TypeScript machinery (classes per enum value, private-constructor enums, strategy classes) is heavy for languages with sum types or pattern matching. The author says an object with one method is a higher-order function (§14.2.6).
- Five lines as a hard limit: the book admits the number matters less than having a limit (§3.1.1). It conflicts with Ousterhout's deep modules (Kanat and Ousterhout digests).
- The team-process chapters (branch limits, Fridays for non-ticket work, slides for spikes) are aimed at human teams. For agents, the transferable part is expiry and visibility.
- The six-week figure is Dan North's anecdote, not data.

## Side questions

- **Q2:** not stated. Clausen never states the rule of three. His duplicate→adapt→unify process (§10.6) is a different trigger.
- **Q3:** Clausen, not a Q3 book, gives [S]: "Never trust a test you have not seen fail" [P] (§9.8.1 [L11562]), from "the test-first community", and recommends Beck *TDD* (§14.3.3).
- **Q1:** not stated (Meyer). He cites Mitchell & McKim, *Design by Contract, by Example*, for command-query separation (§5.3.2) [S via book].
- **Q4–Q8:** not stated in the source.

## INDEX.md check

Row "`Five Lines of Code_ How and when to refactor.epub`": "Clausen, *Five Lines of Code*, 2021 | epub | Rule-based refactoring: functions of 5 lines or fewer; refactoring patterns driven by rules | Scaffold fading (rules vs judgement)":
- confirmed: rule-based refactoring; the 5-line rule (R3.1.1); refactoring patterns driven by rules.
- the "Scaffold fading" fit is confirmed: rules are "like training wheels" (§1.2) and Shuhari (Preface).
- missing: Part 2 (Chs 7–14) is socio-technical: compiler collaboration, deleting code, feature toggles, optimization, "make bad code look bad". Suggested addition: "Part 2: compiler as safety net, delete-code/expiry, feature toggles".
