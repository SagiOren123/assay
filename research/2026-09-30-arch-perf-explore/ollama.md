---
repo: ollama/ollama
url: https://github.com/ollama/ollama
clone_path: research/2026-09-30-arch-perf-explore/clones/ollama
sha: 1abe35e
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# ollama — arch/perf craft note

## Method

Shallow clone + codegraph (964 files). Explored `llamaServerRunner` / API Generate+Chat.

## 1. Boundary

CLI + HTTP API (`/api/generate`, `/api/chat`). Server schedules models; runners speak to **llama-server** subprocess over HTTP (`llm/llama_server.go`).

## 2. Hot path

Request → schedule/load model → `NewLlamaServerRunner` starts binary with GGUF/GPU launch config (`:853-978`) → Completion/Chat streams tokens via runner HTTP client → JSONL/SSE to client. Parallelism: `sem: semaphore.NewWeighted(numParallel)` (`:965`).

## 3. Seams

**Deep:** llama.cpp server process (VRAM/layer split, mmproj, draft/MTP). **Glue:** Go API/CLI/store; GGUF metadata parser. Runner implements `LlamaServer` interface (`llm/server.go:58-77`).

## 4. Concurrency

Weighted semaphore caps parallel completions per runner; process reaper goroutine on `cmd.Wait`; keep_alive unload. Multi-GPU via `ml.DeviceInfo` + env.

## 5. Structures & algos

GGUF KV/tensors for arch detection; split-model materialization; memoryParsingWriter scrapes load logs for VRAM; chat template kwargs for thinking modes.

## 6. Leverage

Upstream llama-server as the engine (Pass1 llama.cpp) rather than reimplementing kernels; Ollama owns packaging, API, scheduling.

## 7. Steal

**Reuse:** Thin orchestrator + external engine process with clear Runner interface (Pass1 C2). Bound in-flight gens with a weighted semaphore.  
**Avoid:** Embedding the full inference loop in the API process when a battle-tested server binary exists.

## Gaps / open

Scheduler eviction / multi-model queue details not fully traced; MLX/other backends if any.
