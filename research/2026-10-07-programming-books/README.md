# Programming books: patterns to adopt as agent skills, rules and agents (2026-10-07)

Status: wip
Date: 2026-10-07 (run); sources accessed 2026-10-07
Run by: claude-opus-5-5, effort high, inline in a Claude Code session (no subagents), plain prompt in PROTOCOL.md; from 2026-10-08, one Opus reader subagent per book plus the main session as judge (READER-BRIEF.md)
Contract: v0.2
Type: literature

## Question

See [PROTOCOL.md](PROTOCOL.md) (user's prompt verbatim, plus the TASKS.md item it refines).

## Verdict

Interim, after Batch 2 of 3. That is 32 books on code craft, design, testing, domain-driven design and legacy code: 28 read in full, 2 in part (Meyer, Koskela), 2 (SICP, McConnell) only from verified outside-model quotes, and Booch skipped (Deviations). [CANDIDATES.md](CANDIDATES.md) holds 68 candidates; the tables below show them all once. Batch 3 may re-rank and move rows between tables; the format stays.

**How to read the tables.**
- **Conflicts** come first: the book and your config disagree, and the other tables assume your side until you decide.
- **New** means a new file: a skill, rule or agent (including skills config already points to that don't exist). **Change** means an edit to an existing file, named in `Target` (file + section; dotclaude @13b8bb2).
- **Must** means three things together: at least 3 supporting authors, a gap in config, and a direct effect on what the agent does. **Suggested** holds the rest; there `Why` says why it is not a must.
- **Sources (n)**: the first 3 supporting authors and the count of distinct supporting authors, from a row's Books and Evidence cells in CANDIDATES.md. Authors who dispute a row are not counted; `Why` names them. Papers add evidence, not authors (Cheng 2025). Rows that back the same idea are folded into one: `C61 (+C2)`, counting authors across both.
- **Order**: by Sources count, then by size of the config gap (not covered, then dangling reference, then partly covered).
- **Theme**: testing, debugging, refactoring/legacy, design, DDD, agent-process.
- New testing rules go into one new rule file, `testing.md`: config has no language-general testing rule (`py-testing` and `ts-engineering` are per language).
- **Decision** is yours: `adopt`, `test` (try on agents first), `skip` or `later`, with an optional note after a dash.

### Conflicts: settle first

| ID | Book position | Your config | Sources (n) | Recommend | Decision |
|---|---|---|---|---|---|
| C53 | Reuse only within one bounded context; across contexts, duplicate and say why | engineering-discipline §2 rung 2 "Already in this codebase? → reuse it" (no context scope) | Millett & Tune, Evans, Vernon, … (7) | Add a context-scope clause to rung 2 | |
| C4 | Leave the design as if planned for the change; restructure when it isn't | engineering-discipline §3 surgical changes | Ousterhout, Beck, Martin, … (4) | Keep §3; take Beck's bounded version: clean only inside the task's own diff, list the rest (C9) | |

### Must: new additions

| ID | Name | Form | Theme | What + when | Why | Sources (n) | Decision |
|---|---|---|---|---|---|---|---|
| C26 (+C37) | Never weaken a failing test to get green | rule (`testing.md`) | testing | When a test fails: no skip, delete, loosened assert or xfail; only a behaviour change may edit an existing assertion | The agent failure users notice most; Koskela adds a diff check | Beck, Thomas & Hunt, Martin, … (10) | |
| C27 | Acceptance test through the real entry point first (`tdd`) | skill | testing | Before units, one failing test that drives the real CLI/route/`main` in domain words | `implement` l.9 points to `/tdd`, which does not exist | Freeman & Pryce, Thomas & Hunt, Beck, … (10) | |
| C24 | Test pain is a design question | rule (`testing.md`) | testing | Long setup, many mocks or private access in a test: stop and name the coupling as a design issue | Stops mocking around a bad design | Beck, Thomas & Hunt, Feathers, … (9) | |
| C14 (+C31) | Refactoring pass (`refactoring-pass`) | skill | refactoring/legacy | Restructuring without behaviour change: named catalog steps, tests after each, compiler as worklist | `clean-code` points to it; draft is untracked, finish and commit it | Fowler, Feathers, Beck, … (9) | |
| C61 (+C2) | Contract-first change (`contract-first`) | skill | design | Before a non-trivial function/class/CLI: pre/postconditions (one owner each), invariant, interface comment | Contract before code; a hard-to-write comment is a stop signal | Meyer, Evans, Fowler, … (9) | |
| C19 | Rewrite gate | rule (step in `legacy-code-changes`) | refactoring/legacy | When a rewrite is proposed: answer the written conditions (cost, why better, small steps) first | Rewrites are the costliest wrong call; not covered | Kanat, Fowler, Beck, … (7) | |
| C35 | Debugging procedure (`debug`) | skill | debugging | Cause unknown after one look: reproduce, check the plug, look, isolate, one change, fix toggle | No debug skill exists | Agans, Thomas & Hunt, Beck, … (7) | |
| C21 | Property test from the contract; pin the failing case | skill step (`tdd`) | testing | Code with a stateable invariant: one property test; copy the shrunk failure into a unit test | `py-testing` covers Python only | Thomas & Hunt, Kernighan & Pike, Evans, … (7) | |
| C28 | Precise, non-vacuous assertions | rule (`testing.md`) | testing | Writing a test: assert what the scenario drives; expected values never derived from the code under test | Vacuous asserts pass on broken code | Freeman & Pryce, Beck, Kanat, … (7) | |
| C36 | Sibling-bug sweep | skill step (`debug`) | debugging | After a fix: name the mistake as a pattern, search for it, fix or list each hit | Fix the class of bug, not one instance | Kernighan & Pike, Thomas & Hunt, Agans, … (6) | |
| C7 (+C8) | Legacy change procedure (`legacy-code-changes`) | skill | refactoring/legacy | Changing untested code: characterize current behaviour, find a seam, then change | `clean-code` points to it; does not exist | Feathers, van Deursen & Seemann, Birchall, … (6) | |
| C55 | Test behaviour through a stable seam | rule + Humble Object (`testing.md`) | testing | Business-rule tests drive a use case or public API, not the class structure | Tests that survive refactoring; Koskela disputes how tight the cut is | Martin, Winters, Freeman & Pryce, … (6) | |
| C64 | Test-smell review | review flag set (`testing.md`) | testing | After writing or editing tests: flag mock-of-mock, call-count checks, conditional stubs, sleeps | Three books devoted to it; agent-written tests are the risk | Tarlinder, Koskela, Birchall (3) | |

### Must: changes to current config

| ID | Name | Target | Theme | What + when | Why | Sources (n) | Decision |
|---|---|---|---|---|---|---|---|
| C1 | Red-flag design review | `decision-review` (new step) | design | Reviewing a diff or design: walk a fixed red-flag list; each finding cites a line and names the flag | Widest convergence; McConnell's data: reviews find what tests miss | Ousterhout, Fowler, Beck, … (12) | |
| C16 | Revert to green on surprise; stop when unsure | engineering-discipline §4 | agent-process | A step breaks tests and the cause isn't obvious: restore last green, redo smaller | Ends debugging spirals; most-cited agent habit in the run | Fowler, Freeman & Pryce, Martin, … (11) | |
| C15 | A test must be seen to fail | `verify` Rules | testing | Before trusting a test as proof: inject the fault or revert the fix, see red, restore | `verify` asks for evidence, not a seen failure | Fowler, Feathers, Thomas & Hunt, … (10) | |
| C32 | Invariant placement ladder | engineering-discipline §5 | design | Stating a constraint: make it impossible, then type, then test, then comment, then manual check | One home for each rule | Clausen, Winters, Vernon, … (9) | |
| C9 | Single-goal editing | engineering-discipline §3 | agent-process | A second change suggests itself mid-task: park it on a list, finish the first goal | §3 covers dead code only; diffs that match the request | Feathers, Fowler, Beck, … (8) | |
| C48 | Pattern-fit gate | engineering-discipline §2 | design | Before adding a named pattern, layer or framework: state the force it resolves and the cheaper option | Stops speculative abstractions and pattern cargo | Evans, Vernon, Millett & Tune, … (8) | |
| C17 | Hard-to-name stop signal | engineering-discipline §1 | design | No short accurate name for a new thing: stop and raise it as a design question | A cheap stop before a design goes wrong | Ousterhout, Fowler, Beck, … (6) | |
| C29 | Escaped-defect follow-up | engineering-discipline §4 | debugging | Fixing a bug that reached the user: add "why wasn't it caught?" and one preventive change | §4 has the reproducing test, not the follow-up | Beck, Martin, Agans, … (6) | |
| C23 | Success-criteria question | `to-spec` (grilling step) | agent-process | Starting a spec or a task with a stated solution: "how will we know this succeeded?"; value tables | One question that pins "done" | Thomas & Hunt, Kanat, Vernon, … (5) | |
| C33 | Temporary things carry an expiry | engineering-discipline §3 | agent-process | Adding a workaround, flag, shim or TODO: write its removal condition and log it as a task | Flags and shims removed on time; not covered | Clausen, Winters, Meyer, … (5) | |
| C34 | Reversibility triage | engineering-discipline §1 | agent-process | Choosing a design: label it reversible or not; slow down only on one-way doors | Care goes where it pays | Beck, Petre, Winters, … (5) | |
| C20 | Redesign for the next feature | `implement` (new step) | refactoring/legacy | A change is awkward in the current structure: bounded prep refactor first, then the change | `to-tickets` has it for planning only | Fowler, Kanat, Beck, … (5) | |
| C40 | One owner per check | engineering-discipline §5 | design | Adding a guard: decide caller or callee owns the condition, never both | No layered defensive checks; disputed by van Deursen & Seemann | Meyer, Thomas & Hunt, Evans, … (5) | |

### Suggested: new additions

| ID | Name | Form | Theme | What + when | Why only suggested | Sources (n) | Decision |
|---|---|---|---|---|---|---|---|
| C45 | Find the missing concept | skill | design | Awkward code: collect domain-term evidence, propose 1–3 candidate concepts | Heavy skill; overlaps C1 and C17 | Evans, Vernon, Millett & Tune, … (6) | |
| C25 | Learning test before an unfamiliar API | skill step (`tdd`) | testing | Before relying on an unverified API behaviour: a tiny probe test | Partly covered by `verify` | Beck, Thomas & Hunt, Freeman & Pryce, … (4) | |
| C11 | Story of the system | skill | design | Onboarding to a repo: architecture in 2–3 concepts and its simplifications | Onboarding only | Feathers, Evans, Meyer (3) | |
| C66 | Slow-suite triage | skill | testing | Suite or CI slow: time per phase and test, then a fixed checklist | Not covered, but triggers rarely | Koskela, Tarlinder, McConnell (3) | |
| C42 | Context map and integration strategy | skill | DDD | Integrating with another system: map as-is, ask if needed, name one relationship per contact | DDD-specific | Evans, Vernon, Millett & Tune (3) | |
| C54 | Dependency-direction audit | skill (script + report) | design | Reviewing a layout: import graph, cycles, policy importing I/O | Tool work; per project | Martin, van Deursen & Seemann, Abelson & Sussman (3) | |
| C10 | Scratch refactoring to understand | skill step (`legacy-code-changes`) | refactoring/legacy | Code too tangled to read: refactor in a throwaway worktree, note findings, discard | Niche | Feathers, Birchall (2) | |
| C65 | Flaky-test triage | skill | testing | Intermittent failure, or about to add a sleep or retry: avoid, control, isolate | Not covered; triggers rarely | Koskela, Tarlinder (2) | |
| C63 | Test list from the specification (`test-design`) | skill | testing | Before the first test: partitions, boundaries, 0-1-many from the spec | Two authors | Tarlinder, Koskela (2) | |
| C57 | State-event matrix audit | skill | design | Code with modes or states: transition table, every unhandled cell gets a test | One author | Martin (1) | |
| C67 | Evidence before keeping or removing legacy behaviour (`spec-recovery`) | skill | refactoring/legacy | Rewriting or deleting old code: classify each branch keep/drop/ask from its history | One author; strong for rewrites | Birchall (1) | |
| C68 | Cold-start onboarding audit | agent | agent-process | New or inherited repo: fresh agent follows only the README, logs every guess | One author; cheap to try | Birchall (1) | |

### Suggested: changes to current config

| ID | Name | Target | Theme | What + when | Why only suggested | Sources (n) | Decision |
|---|---|---|---|---|---|---|---|
| C43 | Anticorruption translation at one seam | `codebase-design` | DDD | Consuming a foreign model: translate in one adapter; foreign names stay inside it | DDD-specific; adapters cover part | Evans, Vernon, Millett & Tune, … (6) | |
| C12 | Change-impact sketch | `implement` | refactoring/legacy | Before changing code the agent didn't write: list effect paths, name the pinch point | codegraph already gives call paths | Feathers, Fowler, Beck, … (5) | |
| C44 | Consistency boundary per invariant | `codebase-design` | DDD | A rule spanning several records: name the cluster that holds it at commit | DDD aggregates only | Evans, Vernon, Millett & Tune, … (4) | |
| C18 | Change interface or implementation, not both | `to-tickets` | design | Changing a published interface: one side per step, old form deprecated | Expand–contract in `to-tickets` covers it | Beck, Fowler, Kernighan & Pike, … (4) | |
| C41 | Language drift check | `domain-modeling` | DDD | A term in the request isn't in code or glossary: list mismatches both ways | `domain-modeling` covers part; Vernon disputes keeping a glossary | Evans, Vernon, Millett & Tune, … (4) | |
| C13 | Mechanical edits separated | git-workflow | agent-process | Codemod, rename or sed across files: own commit, no hand edits mixed in | Fowler 2e disputes it | Feathers, Beck, Winters (3) | |
| C46 | Use the established formalism first | `domain-modeling` | DDD | Modeling money, time, units, graphs: consult the published model first | Rare trigger | Evans, Millett & Tune, Fowler (3) | |
| C22 | Don't keep coincidental fixes | failure-evidence | debugging | A symptom went away unexplained: find the cause or revert the extra edits | Partly in failure-evidence | Thomas & Hunt, Martin, Agans (3) | |
| C30 | Say no with an offer | engineering-discipline §1 | agent-process | Request can't be met as asked: say why, offer the doable part with a gap list | "Push back when warranted" covers most | Martin, Beck, Meyer (3) | |
| C39 | Baseline before change | `verify` | testing | Repo status unknown: run checks before the first edit, report only new failures | Partly covered | Winters, Abelson & Sussman, McConnell (3) | |
| C47 | Core-first triage | `improve-codebase-architecture` | design | Choosing what to work on first: state the core concern; generic work stays minimal | Skill uses hot spots instead | Evans, Millett & Tune, Birchall (3) | |
| C50 | Structure rules with flagged exceptions | `writing-for-agents` | agent-process | Adding or breaking a project rule: flag each exception; many exceptions → change the rule | Meta-rule for your config; low urgency | Evans, Martin, Meyer (3) | |
| C5 | Why goes in the code, not the commit | git-workflow | agent-process | Committing a subtle fix: the reason a reader needs goes in a code comment | `clean-code` reference covers comments | Ousterhout, Beck, Winters (3) | |
| C59 | Fail closed; suppressions carry a reason | engineering-discipline §5 | design | Dispatch or auth code: ambiguity errors, missing policy denies; each suppression gives a reason | Partly in §5 | van Deursen & Seemann, Meyer, Birchall (3) | |
| C60 | Lifetime and concurrency review | `decision-review` | design | Caches, singletons, pools, async handlers: check captive dependencies and disposal | Not covered; Batch 3 (Nygard, Kleppmann) may raise it | van Deursen & Seemann, Abelson & Sussman (2) | |
| C3 | Define errors out of existence | engineering-discipline §5 | design | Adding an error path: redefine, mask, aggregate, crash or expose, by choice | Partly in §2 | Ousterhout, Fowler (2) | |
| C38 | Dependency intake check | engineering-discipline §2 | agent-process | Adding a third-party dependency: tests, maintainer, compatibility, pin the version | Partly in the §2 ladder | Winters, van Deursen & Seemann (2) | |
| C51 | Redelivery-safe message handler | `codebase-design` | design | Writing a message or webhook consumer: idempotent, order-tolerant | Waits for Nygard (Batch 3) | Vernon, Millett & Tune (2) | |
| C52 | Events-first modeling | `domain-modeling` | DDD | Modeling a new workflow: past-tense events first, then commands, then aggregates | DDD-specific | Vernon, Meyer (2) | |
| C58 | Progress as working slices; halfway cut | delegation | agent-process | Multi-step work with a budget: report working slices; at half budget, ask what to cut | Agent-specific and promising; few authors | Martin, Meyer (2) | |
| C62 | Command–query separation | `clean-code` | design | A function returns a value: flag hidden writes; `--check` modes must not fix | Two authors | Meyer, Fowler (2) | |
| C6 | Config-parameter question | engineering-discipline §2 | design | Adding an option: can the caller choose better than the module can compute? | §2 "no configurability" covers it | Ousterhout, Meyer (2) | |
| C49 | Escalate only design-doc-changing edits | engineering-discipline §1 | agent-process | A change would alter the glossary, architecture doc or an ADR: ask first | One author | Evans (1) | |
| C56 | Unstated-behaviour sweep | `verify` | agent-process | Before calling a spec done: list behaviours the spec didn't state, ask about each | One author | Martin (1) | |

## Method

PROTOCOL.md reading plan. Each book was hardlinked into `sources/`, then extracted with `bin/totext` and chunked with `bin/prep-read`. It was read in full, chunk by chunk (Batch 1 inline; from Batch 2 book 7 on by one Opus reader subagent per book, READER-BRIEF.md). Exceptions are in Deviations: Meyer and Koskela read in part; SICP and McConnell taken only from outside-model quotes verified against the `.txt`. A digest was written per book (`digests/`, PROTOCOL fields), and the candidates were merged into CANDIDATES.md after each book. Coverage of each candidate was checked against dotclaude config @13b8bb2 with `rg` (every query is in fetch-log.md). Each quote was checked against the `.txt` before it went into a digest. Exemplar check: the digests' "Exemplar trace" sections.

## Unverified / caveats

- Inferences are marked: the effect on agent and on user, and every "Aged badly" section.
- Studies the books cite were [S] via the book. Those you supplied were checked on 2026-10-07 in [digests/source-checks.md](digests/source-checks.md): 3 confirmed, 6 partly (the book drops a condition or bends a number: Martin's TDD multiples, Hsee, Knightmare, Winters's "almost all" single reviewer and readability for Java, Sadowski 2015 sample size), Aristotle secondary only. The rest are still [S]; see research/MISSING_SOURCES.md, section programming-books.
- Page anchors: K&P is OCR from a DjVu scan, and its code listings are partly garbled (prose is fine). Fowler 2e is an online-reader export with no printed pages (cited by pdf page). EPUBs are cited by chapter/section plus `.txt` line.
- Convergence counts are by distinct author, taken from the Books and Evidence columns. A "partly covered" verdict rests on `rg` hits, not on a full read of every config file.
- SICP and McConnell rest on quotes another model chose (verified here, but no recall check); their rows add evidence only.
- The Verdict's Sources count is supporting authors only, from a script over CANDIDATES.md's Books and Evidence cells, with dissent judged by hand (C13 Fowler, C40 van Deursen & Seemann, C55 Koskela). Authors who qualify a row but agree with its core are counted.
- No second-agent QA yet (contract layer 3).

## Reproduce

For one book: `bin/prep-read sources/<book>` and read the chunks it prints. Check a digest claim with `rg -n '<quote fragment>' sources/<book>.txt` and the page markers. Re-run the coverage check from the `rg` rows in fetch-log.md against `~/gitClones/dotclaude` at 13b8bb2.

## Deviations and amendments

- 2026-10-07T14:19+03:00 — Logging rule ("log as you go"): `config/rules/engineering-discipline.md` was cited from the Kanat digest on (and CANDIDATES C4) without a config row. It was read in full as a session-loaded global rule. Row added late, at 14:19:40, and marked as late in fetch-log.md. The same applies to `config/rules/single-source-of-truth.md` (cited in the PragProg digest) and `config/rules/failure-evidence.md` (cited in CANDIDATES C15, C22; C26 refers to its evidence contract); rows added at 14:20:30.
- 2026-10-07T14:30+03:00 — Tooling: at the user's request the session scratch scripts (chunker, page viewer, table helpers) were promoted to `bin/prep-read` and `bin/mdtable` (with `bin/test_prep_read.py`; `python3 -m unittest discover bin` 24/24 OK). Same chunk format as before, plus a fix: the empty segment after the last form feed is no longer counted as a page (the phantom-page issue seen with Kanat and GOOS). Earlier books were read from the scratch chunks; reading content is unchanged.
- 2026-10-07T14:40+03:00 — Deliverable (user, mid-Batch 1: "if iwould want like 10 canditates?"): the README leads with a ranked **top-10 shortlist** (rank: convergence, evidence type, effect on agent). CANDIDATES.md keeps every row as the evidence record; rows outside the top 10 are marked not shortlisted, not deleted. PROTOCOL set no cap. If the user asks for a hard cap instead, this entry is superseded.
- 2026-10-07T19:11+03:00 — Shortlist marking: the shortlist lives only in the README Verdict table. Instead of a per-row mark, CANDIDATES.md's header points there (single source), so no column was added and the Decision column stays empty.
- 2026-10-07T19:11+03:00 — Session break: a usage-limit pause happened mid-Winters (after chunk 016), and reading resumed at chunk 017 in a continued session. No chunk was skipped. The fetch-log reading row notes it.
- 2026-10-07T22:21+03:00 — Sources outside the reading plan: at the user's request, 13 papers and 2 saved web pages (Knightmare; a psychsafety.com Project Aristotle summary, HTML only) from `~/Downloads/` (missing sources plus extras) were copied into `sources/` and logged (fetch-log.md "Local inputs: user downloads"; sources/INDEX.md "Papers"). Not a web fetch. Not read yet; [S] → [P] checks wait for the user's go.
- 2026-10-07T22:47+03:00 — Claim checks (user: "verify/explore the pdfs copied"): book claims citing the copied sources were checked against them, with results in `digests/source-checks.md` (single record) and digest [S] markers pointing there. Meyer's DbC chapter was read in full for Q1. `fagan-1976-inspections.pdf` and `mitchell-mckim-2002-ch01.pdf` were not checked (added outside this session; user: ignore that session).
- 2026-10-07T23:00+03:00 — Candidates from source checks (user: "add those two"): C40 one owner per check (Meyer DbC p8–9, p15) added to CANDIDATES.md; Cheng et al. 2025 evidence appended to C35 and C15. Shortlist ranks unchanged (C40 has 2 authors; Cheng adds evidence, not authors to a top-ranked row's count).
- 2026-10-07T23:04+03:00 — Web fetches outside this session: at the user's request, Cursor ran `bin/fetch-url` for missing sources (fetch-log.md rows from 22:26; PROTOCOL says "no web fetches" for Batch 1). Its outputs were reviewed here: Nagappan TDD, Tricorder and Jaspan match the user's downloads (same sha256) and are used; Fagan 1976 was kept as adjacent evidence; Mitchell & McKim Ch 1 was deleted (irrelevant to its claim).
- 2026-10-07T23:12+03:00 — After QA: fixed the K&P digest's citation note, whose fixed "pdf − 11" offset drifts to −5 by pdf p260 (QA observation; cited printed pages were already correct). C9's "two hats; test list" in the Verdict has no page there; the pages are in CANDIDATES C9.
- 2026-10-07T23:28+03:00 — Batch 2 started (user: "go", after the one-line readback). Scope: the 16 Batch 2 books only; Batch 3 waits for the user's approval.
- 2026-10-07T23:28+03:00 — Config drift since Batch 1: dotclaude is still at 13b8bb2, but `git status` now shows an untracked `config/skills/refactoring-pass/` (Batch 1 logged a clean tree). C14 and the Verdict row "fills the `refactoring-pass` skill that `clean-code` already points to but doesn't exist" predate it. Batch 2 coverage checks read it as an uncommitted file (PROTOCOL: copied into sources/ when cited); the C14 wording is left as written until the batch-end re-rank.
- 2026-10-07T23:28+03:00 — Quote checks (method): Batch 2 digests are checked with a normalizing script (job-tmp `quotecheck.py`: whitespace, curly quotes, dashes and line-break hyphens normalized; every one-line quoted fragment searched in the book's .txt) instead of one `rg` per quote. Results and the hand-checked misses are logged per book in fetch-log.md "Searches". Not evidence; the .txt is.
- 2026-10-08T04:22+03:00 — Reading gap (GoF): the EPUB's code listings, class diagrams and tables are JPEG images (431 in the file), so `bin/totext` gives no text for them. The prose was read in full; the images were not (viewing 431 images is out of proportion to what they add). The digest's claims rest on the prose only; it records the gap under Pages read.
- 2026-10-08 — Method change (user: "Yes switch to sub agents per book"): after 6 Batch 2 digests, the remaining books are read by one fresh Opus subagent per book (the reader writes the digest; the main session re-runs the quote check, does a TOC-based recall check, judges candidates against dotclaude and merges). Brief and steps: READER-BRIEF.md. Why: a bake-off on GoF and PoEAA ([bakeoff/RESULTS.md](bakeoff/RESULTS.md)): a blind fresh Opus reader found all 26 GoF guidelines of the inline digest; Sonnet 94–100% and Haiku 87–100%; the user kept Opus. The bake-off digests under `bakeoff/` are test records, not evidence for this run's claims.
- 2026-10-08 — Tooling: the job-tmp quote script became `bin/quotecheck` (adds a cited-page/line check and infers the printed-page offset), and `bin/intake` hardlinks, chunks and logs input rows (`bin/test_quotecheck.py`, `bin/test_intake.py`; `python3 -m unittest discover -s bin` 48/48 OK). On the existing digests: GoF 84 quotes, 10 missing (config text, file names) and 3 moved (one row cite for several quotes); PoEAA 102 quotes, 14 missing (config/INDEX text, own phrases), 1 moved, inferred offset 25 (matches the digest's stated offset). Not yet hand-reviewed line by line.
- 2026-10-08T15:45+03:00 — Batch 2 cut (user: "1, go with your recommendation", answering a size/yield table): Booch OOAD 3e and Abelson & Sussman SICP are skipped (low expected yield: UML/process overlapping Evans, Martin and GoF; Scheme fundamentals with little to turn into agent rules). Meyer OOSC 2e is read in part: Part A and Ch 3 (printed p1–66), Ch 11–12 (Design by Contract, exceptions, p331–438) and Part D (methodology, Ch 19–29, p663–948); Parts B (Ch 4–10), C (Ch 13–18), E–H are not read (Eiffel language mechanisms and advanced topics; the DbC chapter copy was already read for Q1). Because the partial read is still ~1.8 MB, it goes to two sequential readers: the second extends the first's digest. McConnell, Tarlinder, Koskela and Birchall are read in full. The user is asked before each remaining book starts. Why: the weekly usage limit was hit once (book 8), and books 7–9 mostly strengthened existing rows (7 new of ~25 judged).
- 2026-10-08T20:33+03:00 — Batch 2 order and Koskela cut (user: "4" to do the three small books before deciding on McConnell; then "do 1" when asked whether tests were covered enough): McConnell is deferred until after Tarlinder, Koskela and Birchall. Koskela is read in part: Part 2 (Ch 4–6, the test-smell catalog, printed p45–138) and Ch 9 (speeding up tests, p170–201); Ch 1–3 (foundations, test doubles), Ch 7 (testable design), Ch 8 (other JVM languages) and the appendices are not read. Why: after Tarlinder the run already had ~14 test rows, and C64 (test-smell review) was the only one with a single author.
- 2026-10-08T20:55+03:00 — SICP and McConnell from an outside-model extract (user: "go with import both + skip the McConnell reader + close Batch 2"). The user supplied ChatGPT output for both books: candidate outlines and quote tables (`sources/gpt-*.md`, logged in fetch-log). Neither book is read by this run. Every quote was checked against the run's own `.txt` (SICP 28 of 28 at the cited page; McConnell 59 of 59 found, with layout splits and 14 page cites corrected), and only verified quotes went into `digests/abelson-sussman-sicp.md` and `digests/mcconnell-code-complete-2e.md`. The other model chose what to quote, so there is no recall check; these two books add evidence to existing rows but no new rows. A McConnell reader launched just before was stopped before it wrote anything. Batch 2 closes here.
- 2026-10-08T22:00+03:00 — Batch 3 cut, approved before Batch 3 starts (user: "approve cut"; Batch 3 runs in a new session). Text sizes are from `pdftotext` or the EPUB HTML: 12.6 MB in full, about 4.1 MB after the cut. Q4, Q6, Q7 and Q8 all keep a source. Chapter ranges are from memory of the contents; the judge checks them against each book's own contents before its reader starts.
  - **Full (5):** Nygard *Release It!*; Cohn *User Stories Applied*; Cockburn 1999 draft (needs intake from `~/Downloads/Books/Writing Effective Use Cases.pdf`); Forsgren, Humble & Kim *Accelerate*; Jacobson, Spence & Kerr *Use-Case 2.0*.
  - **Part (6):** Kleppmann *DDIA* Ch 7–8, 11–12; Beyer et al. *Site Reliability Engineering*: SLOs, toil, postmortems, overload and cascading failure; Humble & Farley *Continuous Delivery*: deployment pipeline, testing strategy, configuration management; Jacobson et al. *Essence*: the alphas and their states; Bass et al. *SAiP* 4e: quality-attribute scenarios and ATAM / evaluation; Newman *Building Microservices*: integration and resilience.
  - **Skip (5):** Jacobson 1992 (a scan needing OCR of 546 pages; its use-case ideas come through Cockburn and Use-Case 2.0); *The Site Reliability Workbook* (overlaps the SRE book); Hohpe *Architect Elevator*; Gough et al. *Mastering API Architecture* (overlaps Newman); Read *Communication Patterns*.
  - Same rules as Batch 2: one reader at a time, ask the user before each book, re-rank the Verdict (must-have / maybe tables, no cap) after the batch, then stop.
- 2026-10-08 — Verdict format (user, in a grilling session, all recommended options): five tables instead of must-have/maybe: Conflicts, Must new, Must change, Suggested new, Suggested change. Columns `ID | Name | Form/Target | Theme | What + when | Why | Sources (n) | Decision`; Decision values `adopt | test | skip | later`. Sources now counts supporting authors only, so C13 (4→3), C21 (9→7), C26 (8→7 before the merge), C40 (6→5) and C55 (7→6) dropped; C21 and C26 had counted authors named only as "check X" or not in the cells. Folded rows: C2 into C61, C37 into C26, C8 into C7, C31 into C14 (marked in CANDIDATES.md). Must/Suggested assignments unchanged except C53 and C4, which moved to Conflicts. Ranking is re-done after Batch 3; the format stays.

## QA statement
QA by: claude-opus-5-5 (subagent session), 2026-10-07. Checked: 37 [P] claims (all in Verdict + 22 random others) against sources/. Details: qa-claims.md.
Result: 37 ok / 0 wrong / 0 not found. Reproduce section followed: partly (Kanat: prep-read and one claim re-derived; dotclaude coverage rg not re-run), outcome: same verdict.
Scope: the verdict answers the PROTOCOL.md question as asked: partly — interim answer for Batch 1's 17 books only (Batches 2–3 pending), and the top 10 holds skills and rules but no agent-form candidate.
