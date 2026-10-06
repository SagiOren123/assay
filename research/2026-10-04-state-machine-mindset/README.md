# State-machine mindset for the current Claude config (2026-10-04)

Status: done
Reviewed by: sagi, 2026-10-06
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: claude-opus-5-5 (subagent of a Claude Code session), via /research skill (SKILL.md sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878)
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): should the workflows in the current Claude config (task lifecycle, research-run status, skill steps, agent handoffs) be written as explicit states and transitions instead of prose steps? Deliverable: yes/no per part of the config, with the cheapest form that works (status field, transition table, or full spec). Source task: `research/TASKS.md` P2 "State-machine mindset".

Method in one line: enumerated the workflows actually present in dotclaude, `~/.claude` and assay (local reads + `scripts/state-inventory.sh`), then judged each against the primary sources on statecharts, typestate, TLA+ at AWS, FIPA/A2A/MCP protocols, on the ladder fixed in PROTOCOL.md.

## Verdict

**Overall: no to a state-machine *mindset* (rewriting prose steps as states and transitions). Yes to a status field in the few places where state outlives a session or crosses actors; two of those already have one. No part needs a transition table today, and none needs a full spec.** Confidence: **medium**.

| # | Workflow found | State today | Yes/no | Cheapest form that works | Conf. | Basis |
|---|---|---|---|---|---|---|
| 1 | Research-run lifecycle (assay `Status:` line; `protocol → wip → done → amended`, `abandoned`) | Status field, 5 values, in CONTRACT.md; rendered by `bin/run-index`. Measured: 15 `done`, 25 `wip`, 0 values outside the set; both contract runs marked `done` pass `check-run` [P: `scripts/state-inventory.out.txt`] | **Yes, keep** | **Status field** (exists). Add one guard: `check-run` (or `run-index`) rejects a value outside the five. The arrow line in CONTRACT.md already is the transition table; no separate one. | high | Typestate: refuse operations illegal in the current state, checked by a tool, not described [P: Strom & Yemini PDF p. 1]. Today `run-index` accepts any `[a-z]+` and `check-run` checks only that the field is present [P: `bin/run-index` `STATUS` regex; `bin/check-run` `HEADER`] |
| 2 | Agent handoffs: `/research` spawns a background agent; result returns as a free-text report; `/handoff` writes a doc for a next session | Prose. No typed outcome: "done", "partly done", "blocked" and "refused" all arrive as text [P: `skills/research/SKILL.md` steps 1-4; `skills/handoff/SKILL.md`] | **Yes** | **Status field** in the report's first line: `Result: done \| partial \| blocked \| refused` + paths. The `failure` branch already has a format: the failure-evidence rule (Failed / Observed / Unknown / Next) [P: `rules/failure-evidence.md`]. No transition table: the subagent is one-shot. | medium | FIPA Request separates `refuse`, `failure`, `inform-done` [P: SC00026H §1.1, PDF p. 4-5]; A2A separates terminal (completed/failed/canceled/rejected) from interrupted (input-required/auth-required) [P: A2A §4.1.3]. Both use an outcome enum, not prose |
| 3 | Feedback loop (`/retro`, `feedback-mine`, `feedback/LEDGER.md`): candidate → decided (`script`/`rule`/`hook`/`dismiss`) → recurrence ⚠ → escalate one rung | Already explicit, in code: the miner derives "open" (≥3 sessions, no ledger row) and "recurred" from the transcripts plus an append-only ledger, last row wins [P: `feedback-mine` l. 183-226; LEDGER.md header]. 0 ledger rows so far [P: inventory] | **No change** | **None** beyond what exists. State is derived from logs, so it cannot drift from a hand-set field. | high | Lamport: a behavior is a sequence of states [P: Specifying Systems PDF p. 33]; here the sequence is the ledger and the state is computed from it (inference) |
| 4 | Skill steps (29 `SKILL.md`; e.g. `research` 4 steps, `retro` 6, `decision-review` steps) | Numbered prose. 4 of 29 skills already end steps with "Done when …" exit criteria [P: inventory] | **No** | **None** as a state machine. Where a step's finish is unclear, a one-line "Done when" exit criterion (already the house pattern in 4 skills) is the cheaper form. | medium | Skills are *transformational* (input → artifact), the case Harel says an input/output description suffices for; statecharts target *reactive*, event-driven systems [P: Harel PDF p. 1-2]. A Pragmatic FSM is "a specification of how to handle events" [P: Pragmatic Programmer PDF p. 240]; skill steps handle no events beyond user answers |
| 5 | Ticket lifecycle in vendored `to-tickets` / `wayfinder` (open, claimed by assignee, blocked-by edges, closed, out-of-scope; concurrent sessions) | Prose plus the tracker's own fields; "expect other sessions to be editing the tracker concurrently" [P: `skills/wayfinder/SKILL.md`] | **No, for now** | **None** while unused: 0 calls of either skill in the 18 logged skill calls since 2026-09-29 [P: inventory]; the skills are upstream copies (mattpocock @ d81f3a1) [P: `config/index.md`]. If adopted for parallel sessions: a 4-row **transition table** plus a re-read of the assignee after claiming (check-then-act race, inference). Not a full spec: the tracker serializes writes [U]. | low | This is the only workflow with several concurrent actors, the case where TLA+ found bugs at AWS [P: Newcombe et al. PDF p. 1, 3]; usage is too low to pay for it |
| 6 | Task queue (`research/TASKS.md`: `- [ ]` / `- [x]`, sections P1/P2/P3/Done) | Checkbox (2 states) × section. Measured: 13 open, 8 done, 0 open items under Done, 0 done items above it [P: inventory] | **No** | **None.** The checkbox is the status field; one human moves it. | high | Two independent dimensions of 2 and 4 values: far below the "exponential blow-up" that motivates statecharts [P: Harel PDF p. 2-3, 13] |
| 7 | Contract trial (`CONTRACT.md` `Status: trial` → review after 3 runs → adopted / revised / dropped) | Status line + prose trial-review section; run count kept by hand in TASKS.md [P: CONTRACT.md; TASKS.md P1 item] | **No change** | **Status field** (exists). | high | Single actor, one transition, once |
| 8 | Hooks (SessionStart `feedback-surface.sh`, PostToolUse[Skill] `skill-telemetry.sh`, UserPromptSubmit `codegraph prompt-hook`) and rules (`rules/*.md`) | Stateless event handlers; rules are standing constraints, not workflows. The event lifecycle belongs to Claude Code [P: hook files; settings `hooks` keys] | **No** | **None.** | high | Nothing to transition: the harness owns the states |

