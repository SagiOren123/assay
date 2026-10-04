---
repo: tauri-apps/tauri
url: https://github.com/tauri-apps/tauri
clone_path: research/2026-09-30-arch-perf-explore/clones/tauri
sha: f040897
indexed: codegraph
index_state: complete
wall_clock_min: 12
status: complete
---

# tauri — arch/perf craft note

## Method

Shallow clone + codegraph (541 files). Explored Builder/`manage`/`plugin`/`Invoke` / JS `invoke`.

## 1. Boundary

`Builder::build` → `App` (`app.rs:2408`) with plugins, managed state, event loop. JS: `invoke(cmd, args)` → `__TAURI_INTERNALS__.invoke` (`packages/api/src/core.ts:430`).

## 2. Hot path

WebView call → IPC parse → ACL/`Invoke` (`ipc/mod.rs:211`) → Rust command handler → resolver response. Capabilities gate permissions (`CapabilityBuilder`).

## 3. Seams

**Deep:** runtime-wry / webview. **Deep:** IPC + plugin store. **Glue:** app builder, manage\<T\> typed state (`app.rs:2055-2064`), capability files.

## 4. Concurrency

Tokio tasks for async commands; main thread owns windowing; Channel IPC queue managed as state (`ChannelDataIpcQueue`).

## 5. Structures & algos

Plugin init pipeline; capability→permission ACL; resource table; asset protocol scopes.

## 6. Leverage

OS WebView (vs bundled Chromium); Rust backend; fine-grained capabilities (security as architecture).

## 7. Steal

**Reuse:** Typed `manage` state + plugin boxes; capability ACL on every invoke (Pass1 C2). Thin shell + system WebView (echoes Pake note).  
**Avoid:** Unscoped invoke surface; shipping Chromium when WebView suffices.

## Gaps / open

Isolation pattern / IPC channel backpressure not opened; mobile plugin path only noted.
