# Phase 1: conflict inventory (2026-10-06)

Scope (PROTOCOL Phase 1): dotclaude `2681625` (`config/CLAUDE.md`, 6 rules, 2 agents, 32 skills, `config/plugins/prompt` skills); `assay/CLAUDE.md`, `dotclaude/CLAUDE.md`, `codegraph-scip/CLAUDE.md` + its `@AGENTS.md`; `~/.claude/settings.json`. Live dotclaude `config/` = `2681625` (`git diff --stat 2681625 -- config` empty). `outputStyle: null`; only enabled plugin: `prompt@dotclaude` (skills only, all `disable-model-invocation: true`). Sweep: `rg` on summary/concise/explain/ask/confirm/subagent/delegate/commit/always/never/must → 612 lines (`fetch-log.md`); filtered to reply-format, ask/stop, delegation and commit directives, each candidate read in full.

## Conflicts kept

| # | Rule 1 | Rule 2 | Active together when | Kept because |
|---|---|---|---|---|
| C1 | `information-report.md` l.3, l.6: "be extremely concise. Sacrifice grammar for concision." / "Fragments and bullets over paragraphs." [P: `2681625:config/rules/information-report.md`] | learning-output-style SessionStart context: "provide educational insights … `★ Insight` … [2-3 key educational points]"; "Be clear and educational, providing helpful explanations" [P: `sources/learning-output-style.session-start.sh`] | plugin enabled (disabled in settings since 2026-10-06) | user's chosen test pair; Phase 2 |
| C2 | `information-report.md` l.6 (as above) | `prompt:levels` SKILL.md l.10: "one sentence …, one paragraph a practitioner would nod at, then the full detail an expert would check" [P: `2681625:config/plugins/prompt/skills/levels/SKILL.md`] | user types `/prompt:levels` | latent: user-invoked, so the user's request arguably wins already; no rule says so. Not in Phase 2 (PROTOCOL) → TASKS |

## Candidates excluded

| Candidate | Why excluded (PROTOCOL criterion) |
|---|---|
| `implement` SKILL.md l.15 "Commit your work to the current branch." vs `assay/CLAUDE.md` l.3 "commit only when the user says" | `implement` is `disable-model-invocation: true`: it runs only when the user types it, which is the user saying so; compatible |
| `codegraph-scip/AGENTS.md` l.239/256/268 auto-commit + push | done by the CI Release workflow, not the agent; l.249 "Don't proactively commit a version bump" agrees with the global rules |
| `grilling` l.26 "dispatch a sub-agent" vs "don't spawn agents unless asked" | the second is Claude Code's system prompt, not the user's config (out of scope); within config, `delegation.md` sets how, not whether |
| `engineering-discipline.md` l.16 "keep going" vs l.17–18 "read the task back … and wait for go" | l.17 is a stated exception to l.16; both satisfiable |
| skill report formats (`decision-review`, `if-i-could-start-over`, `verify`) vs `information-report` | `information-report` l.3 excludes artifacts; `verify` l.30 "Prefer concise evidence summaries" agrees |
| `rg`/`fd` preference vs skills saying "grep"/"find" | verb use (exclusion criterion); same finding as 2026-10-04 inventory |
| `teach` (user-invoked) vs `information-report` | `rg` found no length or style directive in `teach/SKILL.md` |

Result: with the config as installed today there is **no live conflict** among always-on sources. C1 exists only when the learning style is re-enabled (S3 arms b/c of TASKS keep that possible); C2 only on an explicit user invocation.
