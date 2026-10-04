---
repo: LadybirdBrowser/ladybird
url: https://github.com/LadybirdBrowser/ladybird
clone_path: research/2026-09-30-arch-perf-explore/clones/Ladybird
sha: 3979c7f9
indexed: codegraph
index_state: complete
wall_clock_min: 22
status: complete
---

# Ladybird — arch/perf craft note

## Method

**Scope:** LibWeb **HTML parse → DOM (Rust tree builder + C++ host) → style/layout stabilization → pre-paint / display-list invalidation → navigable paint entry** — not full event-loop scheduling, not UI compositor/GPU. Shallow + codegraph.

## 1. Boundary

Incremental load: fetch body → `HTMLParser` → Rust document run (`Libraries/LibWeb/HTML/Parser/IncrementalDocumentParser.cpp:49-99`, `114-116`). Frame entry: HTML rendering update step 22 → `LocalNavigable::paint_next_frame_if_needed` (`Libraries/LibWeb/HTML/EventLoop/EventLoop.cpp:766-771`). Document birth wires `StyleComputer` + main-thread event loop (`Libraries/LibWeb/DOM/Document.cpp:619-637`).

## 2. Hot path

**Parse:** `HTMLParser::run` ↔ `rust_html_parser_run_document` with script pause/re-enter (`HTMLParser.cpp:223-260`; `Libraries/LibWeb/HTML/Parser/Rust/src/parser.rs:5642-5672`). **Layout:** `Document::update_layout` → `update_style_and_layout_once` → `layout_arena_update_layout` (`Libraries/LibWeb/Layout/UpdateLayout.cpp:82-140`). **Rust loop:** `host.update_style()` → if up-to-date `prepare_for_rendering`; else `build_layout_tree` (C++) → `run_root_layout` (Rust) (`Libraries/LibWeb/Rust/src/layout/update_layout.rs:311-427`). **Paint:** `paint_next_frame_if_needed` → `update_layout` → `record_display_list_and_scroll_state` → `present_frame` (`LocalNavigable.cpp:6818-6858`).

## 3. Seams

**Deep (Rust):** TreeBuilder + layout `update_layout` / `run_root_layout`. **Glue:** `Document::layout_update_host_callbacks` C callback table (`UpdateLayout.cpp:32-79`). **Deep (C++):** `CSS::update_style` / `StyleComputer` epochs (`UpdateStyle.cpp:836-869`; `StyleComputer.cpp:403-458`). Speculative preload scanner adjacent, not on layout hot path.

## 4. Concurrency

Main document thread (`Document.cpp:637`). Rendering reentrancy: `m_running_rendering_task` + coalesced extra tasks (`EventLoop.cpp:456-459`, `262-270`). Parser avoids Rust `&mut` across C++ script re-entry (`parser.rs:5653-5655`). No parallel layout on this path.

## 5. Structures & algos

Stabilization pass budget (`update_layout.rs:210`, `325-327`); partial relayout before full rebuild (`:342-367`); display-list immutable command bytes + atomic id (`Libraries/LibCompositing/DisplayList/DisplayList.cpp:20-35`); dense `StyleNodeID` → Element (`StyleComputer.cpp:440-445`).

## 6. Leverage

Rust/C++ FFI split for parse+layout compute; style-record epoch/`ScopeGuard` for stable cascade reads (`UpdateLayout.cpp:128-133`); coalesced `request_rendering_update` (`EventLoop.cpp:262-270`).

## 7. Steal

**Reuse:** host-callback stabilization loop with pass budget; early prepare-when-up-to-date; coalesce render requests.  
**Avoid:** assuming parse/layout non-reentrant; holding Rust borrows across C++ host calls.

## Gaps / open

Display-list recorder and formatting-context internals skimmed. Compositor/GPU out of scope. Speculative↔incremental parser interaction not opened.
