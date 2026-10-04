---
repo: tw93/Pake
url: https://github.com/tw93/Pake
clone_path: research/2026-09-30-arch-perf-explore/clones/Pake
sha: c936f02f5ca543c764c0d5fd908df1cbf9040a4a
indexed: codegraph
index_state: complete
wall_clock_min: 12
status: complete
---

# Pake — arch/perf craft note

## Method

Shallow clone + codegraph. Explored Tauri `run_app` and Node builders.

## 1. Boundary

CLI (`bin/`) builders prepare URL → `tauri build`. Runtime: `run_app` (`src-tauri/src/lib.rs:284`) loads Pake/Tauri config and `tauri::Builder::default()`.

## 2. Hot path

Not a compute hot path — packaging: detect package manager → cargo/tauri compile → copy artifacts (`BaseBuilder` / platform builders). Runtime: WebView loads remote URL with optional tray/hide-on-close.

## 3. Seams

**Deep:** Tauri/WebView shell. **Glue:** TypeScript builders (Linux/Mac/Win) + Rust setup/config (`PakeConfig`, capabilities).

## 4. Concurrency

Build is sequential per-target with optional isolate-failures on multi-target Linux (`LinuxBuilder.ts:94-124`). Runtime uses Tauri’s event loop.

## 5. Structures & algos

Config-driven window list; remote capability origins; artifact recording for JSON report. Linux WebKit env workarounds (dmabuf/compositing flags).

## 6. Leverage

Tauri (Rust + system WebView) instead of bundling Chromium — thin native wrapper pattern. Env knobs for broken Wayland/WebKit combos.

## 7. Steal

**Reuse:** Prefer OS WebView + thin native shell when the “app” is mostly a URL (resource cost vs Electron).  
**Avoid:** Shipping a full browser runtime for a single-site wrapper without need.

## Gaps / open

IPC/invoke surface and injection injection of custom JS not fully traced.
