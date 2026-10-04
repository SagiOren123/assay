---
repo: microsoft/TypeScript
url: https://github.com/microsoft/TypeScript
clone_path: research/2026-09-30-arch-perf-explore/clones/TypeScript
sha: 9adc871f
indexed: codegraph
index_state: complete
wall_clock_min: 30
status: complete
---

# TypeScript — arch/perf craft note

## Method

**Scope:** binder + type checker only (`tsc/internal/binder`, `tsc/internal/checker`) — not parser/emitter/LS. At this SHA the semantic core is the **Go native implementation** under `tsc/internal/`. Shallow + codegraph.

## 1. Boundary

**Bind:** `binder.BindSourceFile` (`tsc/internal/binder/binder.go:95-100`) — cheap `IsBound()` guard. **Program** drives parallel bind via `Program.BindSourceFiles` (`tsc/internal/compiler/program.go:582-594`). **Check:** `NewChecker` calls `program.BindSourceFiles()` first (`tsc/internal/checker/checker.go:911-912`). File semantics: `Checker.checkSourceFile` (`:2237-2270`), gated by `sourceFileLinks.typeChecked`. Diagnostics: `getDiagnostics` → `checkSourceFile` (`:14194-14197`). IDE queries: `GetTypeAtLocation` → `getTypeOfNode` (`:32652-32654`).

## 2. Hot path

**Bind:** `bindSourceFile` (`binder.go:120-129`) under `file.BindOnce`, pooled `Binder`, then `bind(file.AsNode())` → kind `switch` (`:577+`) → `bindChildren` (`:1646+`) stamping flow nodes. **Check:** `checkSourceFile` → `checkSourceElementWorker` (`checker.go:2295-2379+`) → `checkExpressionCached` (`:7685-7706`) → `checkExpressionWorker` (`:7903+`). Assignability via `isTypeRelatedTo` (`tsc/internal/checker/relater.go:169-202`). Narrowing: `getTypeAtFlowNode` (`tsc/internal/checker/flow.go:117+`).

## 3. Seams

**Deep:** binder — symbols, scopes, CFG (flow arenas). **Deep:** checker — monolithic `checker.go` + `flow.go` / `relater.go` / `inference.go`. **Glue:** `Program.BindSourceFiles`; **`checkerPool`** (`tsc/internal/compiler/checkerpool.go:16-26`, `:305-381`) owns multi-checker lifecycle + file affinity. Project pool adds request-scoped acquisition (`tsc/internal/project/checkerpool.go:123-142`).

## 4. Concurrency

Binding: `core.NewWorkGroup` parallel when not single-threaded (`program.go:582-594`). Checking: multiple exclusive checkers (`checkerpool.go:310-317`, `:331-358`). **FENNEL** import-graph partition for cache locality (`:40-74`). Expression cache **must** clear `flowLoopStack` / `flowTypeCache` before reuse (`checker.go:7695-7704`).

## 5. Structures & algos

`sync.Pool` + arenas on bind (`binder.go:103-118`); per-node expression cache (`checker.go:7693-7706`); per-checker interning maps (`:941-979`); `Relation.results` memo (`relater.go:98-110`); flow shared-memo + depth cap 2000 (`flow.go:118-142`); FENNEL weighted partition (`checkerpool.go:40-74`).

## 6. Leverage

Outlined `BindSourceFile` guard (`binder.go:95-100`); binder pool reset (`:115-117`); parallel `NewChecker` setup (`checkerpool.go:367-381`); cache/flow separation (`checker.go:7695-7704`).

## 7. Steal

**Reuse:** bind-once then check-on-demand; graph-partitioned exclusive workers with affinity; relation memo on stable IDs; pooled traverser state.  
**Avoid:** caching without isolating control-flow state; treating checkers as freely concurrent; ignoring partition stream order (`checkerpool.go:59-73`).

## Gaps / open

Full `checkTypeRelatedTo` / inference depth not traced. `checker.go` (~32k lines) sampled at seams only. Classic `src/compiler/checker.ts` absent at this SHA.
