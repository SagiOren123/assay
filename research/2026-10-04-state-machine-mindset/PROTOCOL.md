# Protocol: state-machine mindset for the current Claude config

Written: 2026-10-04T16:34:45+03:00

Run by: claude-opus-5-5 (subagent of a Claude Code session), via /research skill (SKILL.md sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878). Prompt from the parent; question verbatim below.
Contract: v0.1 (run 2 of 3 in the trial). Type: literature, unless a local count is made (then mixed). Not an A/B trial, Part C does not apply.

## Question (verbatim from the prompt)

State-machine mindset: yes or no for the current Claude config? Should workflows (task lifecycle, research-run status, skill steps, agent handoffs) be written as explicit states and transitions instead of prose steps? Look at: Harel statecharts (1987); protocol state machines (`telecom-reliability` SDL, `agent-communication` FIPA protocols); TLA+ and model checking (`formal-methods-revival`); typestate. Deliverable: a yes/no for each part of the current config, with the cheapest form that works (a status field, a transition table, or a full spec).

Source task: `research/TASKS.md`, P2 item "[research] State-machine mindset: yes or no for the current Claude config?".

## Constraints from the prompt

- Write only inside this run folder. Recommendations proposed, not installed. No git commands. `rg`/`fd`. No secrets printed from settings or transcripts.
- Judge only workflows actually found in the config; do not invent any.

## Local inputs to enumerate (read-only)

- `~/gitClones/dotclaude/config/`: `rules/*.md`, `skills/*/SKILL.md` (esp. `research`, `retro`), `hooks/`, `index.md`; `~/gitClones/dotclaude/feedback/LEDGER.md`.
- `~/.claude/CLAUDE.md`, `~/.claude/settings.json` (keys only).
- assay: `research/CONTRACT.md`, `research/TASKS.md`, `bin/check-run`, `bin/run-index`, `research/RUNS.md`.
- Agent handoffs: how the `research` skill hands work to a subagent and how results return.
Each local input logged with path + sha256 in fetch-log.md.

## Planned sources

Primary, fetched with `bin/fetch-url -o <run>/sources/`:
1. Harel D., "Statecharts: a visual formalism for complex systems", Sci. Comput. Programming 8 (1987). Author/open copy (Weizmann site, or Elsevier open archive).
2. Strom R. & Yemini S., "Typestate: a programming language concept for enhancing software reliability", IEEE TSE SE-12(1) 1986; fallback: another primary typestate source (e.g. Rust typestate / Aldrich Plaid paper, or the Rust "typestate pattern" in an official doc).
3. Lamport, TLA+ home page and/or "Specifying Systems" (lamport.azurewebsites.net).
4. Newcombe et al., "How Amazon Web Services uses formal methods", CACM 58(4) 2015 (author/open copy, e.g. lamport.azurewebsites.net/tla/formal-methods-amazon.pdf).
5. FIPA Request Interaction Protocol Specification, SC00026H (fipa.org).
6. ITU-T Z.100 SDL overview (itu.int), if reachable.
7. A2A spec task states (reuse `agent-communication/sources/a2a-spec-v1.0.html` if present; else fetch current) and MCP lifecycle spec (modelcontextprotocol.io, current version).
8. Gap fillers if needed: LangGraph docs (graph/state), XState docs (statecharts in JS).

Local books ([P], path + sha256, not copied): `programming_books/` candidates: The Pragmatic Programmer 20th ed. (finite state machines topic), Head First Design Patterns (State pattern), Booch OOAD 3rd ed. (statecharts). Read via `bin/totext` into /tmp or pdftotext.

Secondary [S]: sibling runs `hidden-gems/{telecom-reliability, agent-communication, formal-methods-revival, cybernetics}`, `2026-10-04-mistake-log`, `2026-10-04-research-scheme`. Where they hold a primary document in `sources/`, read it there and cite [P] with page.

## Search plan

- Typed canonical URLs first. On block/404: `bin/fetch-url` fallbacks (browser UA, Wayback), then a web search for an alternative copy; log the query verbatim with the tool.
- Local discovery with `fd`/`rg` in dotclaude and assay for status fields, checkbox states, step lists, handoff wording.

## Judging method (fixed in advance)

For each workflow found, record: what its states are now (explicit field / implicit in prose / none), how many states and transitions, who moves it (human, agent, script), what goes wrong if a transition is illegal, whether a tool already checks it. Then pick the cheapest form that works on this ladder: none → status field (enumerated values) → transition table (allowed from→to + who/guard) → full spec (TLA+/statechart/model-checked). Criteria for moving up a rung: (a) more than one actor moves the state, (b) illegal transitions have happened or would be costly, (c) concurrency/nesting (a statechart-shaped problem), (d) a checker could enforce it cheaply. Judgments are labelled inference.

## Inclusion / exclusion

- Include: primary specs and papers above; local config as primary for "what the config does".
- Exclude: blog posts and tutorials unless filling a gap; no tooling trial (no TLC model-checking run) in this run.
