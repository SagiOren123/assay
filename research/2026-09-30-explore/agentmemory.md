# rohitg00/agentmemory

29.0k★ · TypeScript · Apache-2.0 · README-level only (not cloned).

- **What it is**
  - A persistent memory server for coding agents, built on the pinned `iii` engine (v0.22.1).
  - Surface: 54 MCP tools, 12 Claude Code hooks, 17 skills (`npx skills add`), a viewer, and a REST API on 4 local ports (3111–3113, 49134).
  - Recall is BM25 when keyless and hybrid with `EMBEDDING_PROVIDER=local` (MiniLM).
  - `import-jsonl` backfills `~/.claude/projects/*.jsonl`.
- **Adds to / replaces**
  - §2 memory: nothing, because memory is deliberately off (`autoMemoryEnabled: false`; `continuous-learning-v2`, `remember` and `knowledge-ops` set to `installed: false` on 09-29).
  - §20 recall: it overlaps `ctx` and the `rg`-over-JSONL baseline.
  - `custom/skills/save-session` stays the chosen-capture path.
- **Verdict**: **skip**. It reverses the 09-29 memory-off decision and brings a daemon, 4 ports, 12 hooks and 54 tools. Its own coding-agent benchmark barely beats grep: R@5 1.000 vs grep 0.967, P@5 0.240 vs 0.227.
- **Two findings worth keeping**
  1. Its benchmark supports your §20 plan: plain grep over transcripts is a near-ceiling baseline on coding-session recall.
  2. **Retention gap.** Claude Code's `cleanupPeriodDays` (default 30) deletes old JSONL. `~/.claude/settings.json` does not set it, and the oldest transcript on disk is 2026-08-31, exactly 30 days back. Any §20 recall (`rg` or `ctx`) only sees one month.
- **Proposed changes** (propose only)
  - `~/.claude/settings.json`: add `"cleanupPeriodDays": 365` (or larger), so the §20 baseline has history to search. Apply it via `update-config` and your own approval.
  - `research/github-repo-scan/TOOLS.md` §2 table, row `agentmemory`: change "starred" to "starred; daemon + 12 hooks + 54 tools; own bench ≈ grep (R@5 1.00 vs 0.97). Skip while memory is off".
  - `research/github-repo-scan/TOOLS.md` §20 "Applied 09-29 / Baseline": append "Transcripts are kept only `cleanupPeriodDays` (default 30); raise it or the baseline covers one month."
- **Trial matchup**: none. If wanted, the §20 row could take `agentmemory import-jsonl` (keyless BM25) as an extra arm, but it adds nothing grep lacks by its own numbers.
- **Sources**
  - https://github.com/rohitg00/agentmemory README (§Install, §Benchmarks lines 275–317, `import-jsonl` lines 556–568)
  - `~/.claude/settings.json`, `find ~/.claude/projects -name '*.jsonl'` (230 files, oldest 2026-08-31)
  - `research/github-repo-scan/TOOLS.md` §2, §20
