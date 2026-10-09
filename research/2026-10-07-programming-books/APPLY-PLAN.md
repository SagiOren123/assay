# Apply plan: Must-have verdict → dotclaude config

Date: 2026-10-09. Input: README Verdict, Must have (36 rows), plus 12 Maybe rows promoted by the user on 2026-10-09 (marked P in Execution). Decisions stay in the README `Decision` column; this file only orders the work and records the re-check.

**Outcome (filled 2026-10-09 from dotclaude history):** applied in three commits: `8963c69` (install the moved skills), `816c30c` (rules and skills), `948eec6` (full rule-set references). Every Execution row up to 8.1 is done, changed, moved or archived; see the Status column. Open: 8.2 (TASKS.md follow-ups), the Verify-column trials (none run), and the README `Decision` column, which is still empty although the rows were applied.

## Re-check against current config (2026-10-09, before applying; superseded by the Status column)

dotclaude HEAD is still 13b8bb2 (0 commits since the Verdict). Live config is the working tree (`~/.claude/{rules,skills}` symlink into `config/`), which has drifted:

- untracked, **live**: `config/skills/refactoring-pass/` (linked 2026-10-07), `config/skills/legacy-code-changes/` (linked 2026-10-09), both "from agent-rules-books @ 893a88a"; `config/LICENSES/agent-rules-books`; `config/index.md` rows for both (uncommitted).
- `archive/` was not in the Verdict's `rg` scope. It holds installable skills (install = `mv archive/skills/X config/skills/ && ./sync.sh`): `tdd`, `diagnosing-bugs`, `code-review` (mattpocock @ d81f3a1, the same upstream as the vendored `implement`), plus `database-migrations`, `error-handling`, `deployment-patterns` (everything-claude-code). Older own versions of `refactoring-pass` and `legacy-code-changes` sat there; on the 2026-10-09 re-check both are deleted in the working tree (refactoring-pass staged, legacy-code-changes unstaged) and their `archive/index.md` rows removed, all uncommitted. Second re-check (2026-10-09 14:28): `diagnosing-bugs` moved unchanged to `config/skills/` and linked live, its index row moved from `archive/index.md` to `config/index.md`, uncommitted.

Rows whose Config cell no longer holds, or was understated (evidence = `rg` on `config/` and `archive/` in the working tree):

| ID | Verdict said | Now | Evidence |
|---|---|---|---|
| C14 | dangling; draft untracked | exists, live, uncommitted | `config/skills/refactoring-pass/SKILL.md` |
| C7 | dangling; does not exist | exists, live, uncommitted | `config/skills/legacy-code-changes/SKILL.md` |
| C19 | not covered | covered | `legacy-code-changes/SKILL.md` l.14, l.39; `refactoring-pass/SKILL.md` l.40 |
| C20 | partly: `to-tickets` | covered | `refactoring-pass/SKILL.md` l.17 (preparatory refactoring), l.31 |
| C26 | not covered | partly: refactoring only | `refactoring-pass/reference.md` l.88 "Never delete a failing test" |
| C33 | not covered | partly: seams only | `legacy-code-changes/SKILL.md` l.37 (cleanup obligation for temporary seams) |
| C27 | dangling: `implement` l.9 | still dangling, also `ask-matt` l.28, l.65; fix sits in `archive/skills/tdd` | `tdd/SKILL.md` l.32 vertical slices / tracer bullets; no acceptance-test-first step |
| C35 | not covered | partly: §1 + `diagnosing-bugs` (installed, uncommitted) | `engineering-discipline.md` l.20 (2–4 candidate causes); `config/skills/diagnosing-bugs` (loop, 3–5 ranked hypotheses, regression test before fix) |
| C36 | not covered | not covered | `diagnosing-bugs` has no sibling sweep |
| C15 | partly: `verify` | partly, wider | `decision-review` l.51 "tests that would pass even if the code were wrong"; `diagnosing-bugs` l.61 "red-capable"; `tdd` l.36 "red before green" (archived) |
| C28, C64 | partly: `py-testing` (Python only) | partly, not Python only | `decision-review` l.51; `ts-testing/anti-patterns.md` l.3, l.13 |
| C60 | not covered | partly | `decision-review` l.50 "ordering and concurrency, state left half-updated" |
| C9 | partly: §3 covers dead code only | partly, wider | `engineering-discipline.md` l.67 "Every changed line should trace directly to the user's request"; the parked second-change list is still missing |
| C23 | not covered | partly; form conflicts | §4 l.71 covers success criteria for the agent; `to-spec` l.7 "Do NOT interview the user", so a grilling step cannot go in `to-spec` → target `grilling` |

