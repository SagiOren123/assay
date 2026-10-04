---
repo: nomic-ai/gpt4all
url: https://github.com/nomic-ai/gpt4all
clone_path: research/2026-09-30-arch-perf-explore/clones/gpt4all
sha: b666d16
indexed: codegraph
index_state: complete
wall_clock_min: 12
status: complete
---

# gpt4all — arch/perf craft note

## Method

Shallow clone + codegraph (144 files — bindings/chat heavy; backend headers). Explored `LLModel` / LocalDocs / TS InferenceModel.

## 1. Boundary

Desktop chat (Qt) + bindings (TS/Python) over C++ `LLModel` (`llmodel.h`). `Implementation::construct` dlopens backend by model/arch (`:104-121`).

## 2. Hot path

Load model via backend construct → `prompt` / infer with `PromptContext` + callbacks → stream tokens to UI. LocalDocs: UI signals → `Database` worker (QueuedConnection) indexes folders → retrieval for chat.

## 3. Seams

**Deep:** backend llama/etc plugins (`Dlhandle`). **Glue:** Qt chat + LocalDocs DB thread; N-API/TS wrappers (`InferenceModel` owns one `activeChatSession`).

## 4. Concurrency

Qt queued signals isolate DB indexing from GUI thread (`localdocs.cpp:36-61`). One active chat session per model instance in TS API.

## 5. Structures & algos

PromptContext (n_predict, contextErase fraction); chunked LocalDocs embedding index; chat template from model metadata.

## 6. Leverage

Pluggable backends via dlopen (same idea as ggml backends); OS-local RAG without a separate service.

## 7. Steal

**Reuse:** Dynamic backend selection by file arch (Pass1 C2). UI↔DB via queued signals so indexing never blocks the event loop.  
**Avoid:** Running heavy embedding/index on the GUI thread; multiple overlapping chat sessions on one model without explicit session API.

## Gaps / open

Actual llama.cpp backend .cpp not deeply indexed (submodule/build tree); training `inference.py` is separate ML path.
