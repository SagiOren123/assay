---
repo: jesseduffield/lazygit
url: https://github.com/jesseduffield/lazygit
clone_path: research/2026-09-30-arch-perf-explore/clones/lazygit
sha: ff375b124d149f03f9156d3720a998cbc04482fa
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# lazygit — arch/perf craft note

## Method

Shallow clone + codegraph. Explored Gui Refresh / controllers / main view pairs.

## 1. Boundary

TUI over git CLI. `Gui` + gocui event loop; controllers handle keys; git via `oscommands`.

## 2. Hot path

Key → controller → often `Refresh(RefreshOptions{Scope: …})` (`refresh_helper.go:83-98`) → scoped model refetch → `PostRefreshUpdate` / `RenderToMainViews` with task types (`RunCommandTask`, `RunDiffRendererTask` in `types/rendering.go`).

## 3. Seams

**Deep:** git command runners + filetree models. **Glue:** controllers + contexts (`MainContext`, staging pairs). UI thread vs worker explicitly guarded (`assertOnUIThread`, `gui_common.go:69-76`).

## 4. Concurrency

UI thread owns ContextMgr; workers must use `RefreshFromWorker`. `RefreshBlockingInput` buffers keys until model/view catch up (`types/common.go:32-41`). Background refreshes can pause.

## 5. Structures & algos

Scoped refresh (FILES/COMMITS/…); main/secondary context pairs; ViewBufferManager for streaming command output into views.

## 6. Leverage

Git as subprocess; gocui; optional external diff renderers cycled at runtime.

## 7. Steal

**Reuse:** Scoped invalidation (`RefreshOptions.Scope`) instead of full redraw (Pass1 C3). Separate UI-thread vs worker refresh entry points to avoid races.  
**Avoid:** Full-repo refresh on every key; touching Context from workers without hop.

## Gaps / open

Exact performRefresh generation/repo-switch guard only partially read; patch-building path skimmed.
