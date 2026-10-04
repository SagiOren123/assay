# 199-biotechnologies/claude-deep-research-skill

1.2k stars, no license file seen, last push **2026-04-11** (stale for 5+ months). Cloned to `repos/claude-deep-research-skill` (14 code files, no codegraph).

- **What it is**: a `deep-research` skill (108-line `SKILL.md` plus 6 reference docs).
  - **Pipeline**: an 8-phase run (scope → plan → retrieve → triangulate → synthesize → critique → refine → package) in quick, standard, deep and ultradeep modes (2–45 min).
  - **Evidence store**: JSONL files (`sources`, `evidence`, `claims`) with schemas, plus stdlib-Python validators (`validate_report.py`, `verify_citations.py` using DOI lookup, `verify_claim_support.py`).
  - **Output**: a "McKinsey" HTML or PDF report written to `~/Documents/<Topic>_Research_<date>/`. Search can use an optional `search-cli` (Brave, Serper, Exa and others, which need API keys).
- **Adds to / replaces**:
  - It would compete with `research` (mattpocock, installed; 12-line `~/.claude/skills/research/SKILL.md`), which uses a background agent and writes one cited Markdown file under the repo's convention.
  - It conflicts with how `research/` works here. The output goes outside the repo, and the report shape is fixed (exec summary of 200–400 words, at least 10 sources, 4–8 findings of 600–2,000 words each).
  - The claim ledger and support check (`claims.jsonl`, `verify_claim_support.py`) do what `custom/skills/receipts` does (`installed: false`), but in code.
- **Verdict**: **skip**. This confirms the §13 "passed". It is a heavy fixed-format report generator that writes outside the repo and has gone stale. The §13 trial already covers the "is `research` deep enough" question with `hyperresearch`.
- **Proposed changes** (proposals only):
  1. None to config.
  2. **Remove the clone** `repos/claude-deep-research-skill`. The only idea worth keeping is claim-level support checking, and `receipts` already holds it.
- **Trial matchup**: n/a. The §13 row (`research` · `hyperresearch`) stands.
- **Sources**:
  - `repos/claude-deep-research-skill/SKILL.md`, `reference/quality-gates.md`, `requirements.txt`
  - `repos/claude-deep-research-skill/scripts/`, `schemas/`
  - https://github.com/199-biotechnologies/claude-deep-research-skill
