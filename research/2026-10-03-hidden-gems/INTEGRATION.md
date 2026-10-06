# Hidden gems → your config: integration review (2026-10-04)

The 19 runs in this folder each end with 9–13 "Top lessons" (about 215 in total). Those lessons map old practices to agent work; none of them was ever checked against your actual config. This table does that for the four clusters that touch the config, so you can decide row by row.

- **"Your config now"** was checked on 2026-10-04 against the live files (commands under "How this was checked"). It is a fact about the files, not about how well the agent follows them.
- **"Suggested"** is my judgment (inference): `adopt` (cheap, do it), `test` (worth an A/B first), `skip` (already covered, or not worth it). Override freely.
- **Applied 2026-10-04** (the user said "apply adopted" with the column empty, so the `adopt` suggestions were applied): rows 1.1–1.4 and 1.6 → new dotclaude rule `config/rules/delegation.md`, linked into `~/.claude/rules` by `sync.sh`; 3.4 → one line in `engineering-discipline.md` §1; 2.6 needed no change. 1.1–1.2 went to a rule, not the `research` skill as first proposed, because delegation also happens outside that skill. Uncommitted in dotclaude.
- **"Decision"** is yours: write `adopt`, `test`, `skip`, or a note. After you mark it, the P2 items in `research/TASKS.md` get rebuilt from your decisions.

## Cluster 1: subagent brief and hand-back

Several runs reach this independently. It is also the gap behind a delegated trial on 2026-10-04 that answered the wrong question: the brief carried a task that missed your intent, and nothing made the question visible to you before the run started.

| # | Lesson | From | Your config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1.1 | **Brief slots.** Every subagent prompt states: goal, scope and out-of-scope, output format, budget (time, calls), when to stop. | classic-multi-agent 1, 6; completed-staff-work 5 | `research` skill: 4 numbered "job" steps, no slots. No rule on subagent prompts. | adopt | ~5 lines in `research` skill | applied 2026-10-04: dotclaude `rules/delegation.md` |
| 1.2 | **Readback to you before launch.** Before spawning a long or costly agent, show the one-line question and what result would answer it, and check it against where the task came from. | completed-staff-work 8; agent-communication 10 | None. | adopt | 1–2 lines in `research` skill | applied 2026-10-04: `rules/delegation.md` |
| 1.3 | **Fixed outcome on hand-back.** The report starts with `Result: done \| partial \| blocked \| refused`. Refusing is allowed ("refused: <reason>"). | agent-communication 3–4; state-machine run 2 (row 2) | None. Hand-backs are free text. | adopt | 1 line | applied 2026-10-04: `rules/delegation.md` |
| 1.4 | **Verified vs unverified, facts vs assumptions** listed separately in the hand-back. | completed-staff-work 3–4; automation-human-factors 9 | Partly: the `verify` skill reports "verified / unverified"; `failure-evidence` covers failures only. | adopt (with 1.3) | same line | applied 2026-10-04: `rules/delegation.md` |
| 1.5 | **Recommendation first, one pick.** | completed-staff-work 2 | In place for chat: `information-report` "Lead with the answer". | skip | 0 | |
| 1.6 | **The parent checks the artifact, not the report.** Re-run the check, recount the numbers, before relaying "done". | agent-communication 5; classic-multi-agent 5, 10 | Not written anywhere (done ad hoc in this session: `check-run`, recount of `grades.jsonl`). | adopt | 1 line | applied 2026-10-04: `rules/delegation.md` |

## Cluster 2: how rule files are written

| # | Lesson | From | Your config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 2.1 | **Precedence line** ("user > project CLAUDE.md > global rules > skills"). | legal-drafting 6; expert-systems 1 | No precedence statement anywhere. **One real conflict found:** `information-report` (telegraphic, no wrap-up) vs the enabled `learning-output-style` plugin (explanations, insight boxes, injected at SessionStart). The suspected `rg`/`fd` vs `grep`/`find` conflict is not real: the skills use "grep"/"find" as verbs. | skip the line; fix the one conflict at its source (disable the plugin, or say in `information-report` which wins) | 1 line or 1 toggle | |
| 2.2 | **RFC 2119 legend** (MUST/SHOULD/MAY with fixed meanings). | legal-drafting 1–2 | No capital MUST anywhere. Strong words used: "Never" (py-rules 5, shell-rules 7, ts-rules 5), lowercase "must", "Prefer", "Always". | skip | 0 | |
| 2.3 | **A one-line reason with each rule** where it isn't obvious. Reasons generalise; bare imperatives overtrigger. | expert-systems 6; cognitive-apprenticeship 1–2; pre-web-technical-writing 5 | Rare: "why/because" appears 0–2 times per rule file; `git-workflow`, `information-report`, `failure-evidence` have none. | adopt when next editing a rule (no bulk rewrite) | a few lines, loaded every session | |
| 2.4 | **Scope each rule** (when it applies). | expert-systems 3; legal-drafting 12 | Mostly in place: language rules live in skills (`py-rules`, `shell-rules`, `ts-rules`), loaded per task; `information-report` states its scope ("Governs chat replies — NOT code…"). | skip | 0 | |
| 2.5 | **One home per rule; edit the base rule, don't stack overrides.** | legal-drafting 9; expert-systems 4; pre-web 8, 12 | In place: `single-source-of-truth` rule. | skip | 0 | |
| 2.6 | **Skill description = one line: what + when.** | pre-web-technical-writing 1 | All model-invoked skills already say when to use them (corrected; the first count of 29 of 49 was a regex miss). The 14 others are user-only (`disable-model-invocation: true`) and don't need a "when". | adopt (one pass over the ~20 others, model-invoked ones only) | one editing pass | no change needed (see correction below) |
| 2.7 | **Regression-test rules and skills when they change; trim scaffolding on model upgrades.** | expert-systems 8; cognitive-apprenticeship 3; pre-web 11 | `skill-telemetry.sh` logs skill use; no evals. TASKS P2 "Scaffold fading" covers part of it. | test (later; needs a small eval set first) | an eval harness | |
| 2.8 | **Staged rollout of prompt and skill changes.** | telecom-reliability 9 | dotclaude edits go live in every session at once (symlinks via `sync.sh`); git is the rollback. | skip (personal setup) | 0 | |
| 2.9 | **Budget and prune the rule base.** | expert-systems 7 | 5 rule files, 137 lines. `/retro` can add rules; its ladder prefers scripts and hooks. | skip for now | 0 | |

