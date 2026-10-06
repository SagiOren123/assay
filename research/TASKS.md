# Tasks

The single queue of follow-ups that came out of research runs: things to test, research to do next, and setup work. Each item names the run it came from. Tick the box when it's done and note where the result lives.

Related lists live elsewhere:

- **Documents still to obtain:** [MISSING_SOURCES.md](MISSING_SOURCES.md).
- **Why a claim is unverified:** that note's "Unverified / caveats" section.

Last updated: 2026-10-06.

## How the order was chosen

Items are sorted by priority, highest first. Each is tagged **[setup]**, **[research]** or **[test]**.

- **P1, foundations:** these protect the work or change how every later run and task is done, so do them first.
- **P2, cheap tests on the current config:** one session each, and the results feed straight into CLAUDE.md or the skills.
- **P3, slow or broad:** these need weeks of logging, or are wide research with no task waiting on them.

Four open items need logs of real sessions: the model comparison, the approval-prompt budget, the fan-out sizing and the estimates. The transcript miner built for the mistake log (`feedback-mine` in dotclaude's `retro` skill) already reads `~/.claude/projects/*.jsonl`; extend it with a report mode per item rather than building new logging.

## P1: foundations

- [ ] **[setup] Field test of contract v0.2.** v0.2 (2026-10-06) has not run on a real run yet. Run the next 3 research runs under it (`Contract: v0.2`), and in at least one: a [P] claim about a local repo file (frozen copy or commit + path), result numbers taken from a generated file, and, if it is a trial, the one-line INDEX and the rubric/grading check in PROTOCOL.md. QA each run by a second agent (A4). Reproduce one run blind: the reproducer writes a verdict from Reproduce alone, then reads Same result. Then answer CONTRACT.md "Review questions" as a contract history entry in `2026-10-04-research-scheme/` and set v0.2 to adopted, or revise it (run `/contract-review` on any change). Runs so far under v0.2: 1. `2026-10-06-opus-5-5-config-review` (`check-run` passed first time; has [P] claims about local files cited as commit + path; no QA yet).

## P2: cheap tests on the current config

One session each. For tests, run an A/B on your own tasks, like `2026-10-02-asd-ste100` and `2026-10-03-research-skill-vs-prompt` did, and try the one-line-prompt version first, because the STE100 trial found it matched a full skill.

- [ ] **[test] Precedence line for conflicting instructions in your config.** Question: do the instruction sources in your real config contradict each other, and if so, does one line saying which source wins change which rule the agent follows? Sources: global `~/.claude/CLAUDE.md`, dotclaude `config/rules/*.md`, project `CLAUDE.md` files, skills, and the active output style. From `2026-10-03-hidden-gems/2026-10-03-legal-drafting` (lesson 6: precedence list at the top; lesson 1: RFC 2119 modals) and `2026-10-03-hidden-gems/2026-10-03-expert-systems-lessons` (lesson 1: explicit precedence, not implicit order).
  1. **Inventory first.** List every real conflict: both rules quoted, with file paths. Candidates to check (unverified): the `information-report` rule ("telegraphic", "no closing summary") vs the learning output style (explanations, insight boxes); the `rg`/`fd` preference vs skills whose steps use `grep`/`find`. **If there are no real conflicts, the verdict is "not needed" and the item stops here.** Done 2026-10-04 (`2026-10-03-hidden-gems/INTEGRATION.md` row 2.1): one real conflict, `information-report` vs the enabled `learning-output-style` plugin; the `rg`/`fd` one is not real (skills use "grep"/"find" as verbs). No precedence statement exists anywhere. Suggested: fix that conflict at its source instead of adding a line; open until the user decides. The fix is now tested in the "Settle `information-report` vs the learning style" item below (2026-10-06).
  2. **Only if conflicts exist:** A/B the precedence line on those exact rule texts, with real tasks from your sessions, injected the way Claude Code loads them. Add an RFC 2119 key only if the conflicts are about rule strength (MUST vs SHOULD).
  3. **Deliverable:** add the line to the config or not, its exact wording and where it lives; plus the conflicts found, each fixed at its source or kept with a stated winner.
- [ ] **[research] Review the dotclaude config for Opus 5.5.** Question: now that the main model is Opus 5.5, which rules, skills and CLAUDE.md lines in `~/gitClones/dotclaude/config/` (`CLAUDE.md`, `rules/*.md`, `skills/*/SKILL.md`, `agents/`, `hooks/`) should change, and how? Instructions that made up for weaker models may now be dead weight or may backfire (e.g. heavy-handed MUSTs, step-by-step hand-holding, over-eager tool or subagent prompts).
  - **Sources, in this order:** Anthropic's official docs first (the Opus 5.5 prompting / migration guide, Claude Code docs on memory, skills, subagents and settings); then first-party dev posts (Anthropic engineering blog, Claude Code release notes); then the video the user named, Better Stack, "You're Prompting Opus 5.5 Wrong (Anthropic's Guide to Mastering Opus 5.5)", https://youtu.be/5TNXByrtHc4. The video is [S]: use it to find claims, then trace each one back to the official guide; anything it says that the guide doesn't is [U].
  - **Method:** a run under the contract, ending with a table in the `2026-10-03-hidden-gems/INTEGRATION.md` format: guidance (with source), config line now (file path + quote), suggested change, decision column. Nothing is applied until the user decides.
  - **Reuse:** `2026-10-04-scaffold-fading-py-rules` (whole skill matters, single sections mostly don't; "repeat on each model upgrade"), `2026-10-04-role-persona-prompts` (role lines are inert), the open precedence/conflict item above (`information-report` vs the learning output style). For any change that is not a pure deletion, the cheap check is the scaffold-fading harness re-run on Opus 5.5.
  - From the user's request, 2026-10-05.
  - Run 2026-10-06 in `2026-10-06-opus-5-5-config-review/` (`Status: review`, A4 QA appended: 23 ok / 1 wrong / 1 not found, all amended). Verdict, medium confidence: little to change. Decisions (user, 2026-10-06): adopt S7, S12, applied in dotclaude (uncommitted): `improve-codebase-architecture` l.40 now reads directly unless the scope is wide; `clean-code` title loses "OBEY". Test S1, S2, S3, S6: the four items below. Skip S4, S5, S8–S11. Open until the user sets the run `done`.
- [ ] **[test] Stop/keep-going rule (Opus 5.5 review S1).** Applied in dotclaude 2026-10-06 (uncommitted); count only sessions started after that. Replace `engineering-discipline.md` l.13 "If uncertain, ask." and l.16 "If something is unclear, stop…" with one line: "Make routine calls yourself. Stop and ask only when readings would lead to materially different work, when you can't continue without me, or before anything destructive or outside this repo; otherwise keep going." Keep the readback (l.17–18). Test: run 3 real multi-step sessions with it; then run `~/.claude/skills/retro/scripts/feedback-mine --stops` and compare the Opus 5.5 row with the baseline in `research/baselines/2026-10-06-turn-ends.md` (17 Opus 5.5 sessions, 433 turns: 6 unasked nudges, i.e. a short "go"/"continue" after a stop that asked nothing; 8 announced-but-not-taken next steps; 58 offers). Check destructive actions by reading the 3 transcripts; the script doesn't count them. Adopt if unasked nudges and announcements drop and no destructive action runs unasked. From `2026-10-06-opus-5-5-config-review` row S1.
- [ ] **[test] "What waits on me" first (Opus 5.5 review S2).** Applied in dotclaude 2026-10-06 (uncommitted); count only sessions started after that. Add to `information-report.md` l.5: "If anything waits on me, that comes first." Test: on the next 3 long runs, run `~/.claude/skills/retro/scripts/feedback-mine --stops` and compare `asks_lead / asks` (share of asking replies whose ask is in the first 3 lines) with the baseline in `research/baselines/2026-10-06-turn-ends.md`: Opus 5.5 15 of 135 (11%). From `2026-10-06-opus-5-5-config-review` row S2.
- [ ] **[test] Settle `information-report` vs the learning style (Opus 5.5 review S3; hidden-gems INTEGRATION row 2.1).** Arm (a) started 2026-10-06: the user disabled `learning-output-style` the same day S1 and S2 were applied, so sessions after that date measure all three changes together; `feedback-mine --stops` can't separate them. Arms: (a) `learning-output-style` plugin disabled, `information-report` kept; (b) `outputStyle: "Concise"`, `information-report` cut to what Concise doesn't cover; (c) as now. Run the same 3 real tasks in each; compare reply length, whether the answer leads, and whether you lost explanations you wanted. Pick one and keep reply style in one home. From `2026-10-06-opus-5-5-config-review` row S3.
- [ ] **[test] Reviewer subagent in `decision-review` (Opus 5.5 review S6).** `decision-review` l.59 adds a fresh-context reviewer subagent for diffs over ~200 lines; Anthropic's Opus 5 guide says not to use subagents to check your own work, while its Opus 5.5 playbook fans out reviews. On the next 2 large diffs, run the review with and without the subagent; count real findings each arm adds and the extra tokens/time. Keep it, drop it, or limit it to diffs this session didn't write. From `2026-10-06-opus-5-5-config-review` row S6.
- [ ] **[test] Approval-prompt budget.** Count the permission prompts in a normal session and the share approved without reading; check whether moving checks to hooks and sandboxes cuts them. The existing transcripts may be enough. From `2026-10-03-hidden-gems/2026-10-03-automation-human-factors`.


## P3: slow or broad

- [ ] **[setup] Refine `/contract-review` after real use.** Built 2026-10-06 (`.claude/skills/contract-review/SKILL.md`, 7 checks; the audit runs on the `contract-auditor` agent, Opus at high effort, read-only; apply after go). Run 1 on CONTRACT.md v0.2: 33 findings, 24 wording fixes applied, 9 user decisions; run 2 (after the outside review): 35 findings, 26 applied, 9 decisions. In run 1 one fix broke the lint on a real trial (literal "rubric") and was caught only by step 6, so step 6 stays. After the next 2–3 contract changes, check: which checks produced findings the user rejected (false positives), which drift a later QA or run found that the audit missed, and whether check 4's `rg` copy search still covers every file that restates the contract. Trim checks that never fire; add one only for a miss that happened. From `2026-10-04-research-scheme/` (2026-10-06 contract history entry).
- [ ] **[test] Fan-out sized to the reviewer.** For a week, log open agent PRs, the rate they arrive and your review time. Compute your utilisation ρ and check queueing theory's prediction that waits blow up above ρ ≈ 0.8. Then try launching agents staggered vs all at once, and small vs mixed PRs. From `2026-10-03-hidden-gems/2026-10-03-queueing-littles-law` (rule of thumb: N_max ≈ 0.8 × review rate × agent time per PR).
- [ ] **[test] Estimate agent tasks from logged actuals.** Log time per agent task for two weeks to build a reference class, then compare against gut estimates. From `2026-10-03-hidden-gems/2026-10-03-estimation-project-failure`.
- [ ] **[test] Property-based tests as the agent's default.** For pure functions, compare bugs found by agent-written property tests vs example tests. From `2026-10-03-hidden-gems/2026-10-03-formal-methods-revival`.
- [ ] **[research] Explore** `programming_books/`**.** The folder has 54 local books (PDF and EPUB, about 605 MB) that no run has used yet. Mine them for lessons that are proven and still relevant in the AI era, the same question as `foundational-software` and `proven-legacy-standards`. They would also be primary sources for several items above.
  - **Classic software engineering:**
    - Meyer, *Object-Oriented Software Construction*: design by contract, the primary source for that pattern (see `2026-10-04-widely-used-patterns`).
    - Fowler, *Refactoring*: the rule of three.
    - Beck, *Test-Driven Development by Example*; Freeman & Pryce, *Growing Object-Oriented Software, Guided by Tests*: compare with the property-based tests item.
    - Gamma et al., *Design Patterns*; Fowler, *Patterns of Enterprise Application Architecture*; Evans, *Domain-Driven Design*.
    - Jacobson 1992, use cases; Cockburn, *Writing Effective Use Cases*; Use-Case 2.0; Cohn, *User Stories Applied*: how intent is handed over, which compares with commander's intent and the specs given to agents.
    - Booch; *Code Complete*; *The Pragmatic Programmer*; *Extreme Programming Explained*; *SICP*; *Software Architecture in Practice*.
  - **Data and systems:** Kleppmann, *Designing Data-Intensive Applications*; Newman, *Building Microservices*; *Mastering API Architecture*; *Communication Patterns*.
  - **AI and ML:** *AI Engineering*; *Hands-On Large Language Models*; MLOps and explainable-AI titles. Check them against the existing agent notes.
  - **Out of scope unless asked:** shaders and graphics, IoT, life sciences, 3D point clouds.
  - **Housekeeping:** there are likely duplicates (two *Head First Design Patterns* editions; two *Domain-Driven Design* files) and a few files with odd names.
  Method: one digest per book (key ideas, what agents should adopt, what has aged badly), with page numbers so claims are [P]. Extract with `bin/totext` (`--ocr` for the 2 scanned books, Martin's *Agile Software Development* and Jacobson 1992), and digest in batches like `2026-09-29-arxiv-skills-context`. The books stay local: they are ignored by git, and the digests quote only short passages. Deliverable: a cross-book lessons note plus the digests. Do the books that feed the items above first. From the user's request, 2026-10-04.

- [ ] **[research] Software factories: an old idea or a new paradigm?** Started from the user's ChatGPT chat (https://chatgpt.com/share/6ac3e86d-cfa8-83ed-bdb5-b3843e9bb347, title "Software Factory Definition"). The chat is an input, not a source: its citations aren't in the share, and its specific numbers and dates must each be traced to a primary source or marked [U]. Tuned from the chat's plan:
  - **Question (kept from the chat):** is the "AI software factory" a new engineering paradigm, or software-factory / product-line / DevOps ideas reassembled around autonomous agents? What genuinely changes when the production worker is an agent, and where does the bottleneck move (the chat's claim: to verification and review)?
  - **History:** Bemer and the 1968 NATO conference (McIlroy, mass-produced components); Cusumano on the Japanese factories (MIT DSpace working papers, 1987–89); SEI software product lines; Greenfield & Short, *Software Factories* (OOPSLA 2003, book 2004) and Microsoft's p&p factories. Which properties recur? The chat proposes six (standard inputs, reusable assets, process, automation, verification, feedback): test them, don't assume them.
  - **Current cases, one template each** (inputs, environment, verification, output, autonomy, human role, bottleneck, measured results as company claims): Stripe Minions (stripe.dev blog, Feb 2026, parts 1–2), Spotify Honk (engineering.atspotify.com, from Nov 2025), StrongDM's software factory (strongdm.com blog; scenarios as holdout tests, "digital twin" service clones). The chat's "Microsoft Research AI Software Factory for Data Systems (2026)" was not found in one search on 2026-10-05; check it before using it.
  - **Map onto the config** (inference): which factory properties dotclaude + assay already have (skills, rules, hooks, `/retro` feedback loop, contract + `bin/check-run`), what is missing, and the smallest next step, in the `INTEGRATION.md` table format.
  - **Cut from the chat's plan, each a later task only if the verdict supports it:** the prototype (`factory run` CLI on a worktree + checks), experiments A–E (agent vs factory, verification on/off, skills compounding, background vs interactive, independent verifier), and the tool survey. Also cut: the 0–6 autonomy ladder and the "factory efficiency" formula (no source).
  - **Reuse:** `2026-07-06-agent-orchestration`; hidden-gems `automation-human-factors`, `queueing-littles-law` (review bottleneck), `expert-systems-lessons`; `2026-10-04-state-machine-mindset`.
  From the user's request, 2026-10-05.

- [ ] **[research] Finish `2026-10-04-hidden-gems-v2/`.** The redo of `2026-10-03-hidden-gems/` under the contract, started 2026-10-04 from `2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md` (19 topics, #2–#20 of `TEMP_NOTES.txt`). State on 2026-10-06: group `wip`; 15 runs in `review`, none with a QA statement; 4 runs unfinished. Steps:
  1. **Unfinished runs:** `double-entry-bookkeeping`, `queueing-littles-law` and `telecom-reliability` have PROTOCOL, fetch log and sources but no README; their PROTOCOLs are v0.1, so finish them under v0.1 or set them `abandoned` with a reason. `estimation-project-failure` has only a PROTOCOL: restart it as a new run under v0.2 (it can count toward the v0.2 field test).
  2. **QA:** a second agent appends A4 to each of the 15 `review` runs (v0.2 requires A4 before `done`).
  3. **Reproduce:** one run in the group, by a second agent, before the group is set to `done`.
  4. **User review:** the user reads each run and sets `done`; `INTEGRATION.md`-style decision columns are decided then.
  5. **Topic source:** `TEMP_NOTES.txt` (repo root, untracked) holds the topic list; commit it with the v2 batch or copy the list into `hidden-gems-v2/` (user's call).
  Left as they were: the 19 old runs in `2026-10-03-hidden-gems/` (frozen records; `INTEGRATION.md` decisions carry over). Open question for the user: include the sibling runs `2026-10-03-proven-legacy-standards` and `2026-10-03-foundational-software`?

- [ ] **[research] Opus vs Sonnet on your own work.** Moved from P1 to P3 on 2026-10-04 (user decision). Run the same real tasks on both models (currently Opus 5.5 and Sonnet 5.5) and grade them blind. Metrics:
  - quality (graded blind against a rubric);
  - wall-clock time;
  - tokens and cost;
  - follow-ups needed (number of corrective turns before done);
  - tone;
  - writing level.
  Also compare three ways to handle a large task:
  - **Advisor and executor, cross-tool:** Opus in Claude Code writes the plan and reviews the result, while a faster but less capable model in another tool carries it out. The candidate is Grok 4.7 in Cursor, which you've noticed is fast but not as smart.
  - **Advisor and executor, same tool:** Opus plans and reviews; Sonnet carries out the plan.
  - **Split and stay:** split the task into smaller ones and run them all on Opus.
  Use the same metrics for each, and also count review and rework turns, since an executor's mistakes come back to the advisor. For the cross-tool setup, also check:
  - the handoff format: a plan file Cursor reads, and a diff or summary that Opus reviews;
  - whether the speed survives the review and rework turns;
  - that Cursor's logs aren't in `~/.claude/projects/`, so time and tokens there are measured separately.
  Token and turn counts can be mined from the existing transcripts in `~/.claude/projects/*.jsonl`; add a report mode to `feedback-mine` rather than a new tool. Deliverable: which model or setup to use for which task type and size, and whether the answer changes by effort level. From the user's notes, 2026-10-04 (not tied to a run).



## Done

- [x] **[research] Outside review of contract v0.2.** Done 2026-10-06: Cursor/Grok 4.7 and ChatGPT/GPT-5.6 reviews in `2026-10-04-research-scheme/qa/`; 4 lint bugs reproduced and fixed (`bin/check-run` 0.4), 13 contract decisions applied (contract history entry in `2026-10-04-research-scheme/`), then audited with `/contract-review`. A model from another family (e.g. grok-4.7 in Cursor, as `2026-10-04-role-persona-prompts` used) reads `research/CONTRACT.md` and `bin/check-run` cold, with no session context, and lists: every clause it can read two ways (quote it, give both readings); every place the contract and the lint disagree; and every rule it could not follow without asking. Brief: `2026-10-04-research-scheme/qa/CURSOR-CONTRACT-REVIEW.md` (written 2026-10-06); output: `qa/contract-v0.2-outside-review.md`. The user decides which to apply; apply through `/contract-review`. Why: this session wrote v0.1, v0.2 and the audit skill, so its blind spots are shared (same reason QA is a second agent, CONTRACT.md A4).
- [x] **[setup] Contract trial review.** Done 2026-10-06: contract revised to v0.2. Answers and the decision are the 2026-10-06 amendment in `2026-10-04-research-scheme/README.md`. QA statements are appended to the 3 runs' READMEs: 64 claims checked, 3 wrong or not found, no verdict changed. `state-machine-mindset` was reproduced with the same verdict. Follow-ups done the same day: the 3 flagged claims amended in place (`mistake-log` l.97, `scaffold-fading` l.37–38); the Status set fixed in `state-machine-mindset/scripts/state-inventory.sh`. `bin/check-run` 0.3 checks `calls.log` against the PROTOCOL time and flags a lone `.txt` in `sources/`. `bin/fetch-url` now lists every method's error for a failed URL. After 3 runs under `research/CONTRACT.md` v0.1, answer its "Trial review" questions:
  - Did the lint catch real gaps?
  - Did QA find wrong [P] claims?
  - Did a second agent reproduce a verdict?
  - What was the overhead per run?
  - Which skips came up often?
  Record the answers as an amendment in `2026-10-04-research-scheme/`, then set the contract to adopted, revised or dropped. Runs so far under v0.1: `2026-10-04-research-scheme` (the run that wrote it; it doesn't count toward the 3).
  - Run 1 of 3: `2026-10-04-mistake-log`. `check-run` passed. Contract overhead was about 6 of the run's 10 minutes (PROTOCOL 1.5, fetch log 2, INDEX 2, timestamp fix 0.5). One real gap: the `Written:` time was typed by hand and ended up later than the first fetch. It was corrected visibly, with a note. Suggested contract fix for the review: create `PROTOCOL.md` with `$(date -Iseconds)` in the same command, never by hand.
  - Run 2 of 3: `2026-10-04-state-machine-mindset`. `check-run` passed first time; `PROTOCOL.md` stamped by `date` (run 1's fix worked). Contract overhead about 6 of about 10 minutes (PROTOCOL 1, fetch log 3, INDEX 2). The lint caught no gap, but it can't catch an invalid `Status:` value or a log time typed by hand (one "~16:41" was replaced before the lint). Friction: `bin/fetch-url`'s failure summary hides the final error.
  - Run 3 of 3: `2026-10-04-scaffold-fading-py-rules` (first `trial`, so Part C applied). `check-run` passed first time. Overhead: contract-only about 6 of 22 minutes (PROTOCOL 3, fetch log 2, INDEX <1); Part C setup 6 more, which is the trial itself. Lint gaps: its only trial check is the words "rubric" and "repeat"; it can't check that `PROTOCOL.md` and the inputs predate the first model call (here they did: 19:26:02 and 19:26:40 vs 19:27:31, checked by the parent). Friction: `fetch-log.md` is shaped for web fetches (harness runs logged one row each, plus a per-call `calls.log`); `sources/INDEX.md` is required even when a trial has no sources, and sources aren't on the skippable list; no slot for "protocol rule implemented wrongly" (a grader extraction bug fixed and regraded, logged as a deviation; no verdict changed). Also seen earlier, not tied to this run: the lint skips every `.txt` in `sources/` as an extract, so a plain-text primary source could go unlisted.
  - All 3 runs done. Still needed for the review: a QA statement by a second agent on each run, and one run reproduced from its Reproduce section.

- [x] **[research] Widely used patterns not yet covered.** Done 2026-10-04 in `2026-10-04-widely-used-patterns/` (Cursor/grok-4.7, contract v0.1). Verdict: the nine patterns are real; three memory-list citations covered a different mechanism (sagas ≠ idempotency/backoff; circuit breaker = caller stops, back pressure = receiver bounds). Its `CONFIG.md`: rows 1–3 and 6 applied in dotclaude (no repeated failed actions, idempotent repeats only, subagent relaunch limit, retro note names the missing information); rows 4–5 skipped. These were suggested from memory [U] on 2026-10-04 and haven't been checked yet. Research each one: where it came from, the primary source, and what it means for agent work. They could be batched into one or two runs. Event sourcing (Fowler 2005), blameless postmortems (SRE ch. 15) and the rule of three (*Refactoring* ch. 2) were already read as primary sources in `2026-10-04-mistake-log`; reuse those rather than redoing them. Done 2026-10-04 in one run, `2026-10-04-widely-used-patterns` (`check-run` passed). Amended the same day after the user supplied Boyd's *Essence* and *Release It!* 2nd ed.: the earlier split holds, and the book states circuit breaker, let-it-crash, handshaking, and back pressure as separate patterns. Config comparison, with adopt/skip marks and an empty decision column: `2026-10-04-widely-used-patterns/CONFIG.md`. Nothing written into the config.
  - **Erlang/OTP supervision trees and "let it crash"** (Armstrong's thesis, 2003). A supervisor restarts a failed worker instead of the worker handling every error itself. Use: orchestrating agents.
  - **Idempotency, retries with backoff, and sagas** (Garcia-Molina & Salem 1987). Sagas undo earlier steps when a multi-step job fails partway. Use: agent actions with side effects.
  - **Event sourcing and append-only logs.** Use: storage for the mistake log and audit trails.
  - **Design by contract** (Meyer, Eiffel). Preconditions, postconditions and invariants on functions. Use: a cheaper relative of `formal-methods-revival`.
  - **Blameless postmortems** (Google SRE book). A modern descendant of the AAR. Use: a template for the mistake log.
  - **OODA loop** (Boyd). Observe, orient, decide, act. Use: compare with the agent's own loop.
  - **Rule of three** (Roberts, via Fowler's *Refactoring*). Wait for the third repeat before scripting or abstracting. Use: the trigger for the repetition log.
  - **Backpressure and circuit breakers** (Nygard, *Release It!*). A downstream service slows or stops callers before it is overloaded. Use: rate limits and fan-out; continues `queueing-littles-law`.
  - **Crash-only software** (Candea & Fox, HotOS 2003). Use: agent and session recovery.

- [x] **[research] Role and persona prompts: do they help, and can a weaker model imitate a stronger one?** Done 2026-10-04 in `2026-10-04-role-persona-prompts/` (contract v0.1, literature). Verdict, medium confidence: a role line does not reliably raise accuracy (Zheng et al. arXiv:2311.10054v3; the same paper's v1 said interpersonal roles consistently help, and that version is what the Prompt Report cites). A weaker model given a stronger model's plan or reasoning trace improves partway and does not perform like the stronger one (COPE: Llama-3B 42.8% → 53.0% with GPT-4o-mini plans, against the planner's own 73.8%; same-family chain handoff stays below the author of the chain; a harness of code and checks can move the score because the work leaves the weaker model). Training on rationales is a different method and can win on the trained task; training on ordinary answers copies style. `delegation.md` has no persona and should not get one. Two config lines assign a role (Skeptic; "write as a senior engineer"); keep the constraints, the name is the inert part. Nothing installed. Feeds the Opus vs Sonnet item. The user's note matches v3.
- [x] **[test] Scaffold fading on skills.** Done 2026-10-04 in `2026-10-04-scaffold-fading-py-rules/` (contract v0.1, run 3 of 3, first `trial`) on `py-rules`, Opus, 6 tasks × 3 repeats × 9 arms, graded by script (ruff, format, mypy --strict, per-section checks). The whole skill matters (no skill vs full: ruff 11% vs 94%, mypy 22% vs 89%, section checks 68% vs 98%), but almost no single section does on its own, because most rules appear in two or three sections. Only 3 rules drop clearly when cut: no `from __future__` (100 → 72%), pathlib over `os.path` (100 → 67%), the pydantic boundary rule (100 → 0%, n=3). Proposed, not applied: cut the two pointer sections and Testing; shorten Types, Idioms and Baseline but keep the `__future__` and pathlib lines; decide the pydantic rule on its merits. Low to medium confidence (effective n ≈ 6 per arm; one model; no tools, so pointed-to skills couldn't load). 164 `claude -p` calls, $9.14. Grader re-run by the parent: identical output. For one heavily scaffolded skill, remove procedural hand-holding one section at a time, and swap capitalised MUSTs for a stated reason. Re-run the same tasks after each cut and keep only the sections whose removal hurts. Repeat on each model upgrade. From `2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship` (expertise reversal: guidance that helps novices hurts experts).
- [x] **[test] Top-10 standards on agents.** Done 2026-10-04 without an A/B, via the hidden-gems integration review (`2026-10-03-hidden-gems/INTEGRATION.md`): commander's intent in subagent prompts, readback before long tasks and I-PASS hand-back are now dotclaude rule `config/rules/delegation.md` (rows 1.1–1.6, uncommitted); RFC 2119 keywords were dropped (row 2.2). Pick the cheapest few (RFC 2119 keywords, commander's intent in subagent prompts, readback before long tasks, I-PASS hand-back) and A/B each against the plain prompt. From `2026-10-03-proven-legacy-standards`.
- [x] **[setup] Integrate hidden-gems lessons into the config.** Done 2026-10-04 in `2026-10-03-hidden-gems/INTEGRATION.md`: the ~215 "Top lessons" of the 19 runs were never checked against the actual config, so 23 lessons in 4 clusters (subagent brief and hand-back, rule-file writing, fail loudly, permissions) were checked against the live files, each with a suggestion and a decision column. Applied (dotclaude, uncommitted): new rule `config/rules/delegation.md` (rows 1.1–1.6) and a root-cause line in `engineering-discipline.md` (row 3.4). Not applied, open for the user: row 2.1 (the one real conflict, `information-report` vs the `learning-output-style` plugin), 4.2 (sandbox test), 4.4 (status line check). From the user's review of the batch, 2026-10-04.
- [x] **[test] Differential gate for debugging.** Replaced 2026-10-04 by a one-line rule instead of an A/B (hidden-gems `INTEGRATION.md` row 3.4): dotclaude `engineering-discipline.md` §1, uncommitted. Before an agent may claim "root cause found", require a list of 2–4 candidate causes, each with what it predicts, plus answers to "what else could explain this?" and "what doesn't my cause explain?". A/B on real bugs and count wrong root-cause claims (bugs that recur). From `2026-10-03-hidden-gems/2026-10-03-diagnostic-reasoning`.
- [x] **[research] State-machine mindset: yes or no for the current Claude config?** Done 2026-10-04 in `2026-10-04-state-machine-mindset/` (contract v0.1, run 2 of 3). Verdict, medium confidence: **no** to rewriting prose steps as states and transitions; **yes** to a status field only where state outlives a session or passes between actors. Run `Status:` keeps its field (proposed: reject values outside the 5); agent handoffs get one (proposed: report starts with `Result: done | partial | blocked | refused`). No transition table or full spec is needed now; skills, TASKS checkboxes, hooks and rules need none. Proposals not applied; the user decides. Should workflows (task lifecycle, research-run status, skill steps, agent handoffs) be written as explicit states and transitions instead of prose steps? Look at:
  - Harel statecharts (1987);
  - protocol state machines (`telecom-reliability` SDL, `agent-communication` FIPA protocols);
  - TLA+ and model checking (`formal-methods-revival`);
  - typestate.
  Deliverable: a yes/no for each part of the current config, with the cheapest form that works (a status field, a transition table, or a full spec). From the user's notes, 2026-10-04.
- [x] **[setup] Research run status:** `pending`**,** `wip`**,** `done`**.** Give every run a status that shows without opening it. Decided together with the research-scheme item (now in Done). Options:
  - a `Status:` line at the top of each README;
  - a run index table in `research/`.
  Keep one source of truth: either the README line or the index, with the other generated from it. From the user's notes, 2026-10-04.
  Decided 2026-10-04 by the contract: the README `Status:` line is the source of truth, with the values `protocol`, `wip`, `done`, `amended` and `abandoned`. New runs get it from `research/CONTRACT.md`. Done 2026-10-04:
  - A `Status:` line was added under the title of 34 old READMEs: `done` for older finished runs. `wip` for `2026-10-01-github-repo-scan` (living research), and for the 21 pre-contract 2026-10-03 runs (the 19 hidden-gems runs, `proven-legacy-standards` and `foundational-software`): their findings are usable, but follow-ups in this file are still open and they may be extended. Each of those Status lines says so. The runs' own status wording ("applied", "specs drafted" and so on) was kept as history.
  - `bin/run-index` generates `research/RUNS.md` from those lines.
  - Later on 2026-10-04: `2026-10-01-code-pr-review` and `2026-10-02-asd-ste100` were also set to `wip` (user decision), as was the `2026-10-03-hidden-gems` group.
  - Later on 2026-10-04: the 3 folders with no README got one, all `done` (user decision): `intellij-vs-codegraph-vs-grep` (`comparison.md` renamed), `arch-perf-patterns` (its one note renamed), `skill-quality-eval` (new README; specs only, no results).
  Every run now has a status; further changes are made per run, by the user.

- [x] **[setup] Backup: git for text only.** No separate backup for large files (decided 2026-10-04: no restic). PDFs, books and `sources/` copies stay local only; see `README.md`, "What is not in git", for what can and can't be fetched again.
  - Done (2026-10-04):
    - folder renamed to `~/gitClones/assay`;
    - `git init` run (branch `master`);
    - `.gitignore` written, covering `sources/` at any depth;
    - `README.md` added;
    - the 129 source copies staged before that fix were unstaged;
    - the files are staged and checked: no ignored files staged; `p_planted.py` holds dummy values (confirmed by the user). `2026-09-30-trial/novibes/{turns,replay}.jsonl` replay real sessions and are kept in git by the user's decision: the email was redacted, the Gemini key is revoked, and the key string was redacted to `<GEMINI_API_KEY>` by the user (verified 2026-10-04: no copy left, both files still valid JSONL).
  - Ticked 2026-10-04 at the user's request, just before the first commit (made by the user). The user's pass over run statuses finished under the Run status item (in Done).
- [x] **[research] A research scheme: one template or free form?** Done 2026-10-04 in `2026-10-04-research-scheme/`. Verdict: a minimal contract with a free body (draft in its `TEMPLATE.md`, plus a lint `scripts/check_run.py`). It recommends putting the contract in this repo (`research/CONTRACT.md` + `bin/check-run`) with only a short hook in the global skill. Adopted 2026-10-04 as a trial (v0.1): `research/CONTRACT.md`, `bin/check-run`, pointers in `CLAUDE.md` and `README.md`, and step 4 of the global `research` skill. Review after 3 runs (item below). Should every note share one structure, so findings are cohesive, comparable and professional across current and future runs? Or should each run keep its own shape, so the format doesn't force claims into slots or mislead? Do this before the next batch of runs, because it shapes every one of them. Compare:
  - a fixed template (sections and required fields);
  - a minimal contract (required elements only: question, verdict, evidence markers, sources, caveats) with free body;
  - fully free form.
  Look at how mature fields handle this: systematic reviews (PRISMA), Cochrane reviews, IMRaD, ADRs, intelligence products (ICD 203 analytic standards), and lab notebooks. Also look at the format these runs converged on by themselves (Question / Method / Verdict / table / Top lessons / Unverified, with [P]/[S]/[U] markers). Deliverable: a recommendation, and if a template wins, where it lives (likely the global `research` skill, not this repo).
  Input already in hand from `2026-10-03-hidden-gems/2026-10-03-glp-lab-notebooks`: Good Laboratory Practice exists so an outsider can rebuild a study from its records. Against that standard, this repo's runs lack four things:
  - a protocol (Question/Method) timestamped before any fetching;
  - a dated "Amendment: what, why" section when a verdict changes;
  - an independent QA statement (a different agent re-checks [P] claims against `sources/`);
  - a run index with status (a "master schedule"), handled by the Research run status item.
  **Requirement, whatever format wins: every run must be reproducible.** Someone else, or a later agent, must be able to run it again and check whether they reach the same verdict. Each run records:
  - the exact question or prompt;
  - the date, model and effort level, and the skill or prompt version used;
  - the search queries;
  - every URL fetched, with its access date, and what failed or was blocked;
  - the selection criteria for what was kept and what was dropped;
  - a copy or exact reference of each source (`sources/` + `INDEX.md`);
  - any computation or script, saved with the run.



  For trials (A/B tests), also record:

- the prompts and inputs, as in `2026-10-02-asd-ste100`'s `src/` and `out/`;
- the grading rubric;
- the number of repeats.

  Now covered by `research/CONTRACT.md` (Reproduce, PROTOCOL, fetch log). Older runs are not backfilled beyond a `Status:` line. The `sources/INDEX.md` backfill already showed the gap: older runs recorded hosts, not URLs. From the user's request, 2026-10-04.

- [x] **[setup] Build the feedback loop proposed by** `2026-10-04-mistake-log`**.** Done 2026-10-04 in dotclaude (uncommitted): `config/skills/retro/` (`/retro` + `scripts/feedback-mine`), `config/hooks/feedback-surface.sh`, `feedback/LEDGER.md`, and a SessionStart entry in `~/.claude/settings.json`. 26 candidates were open at install, so run `/retro` to start the loop. The design as proposed, about 300 lines plus 2 settings entries:
  - **Capture:** no new capture hook. The transcripts in `~/.claude/projects/` are the log, and `cleanupPeriodDays` is already 365.
  - **Miner:** `feedback-mine`, which writes a generated candidates file. Proposed for `dotclaude/config/bin/`; built in `config/skills/retro/scripts/` (see the run's Amendments).
  - **Ledger:** an append-only `dotclaude/feedback/LEDGER.md` holding only the decisions.
  - **Threshold:** a candidate after 3 or more distinct sessions, or 2 sessions for a user correction.
  - **Fix ladder:**
    1. a repeated command becomes a script;
    2. a preference becomes one rule line in its single home;
    3. a rule that keeps being broken becomes a blocking hook.
  - **Surfacing:** a SessionStart hook prints at most 5 lines when candidates are open, and a weekly `/retro` review runs on top.
  The same miner could feed the approval-prompt budget, the model comparison and the estimates items. See that run's README for the details.
- [x] **[setup]** `bin/totext`**, the first three-strikes candidate.** Done 2026-10-04: `bin/totext` (PDF via pdftotext, `--ocr` via tesseract for scans, HTML, EPUB in spine order; skips up-to-date `.txt`; `mypy --strict` and ruff clean; tested on real sources). Text extraction from fetched sources is rewritten in every run: `research-scheme/scripts/totext.sh`, `mistake-log/scripts/totext.py`, and `pdftotext` called ad hoc in 23 subagent sessions; the shared tool replaces those. From `2026-10-04-mistake-log`.
- [x] **[setup] Decide on hookify.** Done 2026-10-04: the user disabled it (`enabledPlugins`). The plugin was enabled with 0 rule files, yet it ran a python3 hook on every PreToolUse, PostToolUse, Stop and UserPromptSubmit event. Its rules are per-project only. The run recommends disabling it until a project needs a rule. Not measured: its per-call overhead. From `2026-10-04-mistake-log`.
- [x] **[research] Automatic mistake and repetition log (a negative feedback loop).** Done 2026-10-04 in `2026-10-04-mistake-log/` (contract v0.1, run 1 of 3). Verdict, medium confidence: the harness captures, not the model, because mining the existing transcripts costs nothing at run time. Promotion follows the rule of three, counted in distinct sessions. Whether the log gets read depends on a scheduled review, not on capture (NASA LLIS: 12 of 28 managers never used it; SRE: "An unreviewed postmortem might as well never have existed"). The setup items above implement it. Record agent mistakes and the commands or scripts that get rewritten again and again, then turn repeats into a rule, script or hook. Its value compounds, so start early. Questions:
  - capture by the model ("be aware and record") or by a hook (PostToolUse logging, mining the transcripts)?
  - where the rule lives: global rule vs root CLAUDE.md (one home, per single-source-of-truth);
  - when an entry becomes a script (e.g. the rule of three);
  - how to keep the log read, not just written.
  Prior art in hand:
  - `proven-legacy-standards`: NASA OIG IG-12-012 [P] found that lessons were collected but not routinely used; AAR; kaizen.
  - `cybernetics`: negative feedback.
  - `automation-human-factors`: automated monitoring vs vigilance.
  - `glp-lab-notebooks`: record keeping.
  Also compare existing tools such as the `hookify` conversation-analyzer agent. From the user's notes, 2026-10-04.
- [x] **Backfill** `sources/INDEX.md`: done 2026-10-04 for all runs. Gap: older runs recorded hosts rather than exact URLs, so some rows say "unknown" (expert-systems, completed-staff-work, legal-drafting, parts of others). The backfill also found two errors in estimation-project-failure: a wrong Flyvbjerg year and a wrong DOJ caveat; both are fixed and logged in that note's "Amendments" section.