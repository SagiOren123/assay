---
repo: zed-industries/zed
url: https://github.com/zed-industries/zed
clone_path: research/2026-09-30-arch-perf-explore/clones/zed
sha: 15dc0e9
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# zed — arch/perf craft note

## Method

Shallow clone + codegraph (2135 files). Explored gpui `Application` / Editor↔Workspace / headless benches.

## 1. Boundary

gpui `Application::run` owns platform event loop (`gpui/src/app.rs:237-246`). Editors live in Workspace panes; CLI detects bundle and forwards. Headless mode for evals/benchmarks.

## 2. Hot path

Platform event → `ApplicationHandle::update` (RefCell, non-reentrant `:162-165`) → view tree → GPU present. Text: Buffer entity → Editor find/replace as async `Task` (`editor_benchmarks` shows `find_matches` await). Project LSP/git as background tasks with `detach_and_notify_err`.

## 3. Seams

**Deep:** gpui (GPU UI toolkit). **Deep:** editor/buffer/multi-buffer. **Glue:** workspace layout; project/LSP; agent crates. Weak `workspace` handle from Editor (`editor.rs:3086-3088`).

## 4. Concurrency

gpui tasks (`cx.spawn` / `spawn_in`); AsyncApp weak handle across awaits; headless `gpui_platform::headless().run` for CI. RefCell forbids nested update — must hop via async.

## 5. Structures & algos

Entity/Context reactive graph; Anchor-based ranges for stable edits; SearchQuery text/regex; WorkspaceId serialization.

## 6. Leverage

Custom GPU UI (not Electron/WebView); Rust end-to-end; headless same stack for agent evals.

## 7. Steal

**Reuse:** Single-threaded update with explicit async hop (like lazygit UI thread) — Pass1 C3. Weak parent handles so panes don't leak. Same runtime headless for reproducible perf tests.  
**Avoid:** Nested `update` (RefCell panic); blocking LSP on the UI update path.

## Gaps / open

GPU damage/present path and rope/buffer CRDT details not opened; collaboration CRDT skimmed.
