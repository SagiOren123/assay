---
repo: ggml-org/whisper.cpp
url: https://github.com/ggml-org/whisper.cpp
clone_path: research/2026-09-30-arch-perf-explore/clones/whisper.cpp
sha: 6e4ab854f67f743900934a703d5603419384c961
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# whisper.cpp — arch/perf craft note

## Method

Shallow clone + codegraph (1206 files). Explored `whisper_full` / encode / decode / state.

## 1. Boundary

C API: `whisper_full` (`src/whisper.cpp:7938`) or stepwise `whisper_pcm_to_mel` → `whisper_encode` → `whisper_decode`. Bindings (Go/Java) wrap the same symbols.

## 2. Hot path

PCM samples → optional VAD filter (`whisper_vad`, `:7945-7957`) → mel spectrogram → encoder (`whisper_encode_internal`) → decoder loop (`whisper_decode_internal` with `kv_self` / `kv_cross` caches, state `:859-864`) → text segments. Timing counters on `whisper_state` (`t_mel_us`, `t_encode_us`, `t_decode_us`, `:841-846`).

## 3. Seams

**Deep:** ggml backends (CPU/AMX/… buffer clear via fn pointers). **Deep:** whisper model/state/KV. **Glue:** examples + language bindings.

## 4. Concurrency

Thread count passed into encode/decode (`n_threads`). `whisper_full_parallel` exists for chunked parallel full runs (`:7961+`). Same ggml threadpool pattern as llama.cpp.

## 5. Structures & algos

Mel spectrogram; encoder/decoder transformers; unified self-attn + cross-attn KV caches; VAD segment mapping table (`vad_mapping_table`); optional DTW token timestamps.

## 6. Leverage

ggml backends; C ABI for bindings; VAD to skip silence before expensive encode.

## 7. Steal

**Reuse:** Optional prefilter (VAD) before the heavy model — same as budgeting work (Pass1 C1).  
**Avoid:** Running full encode on silence-heavy audio without VAD when interactive latency matters.

## Gaps / open

Kernel-level attention / quant paths not opened; parallel chunk semantics only noted.
