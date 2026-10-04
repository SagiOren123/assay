# govctl-org/govctl

272 stars, MIT, last push 2026-09-27. A Rust CLI (`cargo install govctl`) with 1,197 files in the tree. **Not cloned**: I read the README and `.claude/` through `gh api`.

- **What it is**: governance as code. RFCs, clauses, ADRs, work items, verification guards, and conformance cases live as TOML in `gov/`, managed through a CLI that agents can drive. `govctl agent install claude` adds:
  - **Skills**: `discuss`, `gov`, `quick`, `commit`, `spec`, `migrate`, `adr-writer`, `rfc-writer`, `wi-writer`, `guard-writer`, `decision-analysis`
  - **Agents**: four reviewers
  - **Hooks** (`.claude/hooks/claude.json`): `SessionStart` → `govctl agent hook session-start`; `PreToolUse(Edit|Write)` → `govctl agent hook pre-tool-use`, which only advises against editing governance artifacts directly
- **Adds to / replaces**: it competes with the spec chain already in use: `grilling` → `to-spec` → `to-tickets`, plus `domain-modeling` for ADRs (TOOLS.md §11). Its "guards" are completion commands run per work item; locally that job belongs to `verify` and `engineering-discipline.md` §4. Its advisory Edit/Write hook has the same shape as `~/.claude/hooks/ssot-guard.sh`. Almost every skill calls the `govctl` binary, so nothing can be lifted out on its own.
- **Verdict**: **skip**. It is a heavy, team-oriented process with a Rust toolchain dependency. It duplicates the lighter spec and ADR skills you already run, and it sits in the same bucket as spec-kit, OpenSpec and BMAD, which §11 already passed on.
- **Proposed changes** (proposals only):
  1. **TOOLS.md §9**: remove govctl from "You also star" (text below). It is not a guard hook: its hooks add context and advice only.
  2. **TOOLS.md §11**: add govctl to the "Passed" line.
  3. **Optional, reference only**: `.claude/skills/decision-analysis/SKILL.md` (premortem, then backcast, then Go / No-Go / Conditional Go). It is the one standalone piece and needs no binary. If `council` or `grilling` ever lacks a premortem step, crib from it. Its rules for `guard-writer` also map to `verify`: put a check in project defaults only when it's fast and needed everywhere, and treat repeated waivers as a sign of wrong scope. No change now.
- **Trial matchup**: n/a.
- **Sources**:
  - https://github.com/govctl-org/govctl (README)
  - `gh api repos/govctl-org/govctl/contents/.claude/hooks/claude.json`
  - `.claude/skills/decision-analysis/SKILL.md`
  - `.claude/skills/guard-writer/SKILL.md`
