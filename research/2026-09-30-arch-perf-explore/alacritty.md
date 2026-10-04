---
repo: alacritty/alacritty
url: https://github.com/alacritty/alacritty
clone_path: research/2026-09-30-arch-perf-explore/clones/alacritty
sha: d692748d3f61253ebe9f5094320120d22f6a046f
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# alacritty — arch/perf craft note

## Method

Shallow clone + `codegraph init` (93 files). Explored damage/glyph/draw/event-loop via codegraph; spot-read `main.rs`.

## 1. Boundary

`main` (`alacritty/src/main.rs:69`) builds a winit `EventLoop`, loads config, spawns PTY I/O (`IoListener::spawn` around `:190`), and drives window/event handling. PTY parsing lives in `alacritty_terminal::event_loop::EventLoop` (`event_loop.rs:46`) on a dedicated path with `polling::Poller`.

## 2. Hot path

PTY bytes → terminal `EventLoop` updates `Term` under `FairMutex` → UI draw: `Display::draw` (`display/mod.rs:775`) collects `RenderableContent`, merges `TermDamage` into `DamageTracker` (`:804-812`), drops the terminal lock early (`:814-815`), then GPU-renders glyphs/rects. Glyphs come from `GlyphCache` / texture atlas; rects via `Renderer::draw_rects` (`renderer/mod.rs:243`).

## 3. Seams

**Deep:** `alacritty_terminal` — grid, damage, PTY event loop isolated from GL.

**Deep:** `renderer` — OpenGL glyph atlas + rect programs (`glyph_cache.rs`, `atlas.rs`, `rects.rs`).

**Glue:** `alacritty` crate `Display` / `window_context` bridges Term ↔ GPU and owns `DamageTracker` (`damage.rs:16`).

## 4. Concurrency

UI thread owns winit loop; PTY I/O on separate event loop with channel + poller (`EventLoop` fields `poll`/`rx`/`tx`, `event_loop.rs:47-54`). Terminal state shared via `Arc<FairMutex<Term>>` (`:51`). Draw holds the mutex only long enough to snapshot cells/damage, then releases before GL work (`display/mod.rs:814-815`).

## 5. Structures & algos

- **Damage tracking** — double-buffered `FrameDamage` (`frames: [FrameDamage; 2]`, `damage.rs:25`) with full vs line/rect damage; `swap_damage` advances frames (`:58-62`).
- **`GlyphCache`** — `HashMap<GlyphKey, Glyph>` plus rasterizer; preloads ASCII 32–126 (`glyph_cache.rs:46-123`).
- **Texture atlas** packing for glyphs (`atlas.rs:118-139`).
- **Batched rect vertices** cleared and rebuilt per draw (`rects.rs:332-357`).

## 6. Leverage

**OpenGL** for GPU text/rects (`gl::` calls in renderer). **winit** for cross-platform window events. **Damage-driven redraw** so compositor work tracks changed cells (`TermDamage` → `DamageTracker`). Early mutex drop so PTY thread is not blocked during GPU (`display/mod.rs:814-815`).

## 7. Steal

**Reuse:** Snapshot under lock, render unlocked (`Display::draw` pattern). Same for any UI over a hot shared model.

**Avoid:** Full-frame redraw every PTY byte — alacritty tracks partial damage (`TermDamage::Partial`); ignoring damage is the anti-pattern for terminal/editors.

## Gaps / open

- Exact vsync / swapchain path and Wayland/X11 damage protocols not traced.
- Shader selection (GLES2 vs GLSL3) only noted via glyph modules.
