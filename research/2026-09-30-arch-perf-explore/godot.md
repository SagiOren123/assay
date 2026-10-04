---
repo: godotengine/godot
url: https://github.com/godotengine/godot
clone_path: research/2026-09-30-arch-perf-explore/clones/godot
sha: cd9c5d5
indexed: codegraph
index_state: complete
wall_clock_min: 22
status: complete
---

# godot — arch/perf craft note

## Method

**Scope:** one display frame — `Main::iteration` → `SceneTree` idle/process (not physics inner loop) → `Object`/`Node` notifications → `RenderingServer` sync/draw. Shallow + codegraph.

## 1. Boundary

`Main::iteration()` (`main/main.cpp:4948`) advances timer, optional physics substeps, then `MainLoop::process` on `SceneTree`. Exit via `RenderingServer::sync()` / `draw()` (`:5103-5124`).

## 2. Hot path

`Main::iteration` → `OS::get_main_loop()->process` (`:5088-5091`) → `SceneTree::process` (`scene/main/scene_tree.cpp:689`) → `flush_transform_notifications` (`:718`) → `_process(false)` (`:720`, `:1260`) → `_process_group` → `notification(NOTIFICATION_PROCESS*)` (`:1234-1247`) → `Object::notification` / `_notification_forward` (`core/object/object.h:727-732`) → `Node::_notification` / `GDVIRTUAL_CALL(_process)` (`scene/main/node.cpp:99-101`) → `MessageQueue::flush` → `RenderingServerDefault::sync`/`draw` (`servers/rendering/rendering_server_default.cpp:439-456`). Transform barrier: `xform_change_list` → `NOTIFICATION_TRANSFORM_CHANGED` before draw (`scene_tree.cpp:201-211`, `:691-698`).

## 3. Seams

**Deep:** `SceneTree` process groups + transform flush. **Deep:** `RenderingServerDefault` `command_queue`. **Glue:** `Main::iteration` timer/input/present gate. **Glue:** `Object::notification` fan-out to C++/GDExtension/script.

## 4. Concurrency

RS `draw` main-thread only (`rendering_server_default.cpp:447-448`). Optional RS thread via `command_queue.sync()`. Optional parallel process groups via `WorkerThreadPool` (`scene_tree.cpp:1313-1330`).

## 5. Structures & algos

`ProcessGroup` with `nodes_copy` snapshot before walk (`:1216-1220`); `SelfList` transform queue (`:201-211`); deferred `MessageQueue` / per-group `call_queue`.

## 6. Leverage

GDCLASS `_get_notification()` pointer skip for empty overrides (`object.h:228-232`); command queue + sync barrier; `AncestralClass` bitfield for fast type tests (`object.h:365-386`).

## 7. Steal

**Reuse:** phased frame with explicit flush barriers (transforms → process → RS sync → draw); snapshot iterators when callbacks mutate the set.  
**Avoid:** `RenderingServer::draw` off-thread (`:447-448`).

## Gaps / open

Physics substep and `_draw`/RD internals not opened.
