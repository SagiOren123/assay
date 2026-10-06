# QA: 2026-10-04-state-machine-mindset

QA by: Cursor (Grok 4.7), 2026-10-04 20:44 IDT
Checked: 32 [P] citations on README lines 21, 22, 23, 24, 25, 26, 27, 28, 30, 51, 52, 53, 61, 63

| ID | Claim (short, ≤ 15 words) | Cited source | Verdict | Quote from source (verbatim) | Location |
|---|---|---|---|---|---|
| 21.1 | 15 done, 25 wip, 0 outside; both contract runs pass | `scripts/state-inventory.out.txt` | ok | "values outside the CONTRACT set: 0" | scripts/state-inventory.out.txt:4 (15 done at :2, 25 wip at :3; check-run-exit=0 at :6) |
| 21.2 | Typestate: a tool refuses illegal operations, not a description | Strom & Yemini PDF p. 1 | overstated | "detecting at compile-time syntactically legal but" | sources/tse12-typestate.txt:13 |
| 21.3 | run-index accepts any [a-z]+; check-run checks presence only | `bin/run-index`, `bin/check-run` | ok | "([a-z]+)" | bin/run-index:15 |
| 22.1 | Research and handoff reports have no typed outcome | research and handoff SKILL.md | ok | "run its check before reporting done." | dotclaude/config/skills/research/SKILL.md:13 |
| 22.2 | Failure evidence is Failed, Observed, Unknown, Next | `rules/failure-evidence.md` | ok | "**Failed:** what was invoked" | dotclaude/config/rules/failure-evidence.md:7 (Observed :8, Unknown :9, Next :10) |
| 22.3 | FIPA Request separates refuse, failure, and inform-done | SC00026H §1.1, PDF p. 4–5 | ok | "An inform-done if it successfully completes the request and only wishes to indicate that it is done" | sources/FIPA-ips.txt:167 |
| 22.4 | A2A splits terminal states from interrupted states | A2A v1.0 §4.1.3 | ok | "This is an interrupted state." | ../2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/a2a-spec-v1.0.txt:1313 |
| 23.1 | Miner: open at ≥3 sessions, recurred, last ledger row wins | feedback-mine ll. 183–226; LEDGER header | overstated | "the last row for a key wins" | dotclaude/config/skills/retro/scripts/feedback-mine:184 |
| 23.2 | Ledger has 0 decision rows | inventory | ok | "Feedback ledger rows (decisions)" | scripts/state-inventory.out.txt:15 (the next line is 0) |
| 23.3 | A behavior is a sequence of states | Specifying Systems PDF p. 33 | ok | "we define a behavior to be a" | sources/book-02-08-08.txt:869 |
| 24.1 | 4 of 29 skills end steps with "Done when" | inventory | ok | "skills total: 29" | scripts/state-inventory.out.txt:36 |
| 24.2 | Skills are transformational; statecharts target reactive systems | Harel PDF p. 1–2 | ok | "an input/output relation" | sources/statecharts.txt:69 (continues :70 "is usually sufficient.") |
| 24.3 | An FSM is a specification of how to handle events | Pragmatic Programmer PDF p. 240 | not checkable | — | programming_books/The Pragmatic Programmer … 20th Anniversary Edition ….pdf (no .txt extract) |
| 25.1 | Wayfinder expects other sessions to edit the tracker concurrently | wayfinder SKILL.md | ok | "expect other sessions to be editing the tracker concurrently." | dotclaude/config/skills/wayfinder/SKILL.md:128 |
| 25.2 | 0 calls of either skill in 18 logged calls since 2026-09-29 | inventory | overstated | "rows: 18" | scripts/state-inventory.out.txt:29 |
| 25.3 | to-tickets and wayfinder are mattpocock copies at d81f3a1 | `config/index.md` | ok | "@ d81f3a1" | dotclaude/config/index.md:36 (to-tickets is the same token at :35) |
| 25.4 | TLA+ found bugs in AWS concurrent systems | Newcombe et al. PDF p. 1, 3 | ok | "finding subtle bugs that we are sure we would not" | sources/formal-methods-amazon.txt:98 |
| 26.1 | 13 open, 8 done, none misplaced around Done | inventory | ok | "open: 13  done: 8" | scripts/state-inventory.out.txt:11 |
| 26.2 | That is far below Harel's exponential blow-up | Harel PDF p. 2–3, 13 | ok | "exponential blow-up in the number of states" | sources/statecharts.txt:647 |
| 27.1 | Trial status plus a hand-kept run count in TASKS.md | CONTRACT.md; TASKS.md P1 | ok | "Trial review (after 3 runs under v0.1)" | research/CONTRACT.md:102 |
| 28.1 | The event lifecycle belongs to Claude Code | hook files; settings hooks keys | overstated | "SessionStart(startup)" | dotclaude/config/hooks/feedback-surface.sh:2 |
| 30.1 | Sources say what each formalism is for | Harel, Newcombe, Strom, FIPA, A2A | ok | "bugs can hide in complex concurrent fault-tolerant systems." | sources/formal-methods-amazon.txt:34 |
| 51.1 | SDL is one-level concurrency, no hierarchy, complex descriptions | Harel PDF p. 37 | ok | "one-level concurrency" | sources/statecharts.txt:1641 |
| 51.2 | Z.100 (06/21) "Overview of SDL-2010" is in force | `T-REC-Z.100.html` | ok | "Overview of SDL-2010" | sources/T-REC-Z.100.txt:27 |
| 52.1 | Typestate permits a subset of operations and rejects illegal sequences | Strom & Yemini PDF p. 1 | ok | "semantically undefined execution sequences" | sources/tse12-typestate.txt:14 |
| 53.1 | TLA+ at AWS since 2011; 10 systems; 2–3 weeks; prose omits failure | Newcombe PDF pp. 1–3 | ok | "So far we have used TLA+ on 10 large complex real-world systems." | sources/formal-methods-amazon.txt:97 |
| 53.2 | One bug's shortest trace was 35 steps | Newcombe PDF p. 7 | ok | "the shortest error trace exhibiting the bug contained 35 high" | sources/formal-methods-amazon.txt:291 |
| 53.3 | Formal spec is not for emergent performance degradation | Newcombe PDF p. 5 | ok | "What Formal Specification Is Not Good For" | sources/formal-methods-amazon.txt:196 |
| 53.4 | A specification is a written description that helps understanding | Lamport PDF p. 19 | ok | "A specification is a written description of what a system is supposed to do." | sources/book-02-08-08.txt:456 |
| 61.1 | Harel splits reactive systems from transformational ones | Harel | ok | "an input/output relation" | sources/statecharts.txt:69 (continues :70 "is usually sufficient.") |
| 61.2 | Runs, tasks, and the ledger already have state | inventory | ok | "open: 13  done: 8" | scripts/state-inventory.out.txt:11 (runs at :2, ledger 0 at :16) |
| 63.1 | Open/recurred are computed; Status has no validator | feedback-mine; run-index | ok | "([a-z]+)" | bin/run-index:15 |

