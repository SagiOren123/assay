---
repo: ggml-org/llama.cpp
url: https://github.com/ggml-org/llama.cpp
clone_path: research/2026-09-30-arch-perf-explore/clones/llama.cpp
sha: ca2e2037b68ae7d821113d538110e6ce6903864c
indexed: codegraph
index_state: complete
wall_clock_min: 25
status: complete
---

# llama.cpp — arch/perf craft note

## Method

Shallow clone (211M) + `codegraph init` (2568 files, ~7.7s, index up to date). Explored `llama_decode` / `ggml_graph_compute` via codegraph. Disk gate passed (~157G free).

## 1. Boundary

Library API: `llama_decode(ctx, batch)` (`src/llama-context.cpp:4356`) → `llama_context::decode` (`:1707`). CLI/examples call this in generate loops. Compute backends live under `ggml/` (CPU threadpool, CUDA, Metal, etc.).

## 2. Hot path

`llama_decode` → `ctx->decode(batch)` (batch alloc, KV/memory update, graph build) → backend executes compute graph via `ggml_graph_compute` (`ggml-cpu.c:3391`). CPU path: kick threadpool (`ggml_graph_compute_kickoff`, `:3280`) then workers run `ggml_graph_compute_thread`; OpenMP alternate path (`:3419-3438`). Prefill vs generate may use different decode function pointers (`mode_cfg.decode` dynamic dispatch noted by codegraph).

## 3. Seams

**Deep:** `ggml` tensor/graph runtime + backend-specific `tensor_traits` (e.g. AMX `amx.cpp:23-35`, KleidiAI packs).

**Deep:** `llama` model/context/KV memory (`llama-context.cpp`).

**Glue:** examples/tools (`llama-cli`, benches) and language bindings — thin over `llama_decode`.

## 4. Concurrency

CPU backend uses a **persistent threadpool** with atomics + condvar kickoff (`ggml_graph_compute_kickoff` seq_cst store + broadcast, `:3284-3307`). Optional OpenMP parallel region. Affinity/priority applied per worker (`ggml_thread_apply_affinity`). Main thread also works (`workers[0]`).

## 5. Structures & algos

- **`ggml_cgraph` / `ggml_tensor`** compute graphs — ops scheduled across threads/backends.
- **KV cache / memory module** gated in `decode` (`if (!memory)` falls back to encode, `:1708-1710`).
- **Batch allocator** (`balloc->init`, `:1763`).
- **Backend kernel packing** — work buffers sized via `tensor_traits::work_size` (KleidiAI/AMX).
- **GGUF** on-disk weights (conversion scripts use `np.memmap`, `convert_llama_ggml_to_gguf.py:421`).

## 6. Leverage

**mmap-friendly weight loading** (memmap in converters; runtime backends map tensors). **SIMD/AMX/Kleidi** specialized matmul traits. **Threadpool reuse** across decode steps instead of create/join per token. **C ABI** (`llama_decode`) for multi-language clients.

## 7. Steal

**Reuse:** Build an explicit compute graph + reusable worker pool (`ggml_graph_compute` + kickoff). Same pattern for any repeated numeric pipeline in agent tools.

**Avoid:** Spawning fresh threads per token/batch — llama.cpp keeps a pool and signals work (`kickoff`). Also avoid one mega decode without batching constraints (`n_outputs_max_per_seq` checks in `decode`).

## Gaps / open

- Exact KV cache layout / RoPE / attention kernels not opened.
- GPU backend (CUDA/Metal) graph submit path not traced this pass.
- Quantization formats (Q4_K etc.) only implied via GGUF ecosystem.