Why medium overall: the [P] sources are strong on *what each formalism is for* (Harel: reactive, concurrent behavior; AWS: concurrent fault-tolerant designs; typestate: tool-checked guards; FIPA/A2A: typed outcomes). Mapping them onto this config is inference, and there is no trial showing that a handoff `Result:` line or an enum check changes behavior. Assumption: the config stays single-user with mostly sequential sessions; if parallel agents on shared state become common (row 5), the verdict for that row changes first.

What would change it: (a) a parallel-session workflow starts being used on shared state → row 5 to a transition table, and a TLA+/PlusCal sketch only if a lost-claim or double-work bug is actually observed; (b) a run is found with an invalid or skipped status (e.g. `done` without a passing lint) → row 1's guard becomes urgent; (c) handoff reports keep being misread as success → row 2 confirmed (it can be tested: see Lessons).

## Recommendation (inference): proposed, not installed

1. `bin/check-run`: fail if `Status:` is not one of `protocol|wip|done|amended|abandoned`. About 3 lines. Optionally the same check in `bin/run-index`. (Row 1.)
2. Handoff outcome line: in the `research` skill's step list (and in any subagent prompt that expects a report), require the report to start with `Result: done | partial | blocked | refused`, followed by the files written; a non-`done` result uses the failure-evidence format. One line in the skill, not a new rule file: the outcome belongs to the handoff, and the failure format already has its home in `rules/failure-evidence.md` (single source of truth). (Row 2.)
3. Nothing else. Do not convert skill steps to state diagrams; where a step's end is fuzzy, add "Done when …" as `decision-review` does. (Row 4.)

