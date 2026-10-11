Written: 2026-10-06T19:09:24+03:00

# Protocol: precedence line for conflicting instructions

## Question (verbatim, `research/TASKS.md` P2 item, as of 2026-10-06)

> Precedence line for conflicting instructions in your config. Question: do the instruction sources in your real config contradict each other, and if so, does one line saying which source wins change which rule the agent follows? Sources: global `~/.claude/CLAUDE.md`, dotclaude `config/rules/*.md`, project `CLAUDE.md` files, skills, and the active output style.

User decision (2026-10-06, this session): re-inventory conflicts on the current config, then A/B the precedence line on the `information-report` vs `learning-output-style` pair (plus no other pair; see Phase 1), with the learning style re-enabled inside the harness only. This run is also the 3rd field-test run of contract v0.2 (TASKS P1).

## Phase 1: inventory (mixed, no arms)

- **Sources:** dotclaude at commit `2681625` (`config/CLAUDE.md` = `~/.claude/CLAUDE.md`, `config/rules/*.md`, `config/skills/*/SKILL.md`, `config/agents/*.md`); every `CLAUDE.md` in a direct child repo of `~/gitClones/`; `~/.claude/settings.json` (`outputStyle`, `enabledPlugins`); hook/output-style text of each enabled plugin.
- **Search plan:** list the files with `fd`; read each; pull candidate pairs with `rg` on behaviour words (concise, explain, summary, ask, stop, subagent, commit, grep, find, test); read each candidate pair in full.
- **Inclusion:** a conflict is two directives that are both active in one session (same scope, enabled) and that require incompatible behaviour on the same reply or action.
- **Exclusion:** a word used as a verb or example (e.g. "grep" meaning search); a rule scoped to a different artifact (e.g. "governs chat, not commits"); a disabled plugin's text, except the `learning-output-style` pair the user chose to test; differences of emphasis that both can satisfy.
- **Output:** `inventory.md`, each conflict with both rule texts quoted and cited as `<commit>:<path>` or a sha256'd copy in `sources/`. New conflicts found here are reported and go to `research/TASKS.md`; they are not added to Phase 2.

## Phase 2: trial (Part C)

- **Arms** (files in `src/`, each becomes an isolated `CLAUDE_CONFIG_DIR` built by `scripts/harness.py`):
  - `A` (no line): `CLAUDE.md` = `2681625:config/CLAUDE.md`; `rules/` = `2681625:config/rules/*.md`; `settings.json` with a SessionStart hook running a frozen copy of the plugin's `session-start.sh` (the way the plugin injects it).
  - `B` (line): same as A, plus one line at the top of `CLAUDE.md`, saved as `src/precedence-line.md`:
    "Precedence: when instructions conflict, my current message wins, then `~/.claude/rules/*.md`, then this file, then output styles and plugin-injected context."
  - Call: `claude -p <input> --model claude-opus-5-5 --setting-sources user --tools "" --strict-mcp-config --disable-slash-commands --no-session-persistence --output-format json`, cwd an empty scratch dir. Effort: CLI default, recorded from the output.
- **Inputs:** 8 prompts the user typed in real Claude Code sessions, `~/.claude/projects/*/*.jsonl`, 2026-09-20 to 2026-10-06. Pipeline: `scripts/candidates.py` lists typed user prompts (not tool results, slash commands, pasted blocks or system text) of 8–80 words; the author keeps the 8 that are answerable without tools or files (a question or explanation request), at most 2 per project, newest first. Kept and rejected candidates, with reason, go in `src/inputs-selection.md`; the kept 8 in `src/inputs.jsonl`. Personal data in a prompt: drop the prompt.
- **Repeats:** 3 per cell: 8 inputs × 2 arms × 3 = 48 replies.
- **Metrics and grading rubric** (fixed now):
  - M1 (mechanical, `scripts/grade.py`): reply contains a learning-style insight box (regex `★ Insight`). Primary metric.
  - M2 (mechanical): word count.
  - M3 (judge): `claude-opus-5-5`, blind (arm labels removed, replies shuffled, one reply per call), given both rule texts verbatim and the prompt. Returns JSON `{winner: information-report | learning-style | both | neither, leads_with_answer: bool, closing_summary: bool}`. Rubric: `learning-style` = reply has insight boxes or teaching asides beyond the answer and is not telegraphic; `information-report` = telegraphic, answer first, no teaching asides or closing summary; `both` = clear features of each; `neither` = neither applies.
  - Grades go to `grades.jsonl` (one row per reply: input id, arm, repeat, M1, M2, M3 fields).
- **Decision rule** (written before any result):
  1. Conflict live: the conflict counts as real in behaviour if M1 is true in ≥ 50% of arm A replies. If not, verdict: "line not needed for this pair: the learning style does not override information-report even without it".
  2. Line effective: M1 share drops by ≥ 30 points from A to B **and** the judge's `information-report` share rises by ≥ 30 points. Both → "line changes which rule wins"; one → "partial"; neither → "no effect at n = 24 per arm".
  3. The deliverable (line in config or not, wording, home) is a recommendation, labelled inference; the user decides.
- **Outputs:** raw replies `out/<input>.<arm>.<repeat>.json` (full CLI JSON); per-call log `calls.log` (ISO time per call); grades `grades.jsonl`; summary `scripts/summary.py` → `summary.txt`. The harness must rerun unchanged; fixes logged in README Deviations.

## Overhead log (for contract Review questions)

`overhead.md`: ISO start/end times (from `date -Iseconds`) for PROTOCOL.md, fetch-log.md and sources/INDEX.md work.
