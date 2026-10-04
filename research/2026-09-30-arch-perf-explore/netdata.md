---
repo: netdata/netdata
url: https://github.com/netdata/netdata
clone_path: research/2026-09-30-arch-perf-explore/clones/netdata
sha: 92774df
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# netdata — arch/perf craft note

## Method

Shallow clone + codegraph (8558 files). Explored daemon main + `rrdengine` opcode queue + plugin GOMAXPROCS note.

## 1. Boundary

`netdata_main` (`src/daemon/main.c:326`) boots config, threads, collectors. Metrics DB: `rrdengine` with opcode work queue. External plugins over plugins.d protocol (stdout functions).

## 2. Hot path

Collectors sample → write into RRD/dbengine → queries via opcodes (`RRDENG_OPCODE_QUERY` / EXTENT_READ/WRITE, `rrdengine.h:286-309`) processed by worker/`uv_work` (`rrdeng_work`, `rrdengine.c:176-186`). Plugins heartbeat + function evloop.

## 3. Seams

**Deep:** dbengine (page cache, extents, journal). **Deep:** collectors (cgroup, systemd-journal, ebpf). **Glue:** daemon static threads + cloud; Go plugins as separate processes.

## 4. Concurrency

Daemon thread set; dbengine command queue with priorities/completions; libuv work pool. Go ebpf plugin caps `GOMAXPROCS(7)` with explicit RSS rationale (`ebpfgo.plugin/main.go:16-23`).

## 5. Structures & algos

Opcode enum machine for storage ops; ARAL arenas for buffer pools (`RRDENG_MEM_*`); heartbeat loops in plugins; extent read/write + rotate/evict.

## 6. Leverage

Own high-frequency DB (not generic TSDB); plugins as crash-isolated processes; eBPF optional path.

## 7. Steal

**Reuse:** Command/opcode queue into a storage engine thread (Pass1 C3). Cap language runtime threads when CGO/stacks would explode RSS.  
**Avoid:** Unbounded Go scheduler threads next to heavy CGO; putting all collectors in-process without isolation.

## Gaps / open

Exact page-cache eviction policy and query path through PGC not line-walked; ACLK cloud path skipped.
