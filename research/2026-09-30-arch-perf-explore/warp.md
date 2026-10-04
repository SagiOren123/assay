---
repo: warpdotdev/warp
url: https://github.com/warpdotdev/warp
clone_path: research/2026-09-30-arch-perf-explore/clones/warp
sha: 7cef787
indexed: codegraph
index_state: complete
wall_clock_min: 25
status: complete
---

# warp — arch/perf craft note

## Method

**Scope:** block-based shell transcript — local PTY read → `TerminalModel` / `BlockGrid` → `BlockListElement` paint → `render_grid`. Public tree is full OSS Warp client (Rust workspace); README: UI MIT, remainder AGPL. Shallow + codegraph.

## 1. Boundary

PTY thread: `TerminalManager::start_pty_event_loop` wires `Arc<FairMutex<TerminalModel>>` into `warp_terminal::local_tty::EventLoop` (`app/src/terminal/local_tty/terminal_manager.rs:885-896`; `crates/warp_terminal/src/local_tty/event_loop.rs:328-341`). `TerminalModel` is ANSI sink (`app/src/terminal/local_tty/mod.rs:25-28`). Remote mirrors parse in `process_pty_bytes` (`app/src/terminal/remote_tty/event_loop.rs:225-229`).

## 2. Hot path

PTY readable → `EventLoop::pty_read` batches into `READ_BUFFER_SIZE`, locks model, `ansi::Processor::parse_bytes` (`event_loop.rs:214-259`; `crates/warp_terminal/src/model/ansi/mod.rs:397-409`) → coalesced `send_wakeup_event` (`event_loop.rs:278-281`; `event_listener.rs:66-69`) → main `BlockListElement::paint` → `draw_block` → `BlockGrid::draw` → viewport-culled `render_grid` (`block_list_element.rs:3729-3740`, `4070-4071`; `blockgrid_renderer.rs:110-166`; `grid_renderer.rs:288-319`).

## 3. Seams

**Deep:** `crates/warp_terminal` — alacritty-derived PTY/ANSI/`GridHandler`. **Deep:** `grid_renderer.rs` / `blockgrid_renderer.rs`. **Glue:** `Block` / `TerminalModel` blocklist in `app` + `BlockListElement` orchestration.

## 4. Concurrency

`"PTY reader"` + `mio::Poll` (`event_loop.rs:44-56`). Shared `Arc<FairMutex<TerminalModel>>`. Parse caps lock at `MAX_LOCKED_READ` + `FairMutexGuard::bump` (`:28-30`, `:269-275`); `try_lock` when buffer full (`:242-247`). Wakeups coalesce under flood (`event_listener.rs:18-21`). Paint holds `model.lock()` for full pass (`block_list_element.rs:3740`) — PTY can stall if UI is slow.

## 5. Structures & algos

`BlockGrid` `OnceLock` query caches (`blockgrid.rs:44-54`); viewport `hidden_rows_above/below` (`blockgrid_renderer.rs:110-122`); `CellGlyphCache` per paint (`cell_glyph_cache.rs:16-18`); `find_dirty_rows_range` (`grid_handler.rs:467-473`); ligature path gated (`grid_renderer.rs:320-324`).

## 6. Leverage

mio edge-triggered PTY; large `READ_BUFFER_SIZE` (`0x4_0000`); parking_lot `FairMutex` + `bump`; `try_send` coalesced wakeups.

## 7. Steal

**Reuse:** bound work under fair lock + bump + coalesced wakeups; viewport-limited render.  
**Avoid:** coarse mutex across entire frame paint while writer needs same lock — prefer snapshot-then-unlock (alacritty-style) over paint holding `FairMutex` (`block_list_element.rs:3740` vs `event_loop.rs:242-275`).

## Gaps / open

Scene→GPU submit not traced. ConPTY vs Unix only partially compared. AI blocklist out of scope.
