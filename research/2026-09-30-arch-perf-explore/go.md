---
repo: golang/go
url: https://github.com/golang/go
clone_path: research/2026-09-30-arch-perf-explore/clones/go
sha: f51739cf
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# go — arch/perf craft note

## Method

**Scope:** runtime **G/M/P scheduler** — `schedule` / `findRunnable` / `execute` / `park_m` / `newproc`. Not stdlib. Shallow + codegraph.

## 1. Boundary

`mstart1` → `schedule()` (`src/runtime/proc.go:1917-1956`). Spawn: `newproc` → `runqput` → `wakep` (`:5341-5353`). Park: `gopark` → `mcall(park_m)` → `schedule` (`:457-474`, `:4275-4326`).

## 2. Hot path

`schedule` → `findRunnable` (`:4186`) → `execute` → `gogo` (`:4252`, `:3351-3402`). `findRunnable`: timers → local `runqget` (`:3488`) → global under `sched.lock` (`:3493-3503`) → netpoll → `stealWork` while spinning (`:3537-3545`) → idle/GC/`stopm`.

## 3. Seams

**Deep:** `findRunnable` policy. **Deep:** per-P ring + `runnext` / global batch. **Glue:** `schedule` locked-M / spinning / wakep; `park_m` status + optional abort.

## 4. Concurrency

G/M/P; local runq lock-free for owner; global under `sched.lock`; spinning stealers capped ~half busy Ps; `wakep` when `nmspinning==0`; parking “delicate dance” with `needspinning` (`:3642-3674`).

## 5. Structures & algos

Per-P FIFO ring 256 + `runnext`; global `gQueue` batch steal; work steal 4 passes / `randomOrder`; fairness tick every 61 (`:3460-3469`).

## 6. Leverage

`mcall`/`systemstack`/`gogo`; atomics on runq head/tail; `netpoll` sleep until timer.

## 7. Steal

**Reuse:** conservative wakep + spinning stealers; two-tier local→global queues.  
**Avoid:** centralizing all runnables; unparking a thread per ready without spinning; parking spinner without post-spin recheck.

## Gaps / open

Assembly `gogo`, full `runqsteal` CAS, async preemption not traced.
