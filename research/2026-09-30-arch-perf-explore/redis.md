---
repo: redis/redis
url: https://github.com/redis/redis
clone_path: research/2026-09-30-arch-perf-explore/clones/redis
sha: b540ca49cba815f3fbe634363c3df68d4f4f127a
indexed: codegraph
index_state: complete
wall_clock_min: 25
status: complete
---

# redis — arch/perf craft note

## Method

Shallow clone (31M) + `codegraph init` (896 files). Explored `ae` event loop, `main`, `processCommand`, `dict` via codegraph.

## 1. Boundary

`main` (`src/server.c:8251`) initializes config, ACL, modules, networking, then eventually `aeMain(server.el)` (`server.c:8610`). Client connections create `client` objects (`createClient` in `networking.c:122`); readable events feed into command processing (`processCommand` at `server.c:4660`).

## 2. Hot path

`aeMain` → `aeProcessEvents` (`ae.c:497-502`, `:365`) → `aeApiPoll` (epoll/kqueue/…) → file-event callbacks → read query → `processCommand` (lookup + execute) → write replies. Before/after sleep hooks allow fsync and other deferred work (`AE_CALL_BEFORE_SLEEP` / `AFTER_SLEEP`).

## 3. Seams

**Deep:** `ae` event library (`ae.c`) — portable I/O multiplexing.

**Deep:** `dict` hash table (`dictCreate`, `dict.c:199`) used for the keyspace and many secondary maps (`clientDictType` in `server.c:796`).

**Deep:** command implementations / object model (`robj`, SDS strings).

**Glue:** `server.c` / `networking.c` wire clients, commands, replication, modules into the event loop.

## 4. Concurrency

Classic Redis model: **single-threaded command execution** on the main event loop (`aeMain`). I/O threads and other helpers exist in modern Redis (`iothread.c` callers of `aeMain` noted by codegraph) but the core command path is still event-loop driven, not a thread-per-command pool. Benchmark tool uses its own `ae` loop (`redis-benchmark.c:1736`).

## 5. Structures & algos

- **`dict`** — open-addressing/hash table with typed callbacks (`dictType`), incremental rehashing, optional no-value mode (`clientDictType.no_value = 1`, `server.c:801`).
- **SDS** — length-prefixed strings (`sdsempty`/`sdsnew`, `sds.c:205+`) avoiding strlen on hot paths.
- **`ae` file + time events** with barrier flag to invert read/write order when needed (`AE_BARRIER` comment in `aeProcessEvents`, `ae.c:420-430`).
- **`zmalloc`** custom allocator with OOM handler (`server.c:8312`).

## 6. Leverage

**OS readiness APIs** behind `aeApiPoll` (epoll/kqueue/select). **Single-threaded event loop** eliminates lock contention on the keyspace for the common case. **Hash seed randomization** at boot (`dictSetHashFunctionSeed`, `server.c:8328-8330`).

## 7. Steal

**Reuse:** One event loop + typed hash table for in-memory service cores; keep command dispatch O(1) via dict lookup (`processCommand` → `lookupCommand`). Fits small agent-local state services.

**Avoid:** Adding locks inside every command “for threads” without redesigning — Redis’s perf story is the single-threaded loop + nonblocking I/O (`aeMain`). Naive multithreading of `dict` without sharding is the anti-pattern.

## Gaps / open

- I/O threads / async I/O mode details not deep-dived.
- Cluster / replication write path only mentioned.
- Specific encoding types (ziplist/listpack/quicklist) not opened in this pass.