Cited lines checked and still correct: `implement` l.9, `decision-review` l.59, `delegation` l.5, `clean-code/reference.md` l.157, `py-testing` l.37, `to-tickets` l.40. Not re-checked: the 22 other Must rows (no file they cite changed; their `rg` rows are in fetch-log.md).

## Decisions (gates in the table)

Resolved 2026-10-09:
- **D1** committed in `8963c69`.
- **D2** forked `grilling`, `to-spec`, `diagnosing-bugs` and `tdd` (Source `own (from …)` in `config/index.md`); `verify` and `implement` untouched; `ask-matt` archived.
- **D3** applied: `clean-code/reference.md` requires a test seen red and points to `testing`; `contract-first` owns the error policy (`948eec6`).
- **D4** new own `testing` skill, plus `tdd` installed (later forked for the doubles section).
- **D5** adopted, narrowed: one owner per condition, integration points still guard their own calls.

Original gates:

- **D1** Commit the moved skills together with the archive deletions (`refactoring-pass` deletion is staged, `legacy-code-changes` and `diagnosing-bugs` are not).
- **D2** Third-party targets: `to-spec`, `grilling`, `verify`, `implement`, `tdd`, `diagnosing-bugs` are mattpocock / oh-my-claudecode copies; editing one forks it. Recommendation: fork only where the table says so, and mark each fork in `config/index.md` Source.
- **D3** TDD stance: `clean-code/reference.md` l.158 forbids "red-green-refactor theater"; C15 and C27 need the reconciling line in step 2.1 first.
- **D4** Testing home: a new own `testing` skill (recommended; nothing forked, nothing always-loaded) or the installed `tdd` (forks it).
- **D5** C40 one owner per check: van Deursen & Seemann and Nygard dissent; adopt, narrow, or skip.

## Execution

