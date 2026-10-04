# Post-Pass1 synthesis

**Date:** 2026-09-30  
**Sources:** eight Pass1 notes under this directory (`ripgrep` … `llama.cpp`)  
**Gate:** approved 2026-09-30 → wrote [`custom/reference/arch-perf-patterns.md`](../../../custom/reference/arch-perf-patterns.md). No always-on rule yet.

Cross-cutting sticky patterns only. Domain folklore that does not transfer to agent/tooling craft stays in **Rejected**.

## Candidates

### C1 — Bound expensive work; degrade gracefully
**From:** fzf (FuzzyMatchV2 → V1 when `n*m` exceeds slab), llama.cpp (output-per-seq caps), ripgrep (mmap gated / macOS off)  
**Pattern:** Give the “optimal” path a resource budget (memory, time, platform). On overflow, fall back to a weaker correct algorithm or disable the optimization.  
**Why sticky here:** Agents repeatedly run fuzzy match, graph walks, and file maps on unbounded inputs.

### C2 — Split concurrency by phase (don’t share one pool)
**From:** uv (`Concurrency` downloads/builds/installs/cache_reads + semaphores; async↔rayon bridge)  
**Pattern:** Separate limits for network vs CPU vs filesystem. Never run heavy sync install/compute on the async executor; offload to a thread pool and await.  
**Why sticky here:** Catalog sync, trials, and fetch+build agent loops mix IO and CPU the same way.

### C3 — Provision/compile at load; hot path = direct calls
**From:** caddy (`Route.Compile` / `wrapMiddleware`; modules resolved in `LoadModuleByID`, not per request)  
**Pattern:** Resolve plugin names and build the handler/middleware onion once at config load. Request/tool invocation should be nested function calls, not map lookups by string.  
**Why sticky here:** Agent tool routers and skill dispatch often re-resolve every turn.

### C4 — Latest-wins + bounded queues for live streams
**From:** scrcpy (single-slot `sc_frame_buffer` + skip count; control `ArrayBlockingQueue(16)` drop-on-full)  
**Pattern:** Between a fast producer and a slow consumer, keep at most one pending “current” item (or a tiny bounded queue). Prefer drop/skip over unbounded latency.  
**Why sticky here:** Previews, log tails, status UIs, screen/stream helpers.

### C5 — Snapshot under lock; finish work unlocked
**From:** alacritty (`Display::draw` collects cells/damage then `drop(terminal)` before GL)  
**Pattern:** Hold shared-state locks only to copy what you need; do IO/GPU/heavy work outside the lock. Pair with damage/diff tracking so you don’t redo full work.  
**Why sticky here:** Any UI or reporter over a hot shared model (terminal, kanban, live metrics).

### C6 — Separate “enumerate/filter” from “match/execute”
**From:** ripgrep (`ignore` walk vs `searcher` Matcher/Sink; CLI only builds config)  
**Pattern:** Directory walk + ignore policy behind a builder; matching behind a trait/API. Don’t bake ignore rules into the regex/engine.  
**Why sticky here:** Code-search / codegraph-adjacent tooling; agent file collectors.

### C7 — Reuse a worker pool for repeated compute graphs
**From:** llama.cpp (`ggml_graph_compute_kickoff` + persistent threadpool)  
**Pattern:** For repeated numeric/graph jobs, keep workers alive and signal new work; don’t spawn/join per unit.  
**Why sticky here:** Local inference, batch embedding, heavy scoring loops.

## Rejected (craft-only / don’t promote yet)

| Insight | Why park |
|---------|----------|
| Redis single-threaded command loop + `dict` as default service shape | Powerful but easy to mis-apply; most agent services already use async runtimes. Keep as reference, not a rule. |
| Alacritty glyph atlas / OpenGL specifics | Terminal-GPU craft; not transferable without a GL stack. |
| scrcpy ADB/MediaCodec/FFmpeg pipeline | Domain transport; the steal is C4, not the Android side. |
| Caddy TLS automation / ACME | Ops surface, not arch/perf craft for this catalog. |
| uv PubGrub resolver internals | Important but huge; needs its own dive before a rule. |
| ripgrep regex DFA / unstable index | Explicit Gaps in the note. |

## Applied catalog diffs

1. **Added** [`custom/reference/arch-perf-patterns.md`](../../../custom/reference/arch-perf-patterns.md) — C1–C7 cards (+ light Pass2 re-sightings). Not catalog-synced.
2. **Optional later:** always-on rule under `custom/rules/` pointing at that reference — only if C2/C3 keep recurring.
3. **No** `config/skills/*.yaml` rows. Pass2 completed separately.

## Defer promote (approved 2026-09-30)

**Sources:** 21 Defer notes (protobuf … linux), each scoped to one subsystem.

### New cards → `arch-perf-patterns.md`

| Card | Pattern | Lead evidence |
|------|---------|---------------|
| C8 | Decide on snapshot; commit async | kubernetes ScheduleOne; also godot RS sync, TF executor split |
| C9 | Memoize with fingerprints/deps | rustc query/dep-graph; also TF kernel cache, TS Relation |
| C10 | Batch across language/process boundary | RN int-buffer mount; also electron IPC, Ladybird coalesce |

### Reinforced existing cards

C1 budgets (protobuf, Ladybird, k8s node cap); C2 phase split (electron utility, TS checkers); C3 load-time registry (electron ipc_dispatch, TF kernel cache); C4 latest-wins (warp, terminal, FFmpeg, bitcoin); C5 unlock-before-heavy (RN, godot; warp as counterexample); C6 bind-then-check (TS, git); C7 pool/wakep (TF runner, go scheduler).

### Still parked

Linux CFS internals; full Go G/M/P; Ladybird FFI reentrancy; Redis service shape; always-on rule (optional).

## Next phase options (pick explicitly)

- **Always-on rule** pointing at the reference  
- **Stop**
