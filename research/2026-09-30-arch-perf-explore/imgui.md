---
repo: ocornut/imgui
url: https://github.com/ocornut/imgui
clone_path: research/2026-09-30-arch-perf-explore/clones/imgui
sha: 46ff5a7aab3c091fe8e4e427fea2cabffcf0478d
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# imgui — arch/perf craft note

## Method

Shallow clone + codegraph. Explored `NewFrame` / `Render` / `ImDrawList` / `ImGuiContext`.

## 1. Boundary

App loop calls `ImGui::NewFrame` → widgets (`Begin`/…) → `ImGui::Render` (`imgui.cpp:6229`) → backend `ImGui_Impl*_RenderDrawData`. No OS windowing inside core.

## 2. Hot path

Per frame: build UI into window `DrawList`s → `Render` aggregates root windows into `ImDrawData` (`:6254-6266`) → backend submits GPU commands. Widgets emit primitives via `window->DrawList->Add*` (e.g. `RenderFrame` `:4073-4083`).

## 3. Seams

**Deep:** `imgui.cpp` / `imgui_draw.cpp` — immediate-mode core + draw lists. **Glue:** `backends/imgui_impl_*` — platform/renderer. Context is global `GImGui` / `ImGuiContext` (`imgui_internal.h:2269`).

## 4. Concurrency

Typically single-threaded UI; frame scope flags (`WithinFrameScope`). No internal worker pool — CPU builds draw data each frame.

## 5. Structures & algos

`ImDrawList` vertex/index buffers; `ImDrawData` cmd lists; font atlas/baked fonts; retained *draw* data rebuilt each frame (immediate UI, not retained widget tree).

## 6. Leverage

Immediate mode: app state is source of truth; UI is a function of state each frame. Backend split keeps core GPU-agnostic (`Render` comment `:6226-6228`).

## 7. Steal

**Reuse:** Separate “build command list” from “submit to GPU” (`Render` vs `Impl_RenderDrawData`) — same as snapshot-then-render (Pass1 C5).  
**Avoid:** Putting platform/GPU calls inside widget code; backends exist so core stays portable.

## Gaps / open

Multi-viewport / docking internals not deep-dived; tessellation heuristics only skimmed.
