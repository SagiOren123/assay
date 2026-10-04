# sopaco/terrain

249★ · Rust (+ Tauri desktop app, `@terrain-ai/cli` on npm) · MIT · README-level only (not cloned).

- **What it is**
  - An "agent-ready environment" manager. It scans a repo and writes `.terrain/` containing:
    - `agent/context.md` (≤14 KiB, LLM-made)
    - `agent/repomix.md` (source pack)
    - `human/` C4 docs made through an ACP agent
    - freshness scores
  - Adds DeepWiki Q&A and a 4-phase SDD workflow.
  - `terrain env apply` installs **CodeGraph, RTK, preset Skills and managed `AGENTS.md` snippets**.
  - It is the successor to Litho / `deepwiki-rs`.
- **Adds to / replaces**
  - Wraps tools you already chose or rejected: `codegraph` (in use) and RTK (rejected in the 09-29 trial at ≤3% savings).
  - Its generated-docs layer overlaps `graphify` (`~/.claude/skills/graphify`) and TOOLS.md §1's starred `deepwiki-rs`.
  - Managed `AGENTS.md` snippets would compete with `custom/CLAUDE.md` as a second source of truth.
- **Verdict**: **skip**. It is a young (249★) all-in-one app that installs what you already run, plus RTK, which you rejected. It adds an LLM-generated doc layer, and its own trust order ranks that layer below code and CodeGraph.
- **Proposed changes** (propose only)
  - `research/github-repo-scan/TOOLS.md` §1 "You also star" line: annotate `deepwiki-rs` as "superseded by `sopaco/terrain` (Litho successor; bundles codegraph + RTK). Skip both."
  - No config, `REPOS.md` or trial change.
- **Sources**
  - https://github.com/sopaco/terrain README (§What is Terrain, §Agent tooling, §Ecosystem, §From Litho to Terrain)
  - `research/2026-09-29-practicality-trial/README.md` (rtk verdict)
