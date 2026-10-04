---
repo: kubernetes/kubernetes
url: https://github.com/kubernetes/kubernetes
clone_path: research/2026-09-30-arch-perf-explore/clones/kubernetes
sha: feb5375e
indexed: codegraph
index_state: complete
wall_clock_min: 25
status: complete
---

# kubernetes — arch/perf craft note

## Method

**Scope:** kube-scheduler **scheduling cycle** — `ScheduleOne` → fit/score → assume → async binding. Not Reflector/workqueue controllers. Shallow + codegraph.

## 1. Boundary

`Scheduler.ScheduleOne` (`pkg/scheduler/schedule_one.go:66`) from `Run` via `wait.UntilWithContext` (`scheduler.go:470`). Pops `NextEntity`, dispatches `scheduleOnePod` (`:85`). Binding cycle launched in goroutine after sync scheduling (`:139-140`).

## 2. Hot path

`scheduleOnePod` → `schedulingCycle` (`:168`) → `Cache.UpdateSnapshot` (`:176`) → `SchedulePod` (`algorithm.go:144`) → `findNodesThatFitPod` / PreFilter (`:327`, `:246`) → parallel Filter with early stop (`:419`, `:488`) → optional Score (`:180`) → `AssumeAndReserveInCache` + Permit (`:203-210`) → `go runBindingCycle` → PreBind → Bind → PostBind (`:314-410`).

## 3. Seams

**Deep:** `SchedulingAlgorithm` + plugin framework extension points. **Deep:** scheduler cache/snapshot + assume. **Glue:** `schedule_one.go` splits decide vs commit; SchedulingQueue `Done` early in binding (`:368-370`).

## 4. Concurrency

One fit attempt at a time per instance (`:65`); binding goroutine per success; `Parallelizer().Until` for Filter/Score; cancel when enough feasible nodes (`algorithm.go:445-468`); `CycleState` is `sync.Map` write-once/read-many.

## 5. Structures & algos

`CycleState` + skip sets; `numNodesToFind` / `percentageOfNodesToScore` bound; rotating node start; PreFilter candidate shrink; priority queue; incremental snapshot by generation.

## 6. Leverage

`workqueue.ParallelizeUntil` + sqrt chunks; context cancel to stop redundant work; assume-before-bind + Unreserve rollback; sampled plugin metrics (~10%).

## 7. Steal

**Reuse:** sync decide on snapshot + async commit; cap parallel enumeration with sibling cancel.  
**Avoid:** skipping PreFilters needed for preemption diagnosis; holding queue `Done` until bind completes.

## Gaps / open

Pod-group path, extenders, preemption internals, informer→queue path out of scope.
