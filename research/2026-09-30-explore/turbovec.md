# RyanCodrai/turbovec

17.3k★ · Rust + Python bindings · MIT · README-level only (library, not cloned).

- **What it is**
  - A vector index implementing Google's TurboQuant (arXiv 2504.19874). It is data-oblivious quantization at 2–4 bits, with no training step, online add, SIMD kernels (NEON / AVX-512 / AVX2), incremental crash-safe `sync()`, and id-filtered search.
  - Claims 10M docs in 4 GB instead of 31 GB as float32, and speed ahead of FAISS PQFastScan.
  - Available on `pip install turbovec` and as a crate.
- **Adds to / replaces**
  - Nothing. It is a building block for someone writing a RAG or semantic-search tool, not an agent-facing tool.
  - You chose on 09-29 to add no semantic layer (TOOLS.md §1 "Applied 09-29").
  - The candidates still in the running (`ripwire`, `codebase-memory-mcp`) bring their own indexes.
- **Verdict**: **skip**, with reference value only if you ever build a local search skill yourself.
- **Proposed changes**: none.
- **Sources**
  - https://github.com/RyanCodrai/turbovec README
  - `research/github-repo-scan/TOOLS.md` §1
