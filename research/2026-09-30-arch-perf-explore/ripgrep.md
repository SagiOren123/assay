---
repo: BurntSushi/ripgrep
url: https://github.com/BurntSushi/ripgrep
clone_path: research/2026-09-30-arch-perf-explore/clones/ripgrep
sha: 3fce3b5bb0236da2df6d99672afb8a719642eca7
indexed: codegraph
index_state: complete
wall_clock_min: 25
status: complete
---

# ripgrep — arch/perf craft note

## Method

`codegraph init` on shallow clone; `codegraph status` reported index up to date (118 files, 4029 nodes). Explored via `codegraph_explore` MCP with `projectPath` set to the clone.

## 1. Boundary

CLI entry is `main` in `crates/core/main.rs:44`, which calls `run(flags::parse())`. `flags::parse` (`crates/core/flags/parse.rs:49`) builds `ParseResult<HiArgs>`: low-level lexopt parse → `HiArgs::from_low_args`. `run` (`crates/core/main.rs:78`) switches on `Mode` / thread count and dispatches search, files, index, types, or generate.

## 2. Hot path

Default search (threads > 1):

`run` → `search_parallel` (`crates/core/main.rs:166`) → `WalkBuilder::build_parallel().run(...)` → per-entry `SearchWorker::search` (`crates/core/search.rs:245`) → `search_path` → `grep::searcher::Searcher::search_path` (`crates/searcher/src/searcher/mod.rs:643`) → optionally mmap then `search_slice` / `SliceByLine::run` (`crates/searcher/src/searcher/glue.rs:38`) which loops `fill` + `core.match_by_line`.

Single-thread path is the same worker loop without the parallel walker: `search` (`crates/core/main.rs:113`) iterates `walk_builder()?.build()` sequentially.

## 3. Seams

**Deep:** `crates/ignore` — `WalkParallel` / `Worker` own directory traversal, gitignore stacking, and work-stealing (`crates/ignore/src/walk.rs:1411`, `Worker` at `:1721`). Callers only supply a visitor; ignore policy stays behind `WalkBuilder` / `Ignore`.

**Deep:** `crates/searcher` — byte/line matching + mmap policy (`Searcher::search_path`, `MmapChoice`) independent of CLI flags.

**Glue:** `crates/core` — `HiArgs` converts flags into builders (`walk_builder`, `search_worker`, `searcher` at `crates/core/flags/hiargs.rs:705` / `:721` / `:885`) and wires printers. Perf-sensitive policy (threads, mmap, ignore) is decided here but implemented in the deep crates.

## 4. Concurrency

Multi-threaded by default when `args.threads() != 1`: `run` routes to `search_parallel` (`crates/core/main.rs:89-90`). Parallelism is work-stealing over directory walk (`WalkParallel::run` / `Worker` stack in `crates/ignore/src/walk.rs:1721-1730`), each worker cloning a `SearchWorker` and printing via a shared `BufferWriter`. Shared state is `AtomicBool` match/searched flags and optional `Mutex` stats (`search_parallel` body `:167-224`). Sorting forces single-thread (`hiargs` asserts `threads == 1` when sorting by path, `:922-924`).

## 5. Structures & algos

- **Work-stealing DFS stack** for parallel walk — stack (not channel) to keep peak memory / gitignore matcher count down (`Worker.stack` comment, `crates/ignore/src/walk.rs:1724-1729`).
- **`Gitignore` + `GlobSet`** — compiled glob set with match strategies (literal / basename / extension / prefix / suffix / regex) (`GlobSetMatchStrategy`, `crates/globset/src/lib.rs:654-675`); `Gitignore::matched_stripped` walks match indices in reverse for precedence (`crates/ignore/src/gitignore.rs:259-281`).
- **Line-oriented search core** — `SliceByLine` / `ReadByLine` advancing a `Core` position through buffers (`glue.rs:38-50`).

## 6. Leverage

**OS mmap + sequential advice:** when enabled, `Searcher::search_file_maybe_path` opens an mmap via `MmapChoice::open` and searches the slice (`crates/searcher/src/searcher/mod.rs:689-691`). `open` uses `memmap::Mmap::map`, then on Unix `mmap.advise(Advice::Sequential)` (`crates/searcher/src/searcher/mmap.rs:65-100`). Explicitly disabled on macOS (same file `:72-78`). `HiArgs::searcher` injects `mmap_choice` into the builder (`hiargs.rs:737`).

**Rust ownership / `Clone` workers:** parallel path clones `SearchWorker` per thread instead of sharing a mutable searcher (`main.rs:187`), keeping matcher/searcher state thread-local.

## 7. Steal

**Reuse:** Separate “walk+ignore” and “search bytes” crates; CLI only builds config. Steal for any recursive grep/tooling: put ignore/walk behind a builder API and keep the matcher on a `Matcher`/`Sink` trait boundary so engines can swap (`Searcher::search_path` + `Matcher` bound). In this stack: same shape as agent code-search helpers that should not bake gitignore into the regex engine.

**Avoid:** Treating mmap as unconditionally faster — ripgrep gates it (`MmapChoice`), documents bus-error risk on truncate (`memory_map` WARNING at `mod.rs:492-494`), and disables auto-mmap on macOS (`mmap.rs:72-78`). Blind `Mmap::map` everywhere is the anti-pattern.

## Gaps / open

- Did not deep-dive the regex DFA / `grep-regex` literal optimizations inside `match_by_line`.
- Index search path (`index::read` when `args.index() > 0`) left unexplored — unstable/feature-gated surface.
- Exact default thread count / mmap auto heuristics beyond the macOS disable not fully traced.
