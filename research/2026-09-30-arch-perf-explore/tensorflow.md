---
repo: tensorflow/tensorflow
url: https://github.com/tensorflow/tensorflow
clone_path: research/2026-09-30-arch-perf-explore/clones/tensorflow
sha: 6072d1fb
indexed: codegraph
index_state: complete
wall_clock_min: 35
status: complete
---

# tensorflow — arch/perf craft note

## Method

**Scope:** graph/eager **runtime kernel dispatch** — `EagerExecutor` / `ExecuteNode`, `KernelAndDevice{Op,Func}`, `ProcessFunctionLibraryRuntime` → `FunctionLibraryRuntimeImpl::Run` → `ExecutorState`. Not training, grappler, or XLA. Shallow + codegraph.

## 1. Boundary

Eager: `EagerExecute` (`tensorflow/core/common_runtime/eager/execute.cc:2261`) → `EagerLocalExecute` (`:1734`). Graph/function: `FunctionLibraryRuntimeImpl::Run` (`tensorflow/core/common_runtime/function.cc:1214`) → `item->exec->RunAsync` (`:1284`). PF LR ctor builds per-device `flr_map_` (`process_function_library_runtime.cc:116`).

## 2. Hot path

`EagerExecute` → `DoEagerExecute` → `EagerLocalExecute` → `GetOrCreateKernelAndDevice` (cache `:1364`) → `AddOrExecuteNode` → `EagerExecutor::SyncExecute`/`AddOrExecute` (`eager_executor.cc:111`, `:135`) → `ExecuteNode::Run` → `EagerKernelExecute` → `kernel->Run` → `KernelAndDeviceOp::Run` → `device_->Compute` (`kernel_and_device.cc:345`) **or** `KernelAndDeviceFunc::Run` → `pflr_->Run` → `ExecutorState::RunAsync` (`executor.cc:531`) → `ScheduleReady` → `Process`/`ProcessAsync` → `propagator_.PropagateOutputs` (`:989`; `propagator_state.cc:76`).

## 3. Seams

**Deep:** `ImmutableExecutorState` precompute + ephemeral `ExecutorState`. **Deep:** `KernelAndDevice` op vs func. **Glue:** eager rewrite/placement/kernel cache. **Glue:** `ProcessFunctionLibraryRuntime::GetFLR`.

## 4. Concurrency

Graph: `runner_` posts ready nodes; inline vs async kernels (`executor.cc:1305-1346`, `:667`). Eager: optional thread + mutex/cv queue; in-flight limit (`eager_executor.cc:37-53`, `:174-185`); sync runs on caller (`:128-129`).

## 5. Structures & algos

`Fprint128` kernel cache; `TaggedNode` ready queues + propagator fast path; `PendingCounts`/frames; per-device FLR map; `InlinedVector` alloc attrs.

## 6. Leverage

`OpKernelContext` + `device_->Compute`; `RefCounted` lifetimes across async; injected `runner` (no baked pool); `TraceMe` spans; denormal/rounding scopes around kernels.

## 7. Steal

**Reuse:** split compile/placement/cache from run; fingerprint-keyed dispatch cache; inject runner for parallel ready work.  
**Avoid:** assuming eager always sync; ignoring in-flight limits / poison-on-error; conflating PF LR per-device map with one global executor.

## Gaps / open

Kernel cache eviction TODO; XLA/GPU stream/remote eager not traced; `ProcessInline` inner loop skimmed.
