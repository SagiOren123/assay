# Arch / perf patterns

Status: done

Sticky craft from the 2026-09-30 explore (`research/2026-09-30-arch-perf-explore/`). Share with an agent when designing tools, routers, fetch+build loops, or live UIs — not a catalog skill.

Primary evidence: Pass1 notes. Pass2/Defer re-sightings listed where they reinforce the same card. Defer-only cards: **C8–C10**.

## C1 — Bound expensive work; degrade gracefully

**Context:** Optimal path can explode on unbounded input (fuzzy match, inference, mmap).

**Do:** Give the hot path a budget (memory, time, platform). On overflow, fall back to a weaker correct algorithm or disable the optimization.

**Don’t:** Assume “always use the fast path” for agent- or user-sized inputs.

**From:** fzf (FuzzyMatchV2 → V1), llama.cpp (per-seq caps), ripgrep (mmap gated).  
**Also:** whisper.cpp (VAD before encode), vaultwarden (DB semaphore), protobuf (size/recursion budgets), Ladybird (layout stabilization pass budget), kubernetes (`numNodesToFind` + cancel siblings).

## C2 — Split concurrency by phase

**Context:** One pool shared by network, CPU, and filesystem work.

**Do:** Separate limits per phase. Don’t run heavy sync compute on the async executor — offload and await.

**Don’t:** One global worker count for everything.

**From:** uv (`Concurrency` + async↔rayon).  
**Also:** netdata (opcode queue / plugin GOMAXPROCS cap), ollama (orchestrator vs llama-server process), electron (utility process for Node/network), TypeScript (exclusive multi-checker pool; bind parallel, check exclusive).

## C3 — Provision at load; hot path = direct calls

**Context:** Plugin/route/tool names resolved every request or turn.

**Do:** Resolve and compile the handler graph once at load. Invocation should be nested calls, not string map lookups.

**Don’t:** Re-resolve routers or middleware by name on the hot path.

**From:** caddy (`Route.Compile` / `LoadModuleByID`).  
**Also:** gin (radix trees + pooled Context), hugo (worker pool over prepared pages), electron (`ipc_dispatch` one-time Registry + JS `setup`), tensorflow (`GetOrCreateKernelAndDevice` fingerprint cache).

## C4 — Latest-wins + bounded queues for live streams

**Context:** Fast producer, slow consumer (preview, log tail, frames).

**Do:** Keep at most one pending “current” item or a tiny bounded queue. Prefer drop/skip over unbounded latency.

**Don’t:** Unbounded queues that trade memory for lag.

**From:** scrcpy (single-slot frame buffer; control queue drop-on-full).  
**Also:** frp (work-conn pool + timeout), rustdesk (hibernate when no subscribers), warp (coalesced PTY wakeups), terminal (NotifyPaintFrame bool), FFmpeg (EAGAIN + single outstanding buffer), bitcoin (one BLOCK per msgproc wake).

## C5 — Snapshot under lock; finish work unlocked

**Context:** Shared model + heavy IO/GPU/render.

**Do:** Lock only to copy what you need; do the expensive work outside. Prefer damage/diff so you don’t redo full work.

**Don’t:** Hold the model lock across render, network, or encode.

**From:** alacritty (`Display::draw` then drop terminal before GL).  
**Also:** imgui (`Render` → backend submit), tesseract (Recognize once, then Get*Text), react-native (commit thread builds mount batch; UI thread applies), godot (`nodes_copy` before `_process` walk).  
**Counterexample:** warp paint holding `FairMutex` across the full frame — prefer alacritty-style unlock-before-draw.

## C6 — Separate enumerate/filter from match/execute

**Context:** Walk + ignore policy tangled with the matcher/engine.

**Do:** Directory walk / ignore behind a builder; matching behind a clear API. Don’t bake ignore into the regex engine.

**Don’t:** One mega-function that lists files and runs the algorithm.

**From:** ripgrep (`ignore` walk vs `searcher`).  
**Also:** syncthing (wire-format → encryption → model adapters), git (haves/wants before pack), TypeScript (bind-once symbols/CFG, then check-on-demand).

## C7 — Reuse a worker pool for repeated compute graphs

**Context:** Spawning/joining workers per unit of numeric or graph work.

**Do:** Keep a persistent pool; signal new work for each graph/batch.

**Don’t:** Thread-per-job for repeated local inference, embedding, or scoring.

**From:** llama.cpp (`ggml_graph_compute` + threadpool).  
**Also:** whisper.cpp (same ggml pattern), hugo (page renderer pool), tensorflow (injected `runner_` for ready nodes), go (local runq + conservative `wakep` / spinning stealers).

## C8 — Decide on a snapshot; commit async

**Context:** Choosing a target is fast; applying it (API bind, GPU present, remote write) is slow and contended.

**Do:** Run the decision against a consistent snapshot (or assumed state). Start the slow commit off the critical path so the next decide can proceed. Roll back the assumption if commit fails.

**Don’t:** Block the next decision on IO you already know how to reverse or retry.

**From:** kubernetes (`schedulingCycle` + `AssumePod` → async `bindingCycle`).  
**Also:** godot (`SceneTree::process` then `RenderingServer::sync`/`draw`), tensorflow (`ImmutableExecutorState` precompute vs ephemeral `ExecutorState` run), obs-studio (encode service separate from output transport).

## C9 — Memoize with fingerprints and deps, not full wipe

**Context:** Multi-pass analysis or dispatch that re-runs when a small input changes.

**Do:** Key caches by stable fingerprints / structural IDs. Record dependencies so unchanged subgraphs stay green (or skip re-`Init`). Check the cache under the same lock that starts work so parallel workers don’t duplicate jobs.

**Don’t:** Invalidate everything on every edit, or start a parallel job without checking the in-flight/cache table.

**From:** rustc (dep-graph green/red + on-disk query cache).  
**Also:** tensorflow (`Fprint128` kernel cache), TypeScript (`Relation.results` + expression cache with flow-stack isolation).

## C10 — Batch across a language or process boundary

**Context:** Hot path crosses JNI, Mojo/IPC, FFI, or process edges per tiny mutation.

**Do:** Accumulate into a compact command/payload buffer (or one message) and cross once per tick/commit. Deliver to the smallest scope that needs it (frame, surface, peer).

**Don’t:** One round-trip per mutation or broadcast to every consumer when one frame/peer suffices.

**From:** react-native (int-buffer mount opcodes; one JNI batch per commit).  
**Also:** electron (frame-scoped IPC; `SerializedValue` payloads), Ladybird (coalesced `request_rendering_update`).

## Not promoted (yet)

Parked — useful notes, not default rules: Redis single-thread + `dict` as a service shape; GPU/glyph atlas specifics; ACME/TLS automation; PubGrub internals; Linux CFS/EEVDF internals (steal is C5/C8-shaped, not the rbtree); full Go G/M/P model (steal is C7-shaped wakep/queues); Ladybird Rust↔C++ borrow/reentrancy specifics.

Optional always-on rule pointing here only if C2/C3/C8 keep showing up in reviews.

**Source campaign:** [`research/2026-09-30-arch-perf-explore/`](../../research/2026-09-30-arch-perf-explore/) — synthesis: [`prompts/synthesis.md`](../../research/2026-09-30-arch-perf-explore/prompts/synthesis.md).