## Method (as run)

- PROTOCOL.md written first (16:34:45). 19 fetch attempts with `bin/fetch-url`, 2 WebSearch queries; failures and fallbacks in [`fetch-log.md`](fetch-log.md). 10 files saved, indexed in [`sources/INDEX.md`](sources/INDEX.md); the typestate scan needed `bin/totext --ocr`.
- Local inputs (read-only, hashed in fetch-log.md): dotclaude `config/index.md`, `rules/*.md`, the `research`, `retro`, `to-tickets`, `wayfinder`, `implement`, `handoff`, `decision-review` skills, `retro/scripts/feedback-mine`, both hooks, `feedback/LEDGER.md`, `~/.claude/settings.json` (`hooks` keys and command names only); assay `CONTRACT.md`, `TASKS.md`, `RUNS.md`, `bin/check-run`, `bin/run-index`. An `rg` sweep of all skills and rules for state words (status/state/blocked/open/done/transition) found the workflows in the table; nothing else in the config holds state across steps or sessions.
- Measurement: `scripts/state-inventory.sh` (counts only), output `scripts/state-inventory.out.txt`.
- **Selection:** kept Harel 1987, Strom & Yemini 1986, Lamport's book, the AWS report, FIPA SC00026H, MCP lifecycle, A2A v1.0 (from the sibling run's copy) and the Pragmatic Programmer's FSM section. XState and LangGraph docs were fetched as gap fillers; they show that current agent tooling does model workflows as explicit graphs *in code* [P: `graph-api.html`], which none of the config's workflows are, so they were used for context only. Not used: Z.100 content (only landing pages reachable; SDL facts come from Harel [P] and the telecom-reliability run [S]); Booch and Head First (not needed once the Pragmatic Programmer covered the practical FSM point).

## Evidence

**When explicit states pay off (from the sources):**
- Statecharts were built for *reactive* systems, "event-driven, continuously having to react to external and internal stimuli", in contrast with *transformational* systems where "an input/output relation is usually sufficient" [P: Harel PDF p. 1-2 (journal pp. 231-232)]. They add depth, orthogonality and broadcast to flat diagrams to escape the "exponentially growing multitude of states" [P: Harel PDF p. 2-3, 13].
- SDL is communicating state machines with "one-level concurrency" and no hierarchy, so "even relatively simple protocols have quite complex-looking SDL descriptions" [P: Harel PDF p. 37]. SDL is still an in-force ITU-T standard, Z.100 (06/21) "Overview of SDL-2010" [P: `T-REC-Z.100.html`]. Telecom specified behavior as communicating EFSMs, while MCP today has "a prose lifecycle with MUST/SHOULD but no normative state" machine [S: telecom-reliability README].
- Typestate: the state of an object "determines the subset of these operations which is permitted in a particular context", and a compiler rejects "syntactically legal but semantically undefined execution sequences" [P: Strom & Yemini PDF p. 1]. The value is in the *check*, not in the description.
- TLA+ at AWS: used since 2011 on complex distributed systems, 10 large systems, learnable in "2 to 3 weeks"; prose design documents "are often ambiguous, or omit critical aspects such as partial failure" [P: Newcombe et al. PDF pp. 1-3]. One bug's shortest trace was 35 steps [P: PDF p. 7]. The authors list what it is not good for: emergent performance degradation [P: PDF p. 5]. "A specification is a written description of what a system is supposed to do. Specifying a system helps us understand it." [P: Lamport, *Specifying Systems*, PDF p. 19 (book p. 1)].
- Agent protocols: FIPA Request lets the participant `refuse`, or `agree` and then report `failure`, `inform-done` or `inform-result`, with `not-understood` and `cancel` possible at any point [P: SC00026H §1.1, PDF p. 4-5]; it leaves "asynchrony, abnormal or unexpected IP termination, nested IPs" out [P: PDF p. 6]. A2A defines task states as an enum split into terminal and interrupted classes, and guards operations on it (messages to terminal tasks fail with `UnsupportedOperationError`) [P: A2A v1.0 §4.1.3, .txt l. 621, 1300-1317]. MCP's lifecycle is three phases with MUST/SHOULD guards in prose [P: `lifecycle.html`]. Pattern across all three: a small outcome/phase enum plus guarded operations; none of them needs more for the request-level handoff.
- In practice: an FSM is often "just a couple of lines of code", written as a transition table indexed by the current state [P: Pragmatic Programmer PDF pp. 240, 242-243].

