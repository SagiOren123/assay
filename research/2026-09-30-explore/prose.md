# openprose/prose

- **What it is**: OpenProse — a declarative Markdown "language" for standing AI jobs. `*.prose.md` contracts (`kind: responsibility|function|gateway|pattern|test`) declare `### Maintains` / `### Requires` / `### Continuity`; "Forme" auto-wires them by facet subscription; optional imperative ProseScript for `### Execution`. Ships as a single Claude Code skill (`skills/open-prose`, v0.18.0, runtime_contract 2) plus `.claude-plugin/` marketplace+plugin manifests; the agent session itself "embodies the VM" (`prose run <file>`). Standing/serve mode needs the separate alpha harness `openprose/reactor`. MIT, 1.76k stars, pushed 2026-09-15.
- **Size**: 451 files, 22 TS/JS (CLI/tests), 216 Markdown files under `skills/`; top-level skill docs ≈5.3k lines. SKILL.md itself routes lazily ("First 90 Seconds" table), so context cost is on activation only.
- **Adds to / replaces**: overlaps `config/skills/agent-orchestration.yaml` rows — `team-agent-orchestration`, `parallel-execution-optimizer` (installed), `dynamic-workflow-mode`, `ralph`/`ralplan` (off) — and the built-in `/schedule` + `/loop` for recurring jobs. Replaces nothing: it is a new authoring paradigm (declare desired state; reconciler reruns on input-fingerprint change), not another runner. TOOLS.md §12 already says "you star six runners; that is enough".
- **Verdict**: reference — interesting idea (fingerprint-gated reconciliation of agent work, contracts as files), but the self-described "young, use with caution" language had a breaking v0.14→v2 overhaul, no benchmarks yet, and a heavy skill surface with no current use case in this catalog (no standing multi-agent jobs today).
- **Proposed changes** (propose only):
  - `config/skills/agent-orchestration.yaml`: add row `name: "open-prose"`, `description: "Declarative Markdown contracts (.prose.md) for standing multi-agent jobs; session embodies the VM"`, `installed: false`, `source: "repos/prose/skills/open-prose"`, `path: "skills/open-prose"` — only if you want it discoverable; otherwise skip the row and delete the clone.
  - `REPOS.md`: add `openprose/prose` → `repos/prose` (only if the row above is added).
  - `research/github-repo-scan/already-starred.md`: fill verdict column for the prose row: "reference — declarative agent-job DSL skill; no standing jobs to run".
  - TOOLS.md §12 (for the owner to apply): one line under the §12 update noting prose as a paradigm, not a runner; passed.
- **Trial matchup**: n/a. (If ever revisited: arms = `open-prose` contract vs `/schedule` routine + plain prompt; question = does fingerprint-gated rerun save tokens on a recurring digest job; measure = tokens/run and skipped runs over a week.)
- **Sources**:
  - https://github.com/openprose/prose (README)
  - repos/prose/skills/open-prose/SKILL.md
  - repos/prose/.claude-plugin/plugin.json, marketplace.json
  - repos/prose/skills/open-prose/examples/ (30 example contracts)
  - https://github.com/openprose/reactor (reference harness, alpha)
