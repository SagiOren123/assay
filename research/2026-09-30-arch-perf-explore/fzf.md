---
repo: junegunn/fzf
url: https://github.com/junegunn/fzf
clone_path: research/2026-09-30-arch-perf-explore/clones/fzf
sha: b1be3a8be1b833ce5b92fbbac11637643d60a046
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# fzf — arch/perf craft note

## Method

Shallow clone + `codegraph init` (114 files, index up to date). Explored via `codegraph_explore` with `projectPath` on the clone; spot-checked `matcher.go` / `algo.go` with sed.

## 1. Boundary

`main` (`main.go:57`) parses options (`fzf.ParseOptions`) then calls `fzf.Run(options)`. `Run` (`src/core.go:55`) may divert to tmux/zellij/winpty wrappers, then builds event box, ANSI processor, `ChunkList` / cache, matcher, terminal, and starts the interactive loop.

## 2. Hot path

Interactive filter:

input lines → `ChunkList.Push` → on query change `Matcher.Reset` / `Loop` → `scan` (`src/matcher.go:157`) partitions chunks across goroutines → `Pattern.Match` (`src/pattern.go:302`) per chunk (bitmap cache lookup) → `algo.FuzzyMatchV2` / `V1` (`src/algo/algo.go:722` / `:1022`) → merge/sort → terminal renders matches.

Empty pattern short-circuits to `PassMerger` (`matcher.go:169-171`).

## 3. Seams

**Deep:** `src/algo` — pure fuzzy algorithms (`Algo` func type at `algo.go:322`); no UI or I/O.

**Deep:** `ChunkList` / `ChunkCache` — bounded item storage + query bitmaps (`chunklist.go:5-20`, `cache.go:12-15`).

**Glue:** `src/core.go` `Run` wires reader → chunks → matcher → terminal; `src/terminal.go` is the large TUI surface (event loop / rendering).

## 4. Concurrency

`Matcher` uses `partitions` (default `runtime.NumCPU()`, `matcher.go:61-72`). `scan` spawns `numWorkers` goroutines that claim chunks via `atomic.Int32` (`:175-205`), each with a private `util.Slab`. Progress via `EvtSearchProgress`; cancel via `AtomicBool` + `reqBox.Peek(reqReset)` (`:213-226`). Matcher loop itself is a dedicated goroutine driven by `EventBox` (`Loop` `:81-148`).

## 5. Structures & algos

- **Fixed-size `Chunk` arrays** (`[chunkSize]Item`) for cacheable batches (`chunklist.go:6-8`); snapshot copies first/last chunk for concurrent readers (`Snapshot` `:117-169`).
- **`ChunkBitmap` query cache** — exact key + prefix/suffix search (`cache.go:54-97`) so retyping reuses prior match bits.
- **FuzzyMatchV2** — modified Smith–Waterman for optimal fuzzy score (`algo.go:23-31`, `:722`); falls back to **FuzzyMatchV1** (greedy forward/back scan) when `N*M` exceeds slab capacity or `M > 1000` (`:745-748`).
- **`asciiFuzzyIndex` prefilter** before scoring (`:751`).
- **Slab-allocated score matrices** (`util.Slab` int16/int32 pools, `slab.go:3-11`) avoid per-match heap churn.

## 6. Leverage

**Go goroutines + atomics** for chunk-parallel matching without sharing matcher state (per-worker slab).

**ASCII fast paths / inlined lowercasing** in V1 (`algo.go:1040-1050`) and x86 `runeBytes` / `IndexByteTwo` tricks (`runeindex_x86.go:21-31`) — language-level control over representation (`Chars` keeps ASCII as bytes when possible, `chars.go:129-134`).

**Nonblocking tty reads** via `syscall.Read` / `SetNonblock` (`util_unix.go:83-90`) for the interactive loop.

## 7. Steal

**Reuse:** Cap expensive optimal alignment with a slab budget and fall back to a greedy algo (`FuzzyMatchV2` → `V1` at `algo.go:745-748`). Same idea for any DP-heavy search in agent tooling: bound `n*m`, degrade gracefully.

**Avoid:** One giant shared mutable result buffer across workers — fzf keeps per-partition `sortBuf` / slabs (`matcher.go:73-74`) and merges after. Sharing one score matrix across goroutines would be the footgun.

## Gaps / open

- Terminal redraw / differential UI path not traced in detail (`terminal.go` is huge).
- Default `--algo` selection (v1 vs v2) and exact `chunkSize` constant not recorded.
- Reader/stdin pipeline into `ChunkList` only seen from `Run` setup, not line-by-line.
