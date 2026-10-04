---
repo: denoland/deno
url: https://github.com/denoland/deno
clone_path: research/2026-09-30-arch-perf-explore/clones/deno
sha: 1b48a20f
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# deno — arch/perf craft note

## Method

Shallow clone + codegraph (6159 files). Explored CLI main / JsRuntime event loop / ops.

## 1. Boundary

`cli::main` (`cli/lib.rs:863`) → flags → `init_v8` on parent thread (PKU note `:936-938`) → subcommand → `JsRuntime` + tokio. Ops bridge JS↔Rust via `OpState` resource table.

## 2. Hot path

Poll event loop: gather `EventLoopPendingState` (ops, timers, dyn imports, uv handles, …) (`jsruntime.rs:3032-3119`) → drain phases (`EventLoopPhases` close callbacks) → V8 microtasks. Syscalls go through `#[op2]` (e.g. `op_run`).

## 3. Seams

**Deep:** `libs/core` runtime + V8. **Deep:** ext/* ops (fs, net, process, node compat). **Glue:** CLI / permissions / node shim rewrite.

## 4. Concurrency

Tokio current-thread/multi for async ops; V8 isolate on designated thread lineage; unrefed ops/resources so Node-style `uv_unref` doesn't pin the loop (`OpState:401-405`).

## 5. Structures & algos

Op registry + resource table; pending-state bitset for loop liveness; permission checks on process spawn; snapshot/boot phases.

## 6. Leverage

V8 + Rust ops (not Node’s libuv-only model); explicit permissions; optional libuv compat path.

## 7. Steal

**Reuse:** Explicit “what keeps the loop alive” pending-state struct (Pass1 C3). Init V8 on a parent of all isolate threads. Unref channels so idle waiters don’t block exit.  
**Avoid:** Spawning isolates without shared platform init; treating every pending op as refed.

## Gaps / open

Module graph caching / npm resolver internals not deep-dived; snapshot codegen only noted.
