---
repo: microsoft/terminal
url: https://github.com/microsoft/terminal
clone_path: research/2026-09-30-arch-perf-explore/clones/terminal
sha: 4e2b8bd
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# terminal — arch/perf craft note

## Method

**Scope:** Renderer paint thread + VT AdaptDispatch — not whole Cascadia UX. Shallow + codegraph (1248 files).

## 1. Boundary

VT bytes → `StateMachine` / `OutputStateMachineEngine` → `AdaptDispatch` mutates buffer → `Renderer::NotifyPaintFrame` wakes paint thread (`renderer.cpp:128-131`).

## 2. Hot path

`_renderThread` waits enable/timer/redraw → `PaintFrame` with retries/backoff (`:357-400`) → `_PaintFrame` → engine `StartPaint` … `EndPaint`; early `S_FALSE` if nothing dirty (`:479-482`). Continuous redraw requested by engine keeps thread hot.

## 3. Seams

**Deep:** buffer + AdaptDispatch. **Deep:** `IRenderEngine` (GDI/Atlas/…). **Glue:** ConPTY / Cascadia ControlCore. Renderer owns thread + engines list.

## 4. Concurrency

Dedicated render thread; atomic `_redraw` + `til::atomic_notify_one`; exclusive `_threadMutex` on teardown. UI/parser threads signal paint without painting inline.

## 5. Structures & algos

Invalid rect / erase flag; cursor invert rects; line transforms; search/selection spans in `RenderFrameInfo`.

## 6. Leverage

Windows threading + wil events; engine pluggability (GDI vs modern); backoff instead of FAIL_FAST on paint errors (component safety comment `:393-395`).

## 7. Steal

**Reuse:** Latest-wins paint wake (`NotifyPaintFrame` bool) — Pass1 C4 / alacritty C5. Separate parse thread from GPU/GDI paint. Retry with backoff then disable painting rather than crash host.  
**Avoid:** Painting on the VT parser thread; unbounded retry without backoff.

## Gaps / open

AtlasEngine / ConPTY IO path not deep-dived; sixel parser only noted.
