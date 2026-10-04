# addyosmani/agent-skills

100k stars, MIT, last push 2026-09-26. The clone at `repos/agent-skills` is current (`2686b62`) and not listed in `REPOS.md` (the line is commented out). 25 skills, 4 persona agents, 9 commands, 3 hook sets, and a 3-tier eval harness.

- **What it is**: a skill pack for the whole lifecycle (spec, plan, build, test, review, ship). Most of it restates what `mattpocock/skills` and `engineering-discipline.md` already cover. Three pieces are different:
  - **`constraint-driven-development`**: writes the quality bar to `CONSTRAINTS.md` and checks the diff for moves that lower it: new `# type: ignore` or `# noqa`, `.skip`, deleted assertions, stubs, lowered thresholds. `references/floor-guard.md` has a deterministic guard with defined exit codes (0 clean, 1 violation, 2 could not run).
  - **`doubt-driven-development`**: during the work, a fresh-context subagent is told to disprove a claim. It gets ARTIFACT and CONTRACT but not the claim. It stops after 3 cycles.
  - **`evals/`**: Tier 2 ranks each skill description with TF-IDF against sample prompts and flags near-collisions between descriptions (deterministic and free). Tier 3 runs `claude -p` behavioral evals. It also wires up `claude plugin eval` with and without the plugin.
- **Adds to / replaces**:
  - floor-guard adds to `verify` (installed) and `engineering-discipline.md` §4. It is the same kind of check as `waitdeadai/no-vibes` in the §9 trial row.
  - `doubt-driven-development` overlaps `custom/skills/cold-warm-review` (`installed: false`) and `council` (installed). What it adds: the reviewer never sees the claim, and it runs during the work, not only before shipping.
  - The Tier-2 description-collision check fills a gap in `custom/skills/catalog/tooling/catalog.test.ts`, which checks filing but not trigger overlap between installed descriptions. It is also an evaluator for §8, next to `SkillOpt` and `skill-up`.
  - Everything else (`test-driven-development`, `code-review-and-quality`, `spec-driven-development`, `interview-me`, `planning-and-task-breakdown`, and others) duplicates installed skills (`code-review`, `to-spec`, `to-tickets`, `grilling`, `verify`).
- **Verdict**: **trial** for floor-guard. **Reference** for the rest. The pack as a whole is still skipped. One deterministic "bar-lowering" check is the only part that does something nothing installed does.
- **Proposed changes** (proposals only):
  1. `REPOS.md`: move `agent-skills` from commented-out to the "reference clones" block, with a note: `floor-guard + evals reference; no tracker rows`.
  2. `research/github-repo-scan/README.md` trial table: add floor-guard as an arm of the §9 row (below).
  3. Idea for `writing-amazing-skills/REVIEW.md` or `catalog.test.ts`: a description-collision check across `installed: true` rows, based on `evals/README.md` Tier 2. Port the idea; don't run their `node scripts/run-evals.js`.
  4. `custom/skills/cold-warm-review`: consider borrowing the "don't pass the claim to the reviewer" rule, and edit only there. No new skill.
- **Trial matchup**: extend the §9 row.
  - **Arms**: none · `no-vibes` (Stop hook) · floor-guard ported to shell/Python (diff scan).
  - **Question**: does a diff-scoped scan for lowered bars catch false-success closeouts that `verify` misses?
  - **Measure**: catches vs false blocks on real closeouts.
- **Sources**:
  - `repos/agent-skills/skills/constraint-driven-development/SKILL.md` and `references/floor-guard.md`
  - `repos/agent-skills/skills/doubt-driven-development/SKILL.md`
  - `repos/agent-skills/evals/README.md`
  - https://github.com/addyosmani/agent-skills
