---
repo: WerWolv/ImHex
url: https://github.com/WerWolv/ImHex
clone_path: research/2026-09-30-arch-perf-explore/clones/ImHex
sha: f2d432dfd6c0b4e56b26f5e2851dd2a9f72cbe23
indexed: codegraph
index_state: complete
wall_clock_min: 12
status: complete
---

# ImHex — arch/perf craft note

## Method

Shallow clone + codegraph (758 files). Explored Provider / TaskManager APIs.

## 1. Boundary

Desktop hex editor: `libimhex` core + plugins. Data accessed only through `Provider` (`provider.hpp`) — file/memory/disk/remote implementations. UI is ImGui-based views.

## 2. Hot path

Open Provider → paged reads (`getPageSize` / `setCurrentPage`, MaxPageSize constant) → overlays/patches applied on read (`applyOverlays`) → hex view paints visible window. Long work via `TaskManager::createTask` / background / blocking variants (`task_manager.hpp:176-210`).

## 3. Seams

**Deep:** Provider + undo stack + pattern language (plugins). **Glue:** TaskManager UI footer; plugin views. CachedProvider / ConcatenatedProvider compose providers.

## 4. Concurrency

Async Task with atomics for progress/interrupt (`m_shouldInterrupt`, `m_currValue`); interrupt via exception (`TaskInterruptor`). UI thread vs background tasks; blocking tasks show modal.

## 5. Structures & algos

Paged provider windowing; overlay list on read path; undo/redo operation stack; OpenResult as success/fail/warn/redirect variant.

## 6. Leverage

ImGui; pluggable providers so huge files never need full mmap into UI; pattern matching plugins.

## 7. Steal

**Reuse:** Abstract storage behind Provider + page window (don't load entire file into view) — Pass1 C4. First-class cancellable Task with progress for long analyzes.  
**Avoid:** Binding UI directly to raw FILE*/mmap without paging; uncancellable background work on multi-GB files.

## Gaps / open

Exact ViewHexEditor draw loop and pattern-language VM not opened this pass.