**What the config holds (local, measured):** see the State-today column above and `scripts/state-inventory.out.txt`. The gaps found: `bin/run-index` accepts any lowercase word as a status and `bin/check-run` does not check the value [P: script source]; research handoffs have no outcome field [P: research SKILL.md]; `config/index.md` lists a `github-top-starred-repos-scan` skill that is not in `config/skills/` [P: `ls`; unrelated to the question, noted only].

## Lessons (inference)

1. **Put state where it outlives a session or crosses actors; leave sequential procedures as prose.** Basis: Harel's reactive/transformational split [P]; every workflow here that crosses sessions (runs, tasks, ledger) already has a field or a derived state [P: inventory].
2. **A state field is worth what checks it.** Basis: typestate [P]; A2A's guarded operations [P]. The cheap upgrade for run status is a validator, not a diagram.
3. **Derived state beats a hand-set field when a log exists.** Basis: the retro loop computes open/recurred from transcripts + ledger and cannot drift; the hand-set `Status:` line can (it has no validator). [P: feedback-mine; run-index]
4. **The handoff gap is the outcome, not the steps.** Basis: FIPA and A2A both type the outcome (refuse / fail / done / input-required) [P]; our reports are free text. Testable cheaply: give 5 subagents tasks with a planted blocker, with and without the `Result:` line, and count how often the parent reports the work as done.
5. **Reserve full specs for concurrent shared state with real bugs.** Basis: AWS used TLA+ on concurrent, fault-tolerant systems and found bugs that had "passed unnoticed through multiple design reviews and code reviews" [P: PDF p. 9]. Nothing in this config has that shape in active use [P: inventory row 5].

## Unverified / caveats

- [U] Whether an issue tracker (GitHub/Linear) serializes concurrent assignment so that two `wayfinder` sessions cannot both claim a ticket; the row-5 race is inferred, not observed.
- [U] The harness's own subagent states (running / completed / failed) and its message-to-a-running-agent mechanism are not documented in any source saved here; row 2 assumes the subagent is one-shot.
- [U] `book-02-08-08.pdf` edition date (filename vs PDF metadata 2020-03-20); cited passages are from ch. 1-2, stable across printings [U].
- The AWS source is the 2014 tech-report version on Lamport's site, not the CACM 2015 text named in the prompt; claims are cited to the report.
- Harel's paper was obtained from a course mirror via the Wayback Machine (Weizmann and ScienceDirect blocked); FIPA SC00026H from a course mirror (fipa.org 403/timeouts). Both are scans of the published documents; title pages match.
- ITU-T Z.100 content not read (landing pages only). SDL statements rest on Harel [P] and the telecom-reliability run [S].
- Skill-usage counts cover only 18 logged calls since 2026-09-29, so "unused" for `wayfinder`/`to-tickets` is weak evidence.
- Fetch-log rows 1, 3, 5 had their error text reworded right after the fetch (noted in the log); the times are original.

## Reproduce

1. Read `research/CONTRACT.md` and this run's PROTOCOL.md. Any capable model; this run: claude-opus-5-5, default effort, as a subagent.
2. Fetch the URLs marked "saved" in `fetch-log.md` with `bin/fetch-url -o <run>/sources <URL>`; `bin/totext <run>/sources/*` (`--ocr` for `tse12-typestate.pdf`). Read A2A from `research/2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/a2a-spec-v1.0.txt` §4.1.3.
3. From the assay root, run `research/2026-10-04-state-machine-mindset/scripts/state-inventory.sh` and compare with `scripts/state-inventory.out.txt` (counts will move as runs and tasks change).
4. Enumerate workflows with `rg -n -i -w 'status|state|blocked|open|done|transition' ~/gitClones/dotclaude/config/skills/*/SKILL.md ~/gitClones/dotclaude/config/rules` and by reading the files listed in Method.
5. Same result means: (a) overall no to rewriting procedures as state machines; (b) status fields at research-run status (exists) and handoff outcome (missing); (c) no transition table or full spec needed now; (d) the ticket workflow is the only candidate for more, conditional on use. Row wording and counts may differ.

