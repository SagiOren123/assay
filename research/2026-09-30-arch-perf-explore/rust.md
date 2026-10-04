---
repo: rust-lang/rust
url: https://github.com/rust-lang/rust
clone_path: research/2026-09-30-arch-perf-explore/clones/rust
sha: 78ae589ad
indexed: codegraph
index_state: complete
wall_clock_min: 22
status: complete
---

# rust — arch/perf craft note

## Method

**Scope:** rustc **query system / incremental compilation** only — not borrowck or codegen. Shallow + codegraph.

## 1. Boundary

`setup_dep_graph` loads prior session (`compiler/rustc_incremental/src/persist/load.rs:180`). `create_and_enter_global_ctxt` wires `TyCtxt` + `query_system` (`compiler/rustc_interface/src/passes.rs:955`, `:1003-1019`). Per-query entry: `query_get_at` (`compiler/rustc_middle/src/query/calls.rs:143`).

## 2. Hot path

`query_get_at` → miss → `execute_query_incr_inner` (`compiler/rustc_query_impl/src/execution.rs:643`) → `try_execute_query` → `execute_job_incr` (`:470`). Green: `try_mark_green` → disk load or provider under `with_ignore` (`graph.rs:909`; `execution.rs:521-558`). Recompute: `with_task` → provider → `hash_result_and_alloc_node` (`graph.rs:368-404`).

## 3. Seams

**Deep:** `SerializedDepGraph` + green/red marking. **Deep:** `try_execute_query` sharded active-state / latches. **Glue:** `query_get_at` wrappers. **Declarative:** `rustc_macros` query defs → vtables.

## 4. Concurrency

`jobs.frontend` enables parallel queries (`interface.rs:383`); sharded locks by key hash (`execution.rs:287`); wait via latch + `mark_blocked_and_wait` (`:179-207`); dep-graph sharded maps + green_edge_buf.

## 5. Structures & algos

`DepNodeColor` Green/Red/Unknown; varint edge lists; in-flight `ActiveKeyStatus`; stable fingerprints / ICH.

## 6. Leverage

TLS `ImplicitCtxt` in `start_query`; ICH stable hashing; thread-pool block hooks; on-disk cache before provider.

## 7. Steal

**Reuse:** pure-fn queries + explicit dep graph + fingerprinted disk cache.  
**Avoid:** starting parallel jobs without cache check under active-state shard (`execution.rs:289-294`).

## Gaps / open

Macro→vtable wiring, finish/flush, individual providers out of scope.