One row per change. A row runs only if every ID in it has Decision `adopt` or `test` in the README Verdict (or, for rows marked P, on the user's promotion of 2026-10-09). **P** = promoted from Maybe with the 3-author rule waived; the README tables are unchanged. Content is a draft; the wording is settled at write time with `/writing-for-agents`. Gap check for P rows: keyword `rg` over `config/`, no hit stating the rule; not a full read.

| # | File (dotclaude `config/`) | Action | IDs | Content (draft) | Gate | Verify | Status (2026-10-09) |
|---|---|---|---|---|---|---|---|
| 0.1 | `skills/{refactoring-pass,legacy-code-changes,diagnosing-bugs}/`, `archive/skills/` same names, both `index.md` | commit (already moved) | C14, C7, C19, C20, C35 (part) | none | D1 | `git status` clean for these paths; three skills listed in a new session | done `8963c69` |
| 0.2 | `skills/tdd/` ← `archive/skills/tdd/`; both `index.md` | move, `./sync.sh`, commit | C27 (part), C21 (part), C15 (part) | none | D1 | `/tdd` in `implement` l.9 and `ask-matt` l.28, l.65 resolves | done `816c30c`; `tdd` later forked (`948eec6`, mocking.md); `ask-matt` archived in `816c30c`, so its `/tdd` refs are moot |
| 1.1 | `rules/engineering-discipline.md` §1 | add line | C17 | If you can't name or describe a thing in a few words, stop: the design is not clear yet. | — | `wc -l` ≤ ~110 after 1.1–1.14 | done `816c30c` (§1 l.24, "settle the design, or ask") |
| 1.2 | same, §1 | add line | C34 | Triage decisions by reversibility: care and asking go to one-way doors (data, public API, deletes); move fast on the rest. | — | same | done `816c30c`, merged into the §1 stop-and-ask line (l.16–19) |
| 1.3 | same, §1 | add line | C49 (P) | Ask me only when a change would alter the agreed design (spec, ADR, interface); decide the rest and note it. | — | same | done `816c30c`, merged into the same line as 1.2 |
| 1.4 | same, §1 | add line | C70 (P) | Before bulk or unsafe actions, cap the batch, dry-run first, and stop on the first unexpected result. | — | same | done `816c30c` (§1 l.26) |
| 1.5 | same, §2 | add line | C48 | Before adding a pattern, layer or component, name the force it resolves here; no force, no pattern. | — | same | done `816c30c` (§2 l.37, "real repetition or a stated need") |
| 1.6 | same, §2 | add line | C62 (P) | A function either answers or changes state, not both; the same for agent steps: a check never mutates. | — | same | changed `816c30c`: §2 l.40 keeps only the agent half ("your checks are read-only"); function-level CQS went to the `decision-review` design lens and `contract-first` reference |
| 1.7 | same, §3 | add line | C9 | One goal per change; a second change you notice goes on a list, not into this diff. | — | same | done `816c30c` (§3 l.70) |
| 1.8 | same, §3 | add line | C33 | Every shim, flag or workaround carries its removal condition in a comment. | — | same | done `816c30c` (§3 l.71) |
| 1.9 | same, §3 | add line | C79 (P) | Collect all review comments, settle conflicts between them, then apply them in one pass. | — | same | moved `816c30c`: `decision-review/SKILL.md` l.118, not §3 |
| 1.10 | same, §4 | add line | C16 | On a surprise, return to the last green state and redo the step smaller; when unsure, stop and ask. | — | same | done `816c30c` (§4 l.98) |
| 1.11 | same, §4 | add line | C29 | A fixed escaped bug ends with a guard that would have caught it (test, type or check) and one line on why it escaped. | — | same | done `816c30c` (§4 l.101) |
| 1.12 | same, §5 | add line | C32 | Put each invariant in the strongest home it fits: impossible, then type, then test, then comment, then manual check. | — | same | done `816c30c` (§5 l.111) |
| 1.13 | same, §5 | add line | C40 | One owner per check: validate once at the boundary; inner code trusts it. | D5 | same | done `816c30c`, narrowed (§5 l.106–109: caller precondition or callee check; integration points guard their own calls) |
| 1.14 | same, §5 | add line | C82 (P) | Change environments (config, servers, CI, dependencies) only through files in version control, never by hand. | — | same | done `816c30c`, reworded to "tracked files" (§5 l.113). File is 114 lines, over the ~110 target |
| 2.1 | `skills/clean-code/reference.md` l.158 | edit line | (D3) | A test must be seen to fail; use the full red-green loop only where it drives the design. | D3 | no contradiction with 2.2 (`rg -n -e theater -e 'seen to fail'`) | done `816c30c`; `948eec6` makes `contract-first` own the error policy |
| 2.2 | `skills/testing/` (new) or `skills/tdd/` | add rule | C15 | A test proves nothing until it has been seen to fail: run it red first, or break the code on purpose. | D3, D4 | with/without trial on one agent task | done `816c30c` in new `testing` skill; detail in `testing/reference.md` (`948eec6`) |
| 2.3 | same | add rule | C26 | Never weaken, skip or delete a failing test to get green; fix the code or ask. | D4 | same | done `816c30c` (`testing`) |
| 2.4 | same | add rule | C24 | Test pain (heavy setup, many mocks) is a design question; don't mock around it. | D4 | same | done `816c30c` (`testing`) |
| 2.5 | same | add rule | C28 | Assert the concrete expected value; no vacuous asserts (`toBeTruthy`, "does not throw") when a value exists. | D4 | same | done `816c30c` (`testing`) |
| 2.6 | same | add rule | C55 | Test behaviour through a stable seam, not the class structure; Humble Object for UI and I/O. | D4 | same | done `816c30c` (`testing`, Humble Object) |
| 2.7 | same | add review list | C64 | Test-smell review of agent-written tests: too many doubles, tests that depend on each other, tests that pass on broken code. | D4 | same | done `816c30c`; smell catalog in `testing/reference.md` (`948eec6`); doubles moved to `tdd/mocking.md` (`948eec6`) |
| 2.8 | same | add step | C63 | Build the test list from the spec: partitions, boundaries, one case per failure path. | D4 | same | done `816c30c` (`testing`) |
| 2.9 | same | add step | C21 | Property test from the contract; pin the shrunk failing case as a fixed test. | D4 | same | done `816c30c` (`testing`) |
| 2.10 | same | add step | C27 | Start with an acceptance test through the real entry point, then units. | D3, D4 | same | done `816c30c` (`testing`) |
| 2.11 | `index.md` | add row | — | `testing` skill row (source `own`), if D4 picks a new skill | D4 | row present | done `816c30c` |
| 3.1 | `skills/decision-review/SKILL.md` §4 | add lens `design` | C1, C62 (P) | Fixed red-flag list from Ousterhout pdf p186–187 (check the names against the book) plus Fowler smells and the anemic-model test; flag functions that both answer and change state; each finding names the flag and the line. | — | run on one real diff, compare with the current output | done `816c30c`; full rules in `decision-review/reference.md` (`948eec6`), plus PragProg and PoEAA flags |
| 3.2 | same | add lens `integration` | C69 | For every I/O call: timeout, retry with backoff, breaker, bounded result, behaviour when the dependency is slow or down. | — | same | done `816c30c`; detail in reference (`948eec6`) |
| 3.3 | same, l.50 | extend `correctness` lens | C60 | Add lifetimes, races, clock assumptions, fencing of stale writers. | — | same | done `816c30c` |
| 3.4 | same | add step | C74 | Acceptance checks come from a fresh-context agent that did not see the implementation. | — | same | done `816c30c` |
| 4.1 | `skills/diagnosing-bugs/SKILL.md` Phase 5 | add step (fork) | C36 | After the fix, search for the same bug pattern elsewhere and fix the class. | D2 | one replayed bug | done `816c30c`; `diagnosing-bugs/reference.md` added (`948eec6`) |
| 5.1 | `skills/grilling/SKILL.md` | add question (fork) | C23 | "How will we know it is done?" before any work. | D2 | one grilling session | done `816c30c` |
| 5.2 | `skills/to-spec/SKILL.md` | add section (fork) | C75 | End user, and who speaks for them. | D2 | one spec drafted before/after | done `816c30c` |
| 5.3 | same | add sections (fork) | C77, C56 (P) | Stakeholders; success and failure exits; failure (extension) list; behaviour nobody stated; policy questions go to the user. | D2 | same | done `816c30c` |
| 5.4 | same | add step (fork) | C73 | Ambiguity lint: settle each vague word ("fast", "robust", "etc.") before work. | D2 | same | done `816c30c`; Open Questions now gate the ready label |
| 5.5 | same | add step (fork) | C89 | Each quality word becomes a measurable scenario the user signs and a test checks. | D2 | same | done `816c30c`; six-part scenario in the template (`948eec6`); `to-spec/reference.md` (`948eec6`) |
| 6.1 | `skills/contract-first/` (new) + `index.md` | new skill | C61 | Inputs, outputs, invariants, errors before code; a hard-to-write contract comment is a stop signal. | — | trial on one change | done `816c30c`; reference `948eec6` |
| 6.2 | `skills/rollout-plan/` (new) + `index.md` | new skill | C71 | Expand, migrate, contract for data and deploy changes, with old and new code running side by side and a rollback path. Read `archive/skills/database-migrations` first. | — | trial on one migration | archived: written to `archive/skills/rollout-plan/` (`816c30c`), reference added there (`948eec6`); not installed |
| 6.3 | `rules/delegation.md` | add line | C58 | Long tasks report progress as working slices, with a cut at halfway; a finished batch is not a met goal. | — | `/writing-for-agents` review | done `816c30c` |
| 6.4 | same, Brief line l.5 | edit line | C78 (P), C87 (P) | Brief detail grows with the reader's distance from the context; pass the budget and the stakes down. | — | same | done `816c30c` |
| 7.1 | `skills/measure-design/` (new) + `index.md` | new skill | C83 (P) | Baseline, with/without arms, the metric, and what counts as a win, fixed before a trial or research claim. | — | used on the next skill trial | done `816c30c`; reference `948eec6` |
| 7.2 | `agents/onboarding-audit.md` (new) + `index.md` | new agent | C68 (P) | Fresh-context agent with no knowledge of the repo tries to build, test and run it from the docs and reports each blocker. | — | run on one inherited repo | done `816c30c` |
| 7.3 | `skills/legacy-code-changes/SKILL.md` | add step | C67 (P) | Before keeping or removing legacy behaviour, collect evidence of who relies on it (callers, logs, data, users). | — | one legacy change | done `816c30c` |
| 7.4 | agent workflow (target to decide) | new, `test` only | C85 (P) | Append-only action log for long agent tasks; resume and audit from it. | `test` | one long task with/without | archived as trial skill `archive/skills/action-log/` (`816c30c`); not installed |
| 8.1 | dotclaude | commit per step group; `./sync.sh` | all | — | — | new session lists every new skill; `/contract-review` not needed (not assay) | done: `8963c69`, `816c30c`, `948eec6`; tree clean. `./sync.sh` and a new-session skill listing not verified here |
| 8.2 | assay `research/TASKS.md` | add follow-ups | adopted IDs | one item per trial row, naming this run | — | `rg -c 'programming-books' research/TASKS.md` grows | not done: `research/TASKS.md` has no programming-books rows |

## Work beyond the table

- **Full rule-set references** (`948eec6`), distilled from the run's digests in rule-list style: `decision-review`, `testing`, `diagnosing-bugs`, `to-spec`, `contract-first`, `measure-design`, `refactoring-pass/tidyings.md`, `clean-code` additions, and `archive/skills/rollout-plan/reference.md`. Each `SKILL.md` points to its reference.
- **Book-backed updates from the agent-rules-books comparison** (PragProg, Code Complete, PoEAA, checked against the digests): the error-handling vs assertion split in `contract-first`; Demeter, temporal coupling, chatty remote calls, transactions across requests, SQL by concatenation, timestamps as lock versions in the `decision-review` lenses.
- **C53 conflict resolved:** `engineering-discipline` rung 2 now reads "for the same concept and the same reason to change" (l.45); the true-duplication test lives in `clean-code` SRP.
- **Not adopted from agent-rules-books:** its files were used only as a recall check; three of its claims are not in the books (service layer by default, "callers are never correct", retryable vs permanent in PragProg).

