# Tasks

The single queue of follow-ups that came out of research runs: things to test, research to do next, and setup work. Each item names the run it came from. Tick the box when it's done and note where the result lives.

Related lists live elsewhere:
- **Documents still to obtain:** [MISSING_SOURCES.md](MISSING_SOURCES.md).
- **Why a claim is unverified:** that note's "Unverified / caveats" section.

Last updated: 2026-10-04.

## How the order was chosen

Items are sorted by priority, highest first. Each is tagged **[setup]**, **[research]** or **[test]**.

- **P1, foundations:** these protect the work or change how every later run and task is done, so do them first.
- **P2, cheap tests on the current config:** one session each, and the results feed straight into CLAUDE.md or the skills.
- **P3, slow or broad:** these need weeks of logging, or are wide research with no task waiting on them.

Four open items need logs of real sessions: the model comparison, the approval-prompt budget, the fan-out sizing and the estimates. The transcript miner built for the mistake log (`feedback-mine` in dotclaude's `retro` skill) already reads `~/.claude/projects/*.jsonl`; extend it with a report mode per item rather than building new logging.

## P1: foundations

- [ ] **[setup] Contract trial review.** After 3 runs under `research/CONTRACT.md` v0.1, answer its "Trial review" questions:
  - Did the lint catch real gaps?
  - Did QA find wrong [P] claims?
  - Did a second agent reproduce a verdict?
  - What was the overhead per run?
  - Which skips came up often?

  Record the answers as an amendment in `2026-10-04-research-scheme/`, then set the contract to adopted, revised or dropped. Runs so far under v0.1: `2026-10-04-research-scheme` (the run that wrote it; it doesn't count toward the 3).
  - Run 1 of 3: `2026-10-04-mistake-log`. `check-run` passed. Contract overhead was about 6 of the run's 10 minutes (PROTOCOL 1.5, fetch log 2, INDEX 2, timestamp fix 0.5). One real gap: the `Written:` time was typed by hand and ended up later than the first fetch. It was corrected visibly, with a note. Suggested contract fix for the review: create `PROTOCOL.md` with `$(date -Iseconds)` in the same command, never by hand.

## P2: cheap tests on the current config

Run each as an A/B on your own tasks, like `2026-10-02-asd-ste100` and `2026-10-03-research-skill-vs-prompt` did. Try the one-line-prompt version first, because the STE100 trial found it matched a full skill.

- [ ] **[test] Precedence list and RFC 2119 key in CLAUDE.md.** Seed two conflicting rules, then measure which one the agent follows with and without an explicit "which source wins" list. This is the cheapest test, and the result applies to every rule file. From `2026-10-03-hidden-gems/2026-10-03-legal-drafting` and `2026-10-03-hidden-gems/2026-10-03-expert-systems-lessons`.
- [ ] **[test] Top-10 standards on agents.** Pick the cheapest few (RFC 2119 keywords, commander's intent in subagent prompts, readback before long tasks, I-PASS hand-back) and A/B each against the plain prompt. From `2026-10-03-proven-legacy-standards`.
- [ ] **[test] Scaffold fading on skills.** For one heavily scaffolded skill, remove procedural hand-holding one section at a time, and swap capitalised MUSTs for a stated reason. Re-run the same tasks after each cut and keep only the sections whose removal hurts. Repeat on each model upgrade. From `2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship` (expertise reversal: guidance that helps novices hurts experts).
- [ ] **[test] Differential gate for debugging.** Before an agent may claim "root cause found", require a list of 2–4 candidate causes, each with what it predicts, plus answers to "what else could explain this?" and "what doesn't my cause explain?". A/B on real bugs and count wrong root-cause claims (bugs that recur). From `2026-10-03-hidden-gems/2026-10-03-diagnostic-reasoning`.
- [ ] **[research] State-machine mindset: yes or no for the current Claude config?** Should workflows (task lifecycle, research-run status, skill steps, agent handoffs) be written as explicit states and transitions instead of prose steps? Look at:
  - Harel statecharts (1987);
  - protocol state machines (`telecom-reliability` SDL, `agent-communication` FIPA protocols);
  - TLA+ and model checking (`formal-methods-revival`);
  - typestate.

  Deliverable: a yes/no for each part of the current config, with the cheapest form that works (a status field, a transition table, or a full spec). From the user's notes, 2026-10-04.
- [ ] **[test] Approval-prompt budget.** Count the permission prompts in a normal session and the share approved without reading; check whether moving checks to hooks and sandboxes cuts them. The existing transcripts may be enough. From `2026-10-03-hidden-gems/2026-10-03-automation-human-factors`.

## P3: slow or broad

- [ ] **[test] Fan-out sized to the reviewer.** For a week, log open agent PRs, the rate they arrive and your review time. Compute your utilisation ρ and check queueing theory's prediction that waits blow up above ρ ≈ 0.8. Then try launching agents staggered vs all at once, and small vs mixed PRs. From `2026-10-03-hidden-gems/2026-10-03-queueing-littles-law` (rule of thumb: N_max ≈ 0.8 × review rate × agent time per PR).
- [ ] **[test] Estimate agent tasks from logged actuals.** Log time per agent task for two weeks to build a reference class, then compare against gut estimates. From `2026-10-03-hidden-gems/2026-10-03-estimation-project-failure`.
- [ ] **[test] Property-based tests as the agent's default.** For pure functions, compare bugs found by agent-written property tests vs example tests. From `2026-10-03-hidden-gems/2026-10-03-formal-methods-revival`.
- [ ] **[research] Widely used patterns not yet covered.** These were suggested from memory [U] on 2026-10-04 and haven't been checked yet. Research each one: where it came from, the primary source, and what it means for agent work. They could be batched into one or two runs. Event sourcing (Fowler 2005), blameless postmortems (SRE ch. 15) and the rule of three (*Refactoring* ch. 2) were already read as primary sources in `2026-10-04-mistake-log`; reuse those rather than redoing them.
  - **Erlang/OTP supervision trees and "let it crash"** (Armstrong's thesis, 2003). A supervisor restarts a failed worker instead of the worker handling every error itself. Use: orchestrating agents.
  - **Idempotency, retries with backoff, and sagas** (Garcia-Molina & Salem 1987). Sagas undo earlier steps when a multi-step job fails partway. Use: agent actions with side effects.
  - **Event sourcing and append-only logs.** Use: storage for the mistake log and audit trails.
  - **Design by contract** (Meyer, Eiffel). Preconditions, postconditions and invariants on functions. Use: a cheaper relative of `formal-methods-revival`.
  - **Blameless postmortems** (Google SRE book). A modern descendant of the AAR. Use: a template for the mistake log.
  - **OODA loop** (Boyd). Observe, orient, decide, act. Use: compare with the agent's own loop.
  - **Rule of three** (Roberts, via Fowler's *Refactoring*). Wait for the third repeat before scripting or abstracting. Use: the trigger for the repetition log.
  - **Backpressure and circuit breakers** (Nygard, *Release It!*). A downstream service slows or stops callers before it is overloaded. Use: rate limits and fan-out; continues `queueing-littles-law`.
  - **Crash-only software** (Candea & Fox, HotOS 2003). Use: agent and session recovery.

- [ ] **[research] Explore `programming_books/`.** The folder has 54 local books (PDF and EPUB, about 605 MB) that no run has used yet. Mine them for lessons that are proven and still relevant in the AI era, the same question as `foundational-software` and `proven-legacy-standards`. They would also be primary sources for several items above.
  - **Classic software engineering:**
    - Meyer, *Object-Oriented Software Construction*: design by contract, the primary source for that pattern in the item above.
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

- [x] **[setup] Research run status: `pending`, `wip`, `done`.** Give every run a status that shows without opening it. Decided together with the research-scheme item (now in Done). Options:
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
- [x] **[setup] Build the feedback loop proposed by `2026-10-04-mistake-log`.** Done 2026-10-04 in dotclaude (uncommitted): `config/skills/retro/` (`/retro` + `scripts/feedback-mine`), `config/hooks/feedback-surface.sh`, `feedback/LEDGER.md`, and a SessionStart entry in `~/.claude/settings.json`. 26 candidates were open at install, so run `/retro` to start the loop. The design as proposed, about 300 lines plus 2 settings entries:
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
- [x] **[setup] `bin/totext`, the first three-strikes candidate.** Done 2026-10-04: `bin/totext` (PDF via pdftotext, `--ocr` via tesseract for scans, HTML, EPUB in spine order; skips up-to-date `.txt`; `mypy --strict` and ruff clean; tested on real sources). Text extraction from fetched sources is rewritten in every run: `research-scheme/scripts/totext.sh`, `mistake-log/scripts/totext.py`, and `pdftotext` called ad hoc in 23 subagent sessions; the shared tool replaces those. From `2026-10-04-mistake-log`.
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
- [x] **Backfill `sources/INDEX.md`**: done 2026-10-04 for all runs. Gap: older runs recorded hosts rather than exact URLs, so some rows say "unknown" (expert-systems, completed-staff-work, legal-drafting, parts of others). The backfill also found two errors in estimation-project-failure: a wrong Flyvbjerg year and a wrong DOJ caveat; both are fixed and logged in that note's "Amendments" section.
