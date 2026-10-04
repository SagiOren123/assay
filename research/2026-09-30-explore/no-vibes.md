# waitdeadai/no-vibes

2 stars, Apache-2.0, last push 2026-05-18. One bash file (`no-vibes.sh`, 529 lines, needs only jq) plus `lib/packs.sh` and `packs/*.txt`. Cloned to `repos/no-vibes`.

- **What it is**: a hook that blocks the turn with exit 2. It fires when the last assistant message uses a positive closeout word (`done|ready|passed|fixed|completed|…`) and either (a) also says verification was missing or failed, or (b) cites no evidence. Evidence means `Commands run: \`<binary>…\``, a backticked command in the last 240 characters next to "ran/output/passed…", `Verification: passed`, or files inspected (read-only turns only). The block message on stderr gives a repair template (`Status: partial / Verification: not run because … / Next step: …`). The same script also runs on:
  - PreToolUse(Bash): blocks destructive commands from `packs/destructive/*`.
  - PreToolUse(Write): blocks writes to `.env`, `secrets/`, and `.claude/settings.local.json`.
  - TaskCreated: requires ownership or scope text.
  - TaskCompleted: requires evidence.
- **Adds to / replaces**: adds an out-of-band check to the prompt-only discipline:
  - `~/.claude/rules/failure-evidence.md` (source `custom/rules/failure-evidence.md`)
  - `~/.claude/rules/engineering-discipline.md` §4
  - the on-demand `verify` skill

  It replaces none of them. Nothing in `~/.claude/settings.json` hooks a Stop event today. The destructive-Bash branch duplicates `permissions.defaultMode: auto`, the reason `dcg` was withdrawn in TOOLS.md §9. The `.env` and secrets branch is new, but low-value in this repo.
- **Verdict**: **trial**. The mechanism is cheap and deterministic, but it matches on vocabulary only. Its own README says it catches the claim, not missing work.
  - **False-block risk is high here.** `information-report.md` asks for telegraphic replies ("Done. X updated.") with no `Commands run:` line.
  - **The two contracts don't match.** `failure-evidence.md` uses a `Failed/Observed/Unknown/Next` shape that the no-vibes evidence regexes don't recognize: only `Verification:`, `tests:` and similar count.
  - **It is stale and thinly used**: 2 stars, no push since May.
- **Proposed changes** (proposals only):
  1. **Trial table**: revise the existing "False-success closeouts (§9)" row (below).
  2. **Wire Stop and SubagentStop only.** The script branches on `hook_event_name`, so unwired events never fire. That skips the destructive, secret-path and Task branches, which are redundant with `auto` mode.
  3. **Only if the trial wins**: add a row to `config/claude/hooks.yaml` (`name: no-vibes.sh`, `source: repos/no-vibes/no-vibes.sh`, `installed: true`). Wire Stop and SubagentStop manually in `settings.json`, the same way as `ssot-guard.sh`. If `failure-evidence.md` keeps its shape, add one line to it: "close with `Verification: <passed|not run because …>`". That way both contracts accept the same closeout, and a single source defines the format.
- **Trial matchup**:
  - **Arms**: none · `no-vibes` (Stop/SubagentStop only).
  - **Question**: does it catch false-success closeouts that `failure-evidence.md` and `verify` let through, without blocking honest terse replies?
  - **Measure**:
    - *Phase 1*: offline replay. Pipe `{hook_event_name:"Stop", last_assistant_message}` built from the final assistant turns in `~/.claude/projects/*.jsonl` into the script. No live install. Hand-label each turn as true catch or false block.
    - *Phase 2*: live, only if phase 1 precision is ≥ 0.8. Count extra turns and tokens caused by the block-and-repair loop.
  - **Unverified**: that this Claude Code build sends `last_assistant_message` in the Stop hook input. The script exits 0 silently when the field is empty.
- **Sources**:
  - `repos/no-vibes/no-vibes.sh` (Stop branch lines 510–527; evidence regexes 356–409)
  - `repos/no-vibes/hooks/hooks.json`, `repos/no-vibes/settings.example.json`
  - https://github.com/waitdeadai/no-vibes (README, RECEIPTS.md)
  - `research/github-repo-scan/README.md` trial table; `research/github-repo-scan/TOOLS.md` §9
