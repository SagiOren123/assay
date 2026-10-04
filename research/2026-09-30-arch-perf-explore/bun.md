---
repo: oven-sh/bun
url: https://github.com/oven-sh/bun
clone_path: research/2026-09-30-arch-perf-explore/clones/bun
sha: bf42a525
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# bun — arch/perf craft note

## Method

Shallow clone + codegraph (14488 files). Explored `VirtualMachine` / uWS `Loop` / EventLoopTask.

## 1. Boundary

JSC-based runtime: per-thread `VirtualMachine` (`VirtualMachine.rs:131`) owns global, transpiler, event loop hooks. HTTP/WebSocket via uSockets/`uWS::Loop` (thread-local lazy loop).

## 2. Hot path

VM init → load/transpile entry → JSC run → native loop `us_loop_run` with pre/post handlers and double-buffered defer queue (`Loop.h:34-48`, `:189-202`). Cross-thread work: `defer` + `us_wakeup_loop`.

## 3. Seams

**Deep:** JSC bindings + ScriptExecutionContext. **Deep:** bundler/transpiler colocated in VM. **Glue:** CLI; WebCore-ish event tasks (`EventLoopTask`).

## 4. Concurrency

Thread-local loop; main-thread VM pointer (`MAIN_THREAD_VM`); concurrent tasks keyed by `ContextId`; corking sockets drained in preCb (max 2).

## 5. Structures & algos

Self-referential VM with lifetime-erased transpiler; ref/unref event-loop keepalives; dual defer queues swapped under mutex; baseline-CPU allowlist scanner for shipped binaries.

## 6. Leverage

JavaScriptCore (not V8); uSockets for IO; in-process bundler; mimalloc.

## 7. Steal

**Reuse:** Double-buffer defer queues + wakeup for cross-thread posts (Pass1 C3). Colocate transpile with VM to cut IPC. Explicit cork drain in pre-loop.  
**Avoid:** Locking the defer queue on the hot same-thread path without a fast path; unbounded cork backlog.

## Gaps / open

Zig remnants / HTTP server internals not fully traced; worker VM teardown edge cases only noted via stop_graph_context.