## Cluster 3: fail loudly, report what was verified

| # | Lesson | From | Your config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 3.1 | **Report failures with evidence, never "should work".** | automation-human-factors 4; expert-systems 10 | In place: `failure-evidence` rule. | skip | 0 | |
| 3.2 | **No silent workarounds** (skipped tests, weakened asserts, swallowed errors). | automation-human-factors 4 | In place for code: `engineering-discipline` §5 "Never silently swallow an error". | skip | 0 | |
| 3.3 | **Out of scope or unsure → stop and ask.** | expert-systems 10 | In place: `engineering-discipline` §1 "If something is unclear, stop. Name what's confusing. Ask." | skip | 0 | |
| 3.4 | **Differential before a root-cause claim:** 2–4 candidate causes, then "what else could explain this?" and "what doesn't my cause explain?". | diagnostic-reasoning 1, 4, 9 | None. "Root cause" appears only in architecture, performance and testing skills, not as a debugging gate. TASKS P2 "Differential gate" proposes an A/B. | adopt as 1 line in `engineering-discipline` (cheaper than the A/B; drop the P2 test) | 1 line | applied 2026-10-04: `engineering-discipline.md` §1 |

## Cluster 4: permissions and authority

| # | Lesson | From | Your config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 4.1 | **Check effects, not keystrokes; every routine approval prompt trains rubber-stamping.** | automation-human-factors 1–2; capability-security 10 | `permissions.defaultMode: auto` (approvals decided automatically), 1 allow rule, 0 deny, 0 ask. Prompts are already rare. | skip (drop TASKS P2 "Approval-prompt budget", or keep it as measurement only) | 0 | |
| 4.2 | **Don't run agents on your full authority:** sandbox Bash (filesystem and network limits). | capability-security 1, 4; automation-human-factors 1 | `sandbox` is not set in `~/.claude/settings.json`. | test (may break workflows; try in one project first) | settings change | |
| 4.3 | **Untrusted content + private data + network = exfiltration risk** ("lethal trifecta"). | capability-security 3, 6 | Research agents fetch arbitrary web pages with full tools and network in the same session. | decide together with 4.2 | — | |
| 4.4 | **Mode always on screen** (permission mode, model, branch). | automation-human-factors 5 | `~/.claude/statusline.sh` exists; its contents were not checked. | check the status line shows mode and model; skip if it does | 0 | |

## Not in this table

- **Already adopted from this batch:** `glp-lab-notebooks` → the research contract (protocol first, amendments, QA, `RUNS.md`); `knowledge-management` 6–7 and `cybernetics` → the feedback loop (`/retro`, SessionStart notice, append-only ledger).
- **Possibly relevant, separate review if you want it:** your Obsidian vault (`save-session` writes to `~/gitClones/codex/`). `knowledge-management` 1–5 and `controlled-vocabularies` 5–7 are about vault linking, IDs and tags.
- **Not about your config:**
  - `queueing-littles-law`: needs a flow of many agent PRs.
  - `estimation-project-failure`: needs weeks of logged task times.
  - `formal-methods-revival`: a per-project testing practice.
  - `telecom-reliability`: mostly advice for MCP spec authors.
  - `double-entry-bookkeeping`: agent action infrastructure.
  - `cognitive-apprenticeship` 7–11: training people.

  These stay as research; nothing to integrate.

## How this was checked (2026-10-04)

- Rules: `ls ~/gitClones/dotclaude/config/rules` (5 files, 137 lines). Modal words counted per file with `rg -c` (`MUST`, `must`, `never`, `always`, `prefer`, `should`, `why|because`) over the rules, `~/.claude/CLAUDE.md`, and the `py-rules`, `shell-rules`, `ts-rules` skills.
- Precedence statements: `rg -i 'precedence|overrides?|wins|take(s)? priority|conflict'` over the rules and both `CLAUDE.md` files: no hits.
- Conflicts: `grep`/`find` hits in skills read in context (verbs, not commands); `learning-output-style` enabled in `enabledPlugins`, its `session-start.sh` injects the learning and explanatory instructions; `information-report.md` lines 3, 6, 7.
- Skills: 49 `SKILL.md` files under `config/skills`; descriptions matched for "use when / use for / when the user / run when" (29 hits). `research`, `handoff`, `verify` read for brief and hand-back elements.
- Settings: `jq` over `~/.claude/settings.json` for `permissions`, `sandbox`, `hooks`, `statusLine`, `enabledPlugins`. No secrets read.
- Correction to the chat review of 2026-10-04: it called `py-rules`/`shell-rules` "MUST-heavy"; they contain no capital MUST. Their strong word is "Never".
- Correction, same day: row 2.6 first said 29 of 49 descriptions had a "when". The regex missed "Use to …", a "Use when" on a second YAML line, "Load before …" and "… before you claim completion". Read by hand: of the 20 without a match, 14 are user-only and the other 6 (`decision-review`, `humanizer`, `verify`, `py-rules`, `shell-rules`, `ts-rules`) already say when. No skill was changed.