Totals: ok 27 · overstated 4 · wrong 0 · not found 0 · not checkable 1

Notes: 21.2: p. 1 says compile-time detection and "enforcing typestate invariants" (tse12-typestate.txt:24), not "not described". 21.3 presence check is bin/check-run:43 ("header field missing"). 22.3 also sources/FIPA-ips.txt:151 ("communicates a refuse") and :165 ("A failure if it fails"). 22.4 terminal wording is a2a-spec-v1.0.txt:1307 ("This is a terminal state."). 23.1: ll. 183–226 compare `len(s) >= min_s` and count sessions after the decision date; the literal default 3 is feedback-mine:238, outside the cited range. 24.1 lists four skills above "skills total: 29" (state-inventory.out.txt:32–36). 25.2: the 18 rows do not include wayfinder or to-tickets; the file does not say "since 2026-09-29". 25.3 to-tickets is the same `@ d81f3a1` at config/index.md:35. 27.1 hand count is research/TASKS.md:31 ("Run 1 of 3"). 28.1: settings hooks keys are UserPromptSubmit, PostToolUse, SessionStart; neither those nor the hook scripts say the lifecycle belongs to Claude Code. 51.1 "No workable way of introducing hierarchy" is statecharts.txt:1645; "complex-looking" is :1647. 53.1 also formal-methods-amazon.txt:8 ("Since 2011"), :54 ("often ambiguous"), :102 ("2 to 3 weeks"). 53.3 the second class is :200 ("emergent performance degradation"). 53.4 the next sentence is book-02-08-08.txt:457. 24.3: no text extract beside the Pragmatic Programmer PDF.
