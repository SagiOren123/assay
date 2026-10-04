# microsoft/SkillOpt

17.9k stars, MIT, v0.2.0 on PyPI, last push 2026-09-05. Cloned to `repos/SkillOpt` (251 code files; `codegraph init` done, `.codegraph/` inside the clone).

- **What it is**: two things.
  - **SkillOpt** (`skillopt/`): a paper-grade trainer. On a *benchmark* it makes bounded add/delete/replace edits to one skill document and keeps an edit only if a held-out score improves. Output: `best_skill.md`.
  - **SkillOpt-Sleep** (`skillopt_sleep/` + `plugins/claude-code/`): a nightly job that harvests `~/.claude` transcripts, mines recurring tasks, replays them, gates candidate edits to `CLAUDE.md` or `SKILL.md`, and stages a proposal. It changes nothing until `/skillopt-sleep adopt`. A `SessionEnd` hook only appends to `~/.skillopt-sleep/session-end.log`. `/skillopt-sleep-handoff` answers model calls inside the session, so it needs no API key.
- **Adds to / replaces**:
  - It is the evaluator candidate in TOOLS.md §8, next to `skill-up` and `darwin-skill`, against `writing-amazing-skills` and the `skill-telemetry` hook.
  - Sleep's adopt step writes the live targets. `skill_resolver.py:121-160` searches `<project>/.claude/skills` and `~/.claude/skills`, and `cycle.py:709` writes `<project>/CLAUDE.md`. In this setup `~/.claude/skills/*` are **copies** synced from `custom/` and `repos/`, so an adopt would drift from the source. This is the same failure the `claude-reflect` note found. The explicit `skill_roots` config could point it at `custom/skills` instead (not verified end to end).
  - **Data boundary**: a real backend sends transcript excerpts to the provider. The README says outbound prompts are "not currently guaranteed to be secret-free".
- **Verdict**: **reference**. This confirms §8's "evaluators wait". `~/.claude/logs/skill-usage.jsonl` has 2 rows, so there is still nothing to optimize against. Sleep needs a recurring-task corpus and writes deployed copies, so it doesn't fit a sync-from-source catalog without reconfiguring.
- **Proposed changes** (proposals only):
  1. TOOLS.md §8: correct the "text-space skill optimizer" framing (text below). The part that fits a Claude Code user is SkillOpt-Sleep, and it has an adopt-writes-copies caveat.
  2. **Remove the clone** `repos/SkillOpt`, and its `.codegraph/` goes with it. Re-clone when telemetry has weeks of rows. The idea worth keeping now is its gate report format: per-task baseline → candidate, plus "rejected by gate" and "never reached gate" lists (`skillopt_sleep/cycle.py:300-407`). It is a model for any skill-eval write-up.
- **Trial matchup**: n/a now. When revisited: `writing-amazing-skills` REVIEW pass · SkillOpt-Sleep handoff dry-run on one skill, `skill_roots=custom/skills`, `--backend mock`, then handoff. Question: do its gated edits improve a skill a grader can measure? Measure: held-out task score, and diff size of the edits.
- **Sources**:
  - `repos/SkillOpt/README.md`, `docs/sleep/README.md`
  - `repos/SkillOpt/plugins/claude-code/README.md`, `hooks/hooks.json`, `hooks/on-session-end.sh`
  - `repos/SkillOpt/skillopt_sleep/skill_resolver.py`, `cycle.py`
  - https://github.com/microsoft/SkillOpt