## Contract overhead (for the v0.1 trial review)

Run wall clock 16:34:14 → 16:44 (+03:00), about 10 min of tool time; thinking between calls not separable. Contract-specific work, estimated: PROTOCOL.md ~1 min (one command, timestamp stamped by `date`), fetch-log.md ~3 min (log rows written by the fetch loop itself; extra time went to rewording uninformative error text and hashing local inputs), sources/INDEX.md ~2 min, check-run <0.1 min: about 6 min, roughly 60% of the run by this estimate (the estimate is rough; fetching and logging were one loop). `bin/check-run` passed on the first try (exit 0, 16:43:56); it caught no gap. Gaps it could not catch: it does not validate the `Status:` value (this run's row 1 finding), nor that a log time was typed by hand (one approximate time, "~16:41", was replaced by a note before the lint).

## Deviations

- Planned Harel at weizmann.ac.il, TLA+ home page, FIPA at fipa.org: all blocked. Done: Harel from a course mirror's Wayback copy, Lamport's *Specifying Systems* PDF instead of the home page, FIPA from a course mirror (fetch-log rows 1-18).
- Planned the CACM 2015 AWS article; got the 2014 tech-report version (same authors, longer).
- Planned Booch / Head First as book sources; not read (not needed).
- Type set to `mixed` because of `scripts/state-inventory.sh`.

## Amendments

- **2026-10-06, `scripts/state-inventory.sh` status set updated.** The contract changed its Status values during the trial (`review` added, `amended` dropped; CONTRACT.md "Status values"). The script still allowed the old set, so a rerun reported every `review` run (41 on 2026-10-06) as outside the set. Found by the reproduce agent. `scripts/state-inventory.out.txt` is the 2026-10-04 snapshot and is left as it was; the verdict is unchanged.

## Relation to earlier runs

- **Extends** `hidden-gems/2026-10-03-agent-communication`, which found that A2A/MCP "kept the envelope and the protocol state machine" [S]: applied here to this config's handoffs, the missing piece is the outcome enum.
- **Agrees with** `hidden-gems/2026-10-03-formal-methods-revival` ("TLA+ (or P) for concurrent/distributed designs") [S]: no such design is in active use in this config, so no full spec.
- **Narrows** `hidden-gems/2026-10-03-telecom-reliability`, which recommended a normative EFSM for MCP [S]: that is a protocol-designer's job; for a single-user config the cheaper rung (status field + guard) suffices.
- **Builds on** `2026-10-04-mistake-log` (the retro loop, row 3) and `2026-10-04-research-scheme` (the run Status values, row 1) [S].

## QA statement
QA by: claude-opus-5-5 (QA subagent of a Claude Code session), 2026-10-06. Checked: 26 [P] claims (all 21 in Verdict + random 5 others) against sources/.
Result: 26 ok / 0 wrong / 0 not found. Reproduce section followed: no (separate reproduce agent).

- No wrong or not-found claims.
- Random 5 picked with `shuf -i 1-28 -n 5` over the 28 [P] tags outside the Verdict: README l. 64 (feedback-mine; run-index), l. 54 (AWS PDF p. 5), l. 54 (AWS PDF p. 7), l. 62 (Harel [P]), l. 66 (inventory row 5).
- Local files changed since the run (`bin/check-run`, `bin/run-index`, `research/CONTRACT.md`, `research/TASKS.md`, dotclaude `config/index.md`, `rules/failure-evidence.md`, `feedback/LEDGER.md`). Checked against the run-time versions where the fetch-log sha256 matched a git blob (assay HEAD a9d45b6; dotclaude bb43a94, 42bf639). Run-time `config/index.md` (3d1f7ca8…) is in no commit; the claim (upstream mattpocock @ d81f3a1) holds in both 42bf639 and the current file.
- Inventory claims checked against `scripts/state-inventory.out.txt`, not re-run.
