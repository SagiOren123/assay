---
repo: infiniflow/ragflow
url: https://github.com/infiniflow/ragflow
clone_path: research/2026-09-30-arch-perf-explore/clones/ragflow
sha: 9766c8c
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# ragflow — arch/perf craft note

## Method

**Scope:** agentic retrieve/search_chunks + embedding ingest trim — not full product. Shallow + codegraph.

## 1. Boundary

`searchExecutor.search` (`tool_executor.go:1080`) for retrieve/search_chunks. Ingest: `Embedder` + `embedChunks` / `Trim` (`tokenizer.go`, `embedder.go`).

## 2. Hot path

Tool call → cap queries (retrieve≤3, search_chunks≤2; raised for set direction) → claim-prefetch short-circuit → chunk search → `KB.Admit` into evidence pool with per-call `seen` dedup → `ToolOutcome` (status/reason/metrics/note). Embed: trim to model window → batch Encode; refuse wrong tokenizer asset (`limiterErr`).

## 3. Seams

**Deep:** ingestion embedder + ES chunk engine. **Deep:** agentic-rag runtime. **Glue:** ToolOutcome contract for policies (timeout/budget).

## 4. Concurrency

Per-session KB pool; claim comments note interleaving; plantask Manager mutex for agent tasks.

## 5. Structures & algos

Query caps + dropped-term “cheap seats”; mutual-exclusive claims vs chunks; ToolOutcome structured status; embedding token limit calibration.

## 6. Leverage

Go services + ES; optional EmbedderTrimmer matching provider tokenizer (avoid 400s).

## 7. Steal

**Reuse:** Bound work per tool call (query caps) + structured outcome for policy (Pass1 C1). Claim-first to skip redundant chunk echo (C5). Fail closed if tokenizer asset missing.  
**Avoid:** Uncapped multi-query retrieve; embedding with a mismatched counter that silently under-counts.

## Gaps / open

Full agent graph / Python path twin not compared.
