# sickn33/agentic-awesome-skills

47.1k stars, MIT, v18.10.0, pushed daily (last 2026-09-30). The repo is 225 MB. **Not cloned**: this is a README-level verdict.

- **What it is**: an aggregator of 2,602+ `SKILL.md` files mirrored from many upstreams, some of them paid hosted skills. It comes with:
  - an npm installer (`npx agentic-awesome-skills --path … --skills …`);
  - "AAS Core", a local MCP plus the `compose_stack` tool, which lets the agent search the catalog and "choose exact skills" (apply is experimental);
  - a `skills_index.json` "Stable Skills Manifest v1" with a JSON schema.
- **Adds to / replaces**:
  - It competes with the `catalog` skill and the YAML trackers (`config/skills/*.yaml`), which is TOOLS.md §5. The model is the opposite of yours: the agent picks at runtime from 2.6k skills, where you curate rows and hold them with `catalog.test.ts`.
  - The always-on MCP it needs cuts against the context minimalism noted in the 09-29 update (20 of 22 plugins off, 38 skills overridden off).
  - The skills themselves are mostly copies of upstreams you can track directly (for example `brainstorming` and `systematic-debugging` from superpowers).
- **Verdict**: **skip**. It installs an MCP to pick from thousands of mirrored skills, which is the opposite of a curated catalog. Anything worth taking should come from its original upstream.
- **Proposed changes** (proposals only):
  1. TOOLS.md §5: add it to the passed-over list (text below). Its `skills-index.v1` schema is at most a data point for the open "manifest standard" question, next to `microsoft/apm`.
  2. No tracker, `REPOS.md` or trial change.
- **Trial matchup**: n/a.
- **Sources**:
  - `gh api repos/sickn33/agentic-awesome-skills/readme` (sections "AAS Core", "Installation", "Stable Skills Manifest v1", "Credits & Sources")
  - https://github.com/sickn33/agentic-awesome-skills
