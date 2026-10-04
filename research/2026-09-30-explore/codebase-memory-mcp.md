# DeusData/codebase-memory-mcp

45.5k★ · C · MIT · v0.11.0 · clone `80eb92a` (2026-09-29), 766 code files, codegraph-indexed.

- **What it is**
  - Single static C binary, MCP server with 17 tools. Tree-sitter over 158–162 languages, plus "Hybrid LSP" type resolution for about 10 languages.
  - SQLite graph kept in `~/.cache/codebase-memory-mcp/`, background watcher for auto-sync, 3D UI on `:9749`.
  - `search_graph` combines structural, BM25 (FTS5) and a `semantic_query` mode.
  - Semantic here is not a neural model at query time. It uses **static per-token vectors** distilled from `nomic-embed-code` (40,856 tokens × 768d int8, 31 MB, compiled in) plus 11 algorithmic signals (`src/semantic/semantic.h`, `vendored/nomic/code_vectors.h`). No Ollama, no API key.
  - Extras: `detect_changes` (diff → blast radius), dead code, Cypher-like `query_graph`, `manage_adr`, cross-repo edges.
- **Adds to / replaces**
  - Same job as `codegraph` (MCP `mcp__codegraph__*` + the `codegraph prompt-hook` UserPromptSubmit hook in `~/.claude/settings.json`).
  - Its Claude Code integration mirrors codegraph's hook: a non-blocking `PreToolUse` on Grep/Glob/Bash injects matching symbols, `PostToolUse` on Read adds coverage, and `SessionStart`/`SubagentStart` add context (README §Sessions).
  - Unlike SocratiCode/grepai it needs no Ollama/Qdrant, so it is the only "graph + semantic in one tool" candidate that will actually index inside the harness. On 09-29, grepai stopped at 51% and SocratiCode never indexed.
- **Verdict**: **trial**. It is a real consolidation candidate for §1's open question, but codegraph already scores 0.937 and is used 18/18, so it must win on cost at equal quality.
- **Cautions**
  - Its `install` writes MCP entries, skills, 3 agents, hooks and instructions into about 45 client surfaces, including `~/.claude.json` and Cursor. That would drift from the catalog's single-source setup.
  - Any use must be `--skip-config` plus a manual `.mcp.json` entry.
  - It runs a per-account coordination daemon.
- **Proposed changes** (propose only)
  - `research/github-repo-scan/README.md` trial table, §1 row: add arm `codebase-memory-mcp` (MCP only, `--skip-config`, manual `mcp/cbm.json` in the isolated cfg; hooks off so it is comparable with the `free/` arms).
  - `research/github-repo-scan/TOOLS.md` §1 table, "Against yours" cell: change "starred; same shape as codegraph" to "starred; same shape as codegraph **plus built-in static-embedding semantic search, no Ollama**; trial arm".
  - Arch install path if adopted: `yay -S codebase-memory-mcp-bin`. No `config/` row, since it's an MCP binary like codegraph. A `REPOS.md` reference-clone comment like codegraph's.
- **Trial matchup**
  - Arms: `free/codegraph` (control), `free/cbm`, `first/cbm`, reusing the 09-29 §1 prompts and corpus (`~/gitClones/bench-corpus/trial-0929/`).
  - Question: does cbm match codegraph's quality at lower cost, and does `semantic_query` get used or help on the meaning-style questions?
  - Measure: score, $, tool calls, used-own and own-first, index time on the corpus, and the count of `semantic_query` calls.
- **Sources**
  - https://github.com/DeusData/codebase-memory-mcp (README §Quick Start, §Multi-Agent Support, §MCP Tools, §AUR)
  - `repos/codebase-memory-mcp/src/semantic/semantic.h`, `vendored/nomic/{code_vectors.h,NOTICE}`, `src/mcp/mcp.c:485`, `docs/MEASURING_SAVINGS.md`
  - arXiv 2603.27277 (the authors' own eval: 83% quality, 10× fewer tokens than file-by-file; no codegraph baseline)
  - `research/2026-09-29-practicality-trial/README.md` §1
