---
repo: torvalds/linux
url: https://github.com/torvalds/linux
clone_path: research/2026-09-30-arch-perf-explore/clones/linux
sha: 551c722f4
indexed: codegraph
index_state: complete
wall_clock_min: 40
status: complete
---

# linux — arch/perf craft note

## Method

**Scope:** **CFS / fair scheduling** (`kernel/sched/fair.c` + `core.c` hooks). At this SHA pick entry is `pick_task_fair` (not `pick_next_task_fair`). Shallow + codegraph.

## 1. Boundary

Voluntary: `schedule` → `__schedule` → `pick_next_task` (`kernel/sched/core.c:7366`, `:7111`, `:6153`). Wakeup: `activate_task` → `enqueue_task_fair` (`:2229`; `fair.c:8205`). Accounting: `update_curr` (`fair.c:2223`).

## 2. Hot path

CFS-only fast path: `__pick_next_task` → `pick_task_fair` (`core.c:6170-6182`; `fair.c:10270`) → `pick_eevdf` (`:1187`). Switch: `context_switch` (`core.c:7284`). Enqueue: `enqueue_task_fair` → `enqueue_entity` → `__enqueue_entity` (`fair.c:8205-8256`, `:1076`). Charge: `update_curr` advances vruntime / may `resched_curr_lazy` (`:2239-2270`).

## 3. Seams

**Deep:** CFS/EEVDF in `fair.c` behind `DEFINE_SCHED_CLASS(fair)`. **Deep:** generic rq lifecycle in `core.c`. **Glue:** `sched_class` vtable + CFS-only shortcut when all runnables are CFS (`core.c:6164-6182`).

## 4. Concurrency

Per-CPU `rq->lock` serializes enqueue/pick/switch. Voluntary path disables preemption. Not lock-free — stable `rq->clock` first.

## 5. Structures & algos

Augmented rbtree `tasks_timeline` + EEVDF prune; weighted vruntime / lag; cgroup entity hierarchy walks.

## 6. Leverage

`update_rq_clock`; lazy resched; `sched_balance_newidle` on empty; `sched_submit_work` plug flush before sleep.

## 7. Steal

**Reuse:** class vtable + detected same-kind fast path; account time before mutating runqueue.  
**Avoid:** IO/lock work while holding rq lock — flush before `__schedule`.

## Gaps / open

Load balance, CFS bandwidth, SMT/`SCHED_CORE` alternate pick out of scope.
