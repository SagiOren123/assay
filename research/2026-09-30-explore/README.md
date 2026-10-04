# Repo exploration — 2026-09-30

Status: done

Catalog fit (What / Replaces / Verdict). Craft arch/perf harvest is a separate campaign: [`../2026-09-30-arch-perf-explore/`](../2026-09-30-arch-perf-explore/).

A deep dive into 19 starred repos, looking for additions to or updates of this catalog.
The results are 3 trial, 4 reference and 12 skip.
Findings only: nothing in `config/` or `custom/` changes until each proposal below is approved.

- **Trial** matchups are in the [practicality-trial table](../2026-10-01-github-repo-scan/README.md#pending--practicality-trial-separate-task).
- **`TOOLS.md` notes** are revised in place and marked **Update 09-30** in §1, §2, §5, §8, §9, §11, §16 and §20.
- **Clones** kept for trials are under `# exploring` in `REPOS.md` (`dotclaude/REPOS.md`, outside this repo). Clones of skipped repos were removed.

## Index

| Repo | Verdict | Why |
|---|---|---|
| [DeusData/codebase-memory-mcp](codebase-memory-mcp.md) | trial → **no** (09-30 trial: 0/18 unprompted use, semantic never called) | the only semantic code-intelligence arm that needs no Ollama or Qdrant; its semantic search uses static vectors; use `--skip-config` |
| [waitdeadai/no-vibes](no-vibes.md) | trial → **no** (precision 0.10) | cheap Stop hook, but its regexes may block terse honest replies; replay offline first |
| [petergyang/no-ai-slop](no-ai-slop.md) | trial → **no** (no skill still wins) | 97 lines vs `humanizer`'s 397, with a detect-only mode |
| [addyosmani/agent-skills](agent-skills.md) | floor-guard trial → **no**; reference | the rest of the pack duplicates installed skills |
| [ciembor/agent-rules-books](agent-rules-books.md) | reference | your custom copies are still in sync with upstream |
| [microsoft/SkillOpt](SkillOpt.md) | reference | too little telemetry yet (2 rows); `adopt` writes synced copies |
| [BayramAnnakov/claude-reflect](claude-reflect.md) | reference | writes to deployed copies of `custom/`; borrow its idea of mining corrections from transcripts |
| [openprose/prose](prose.md) | reference | young DSL for recurring agent jobs; you run no such jobs |
| [govctl-org/govctl](govctl.md) | skip | heavy governance CLI; duplicates grilling → to-spec → to-tickets |
| [rohitg00/agentmemory](agentmemory.md) | skip | memory is off by decision; by its own benchmark it roughly ties grep |
| [semantica-agi/semantica](semantica.md) | skip | enterprise knowledge-graph platform, not session memory |
| [sopaco/terrain](terrain.md) | skip | bundles codegraph and RTK (already rejected) |
| [RyanCodrai/turbovec](turbovec.md) | skip | vector-index library |
| [yifanfeng97/Hyper-Extract](Hyper-Extract.md) | skip | overlaps graphify; needs its own LLM and embedding keys |
| [sickn33/agentic-awesome-skills](agentic-awesome-skills.md) | skip | 2.6k mirrored skills chosen at runtime; the opposite of a curated catalog |
| [199-biotechnologies/claude-deep-research-skill](claude-deep-research-skill.md) | skip | rigid report generator; its claims ledger is already covered by `receipts` |
| [VectorSpaceLab/AREX-Skill](AREX-Skill.md) | skip | ML-research skill library, outside your stack |
| [Mathews-Tom/Agentic-Design-Patterns](Agentic-Design-Patterns.md) | skip | third-party dump of a book; feeds no config |
| [google-research/envharness](envharness.md) | skip | code for a research paper; nothing installable |

## Proposed changes — awaiting approval

1. **Applied 09-30.** **`~/.claude/settings.json`:** add `"cleanupPeriodDays": 365`. Transcripts are deleted after 30 days, and the oldest on disk is 2026-08-31. That limits every history-recall option, and the no-vibes replay, to one month.
2. **Applied 09-30.** **`custom/skills/refactoring-pass/reference.md` and `legacy-code-changes/reference.md`:** line 3 links to `tree/master`, but upstream's default branch is `main`. Change it to `tree/main`.
3. **`catalog.test.ts` or `writing-amazing-skills/REVIEW.md`:** borrow the Tier-2 check from `agent-skills`' `evals/README.md`, which flags two skill descriptions that would trigger on the same prompts.
4. **`custom/skills/cold-warm-review`:** borrow `agent-skills`' rule that the reviewer never sees the claim being checked.
5. **Applied 09-30.** **`config/skills/agent-orchestration.yaml`:** `open-prose` row added with `installed: false`; `repos/prose` kept to feed it.
6. **If a trial wins:**
   - no-vibes: add a `config/claude/hooks.yaml` row, wire Stop and SubagentStop in `settings.json`, and add a `Verification:` closeout line to `custom/rules/failure-evidence.md`.
   - no-ai-slop: add a `content-writing.yaml` row, then drop `humanizer`.
   - codebase-memory-mcp: add a manual MCP entry (install on Arch with `yay -S codebase-memory-mcp-bin`).
7. **`research/github-repo-scan/already-starred.md`:** update the descriptions of `envharness` and `prose` to match the verdicts above.
