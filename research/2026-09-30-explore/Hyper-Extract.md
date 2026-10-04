# yifanfeng97/Hyper-Extract

4.1k★ · Python · license NOASSERTION · README-level only (not cloned).

- **What it is**
  - A CLI (`he`, installed with `uv tool install hyperextract`) that turns documents into structured knowledge using LLM extraction.
  - Output forms: graphs, hypergraphs, and spatio-temporal "knowledge abstracts" driven by templates.
  - Needs an LLM **and** an embedder provider. Anthropic is LLM-only, so it must be paired with an OpenAI or local vLLM embedder.
  - Optional `he-mcp` stdio server (read/export only): `search`, `ask` (RAG), and `export_obsidian` / `graphml` / `jsonld` / `cypher`.
- **Adds to / replaces**
  - Overlaps `graphify` (`~/.claude/skills/graphify`), which is already your route for non-code corpora (docs, papers, images).
  - graphify runs through Claude with no extra API keys, while Hyper-Extract adds two paid or self-hosted providers.
  - The `export_obsidian` feature touches TOOLS.md §15 (Obsidian), but `save-session` already writes the vault.
- **Verdict**: **skip**. It covers the same doc→graph job as graphify, costs extra provider keys, and the license is unclear (NOASSERTION).
- **Proposed changes**: none. Optionally add a one-line mention under TOOLS.md §1 or §14 as "doc→hypergraph extractor; overlaps graphify, needs its own LLM+embedder keys".
- **Sources**
  - https://github.com/yifanfeng97/Hyper-Extract README (§Quick Start, §Providers, §MCP Server)
  - `~/.claude/CLAUDE.md` (codegraph vs graphify routing)
