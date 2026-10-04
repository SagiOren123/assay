---
repo: electron/electron
url: https://github.com/electron/electron
clone_path: research/2026-09-30-arch-perf-explore/clones/electron
sha: bc8e748
indexed: codegraph
index_state: complete
wall_clock_min: 18
status: complete
---

# electron — arch/perf craft note

## Method

**Scope:** process model — main ↔ renderer ↔ utility, child-process lifecycle, IPC boundaries (not Chromium GPU/compositor). Shallow + codegraph.

## 1. Boundary

`BrowserWindow` owns `WebContents` in browser process (`shell/browser/api/electron_api_browser_window.cc:69-88`). JS boot branches on `process.type` (`lib/common/init.ts:58-99`). Extra Node child: `utilityProcess.fork` → `ServiceProcessHost` (`lib/browser/api/utility-process.ts:5-93`; `shell/browser/api/electron_api_utility_process.cc:226-256`). Other children observed via `App::BrowserChildProcess*` / `child-process-gone` (`shell/browser/api/electron_api_app.cc:845-901`).

## 2. Hot path

**Renderer → main:** `ipcRenderer.send` → Mojo `Message` → `ipc_dispatch::Message` → `ipcMain` emit (`shell/renderer/api/electron_api_ipc_renderer.cc:76-89`; `shell/browser/api/electron_api_ipc_dispatch.cc:577-647`). **Main → renderer:** `webContents.send` → frame `DeliverMessage` (`shell/browser/api/electron_api_web_contents.cc:5844-5880`). **Utility ↔ main:** `postMessage` over dedicated connector (`utility-process.ts:142-147`).

## 3. Seams

**Deep:** `ipc_dispatch` one-time `Registry` of JS objects (`ipc_dispatch.cc:34-45`, `570-573`). **Glue:** `lib/browser/ipc-dispatch.ts:5-7` `setup({ ipcMain, … })`. **Deep:** `UtilityProcessWrapper` launch + Mojo `NodeService` (`electron_api_utility_process.cc:226-280`). **Thin TS:** `ForkUtilityProcess` stdio/`emit` rewrite (`utility-process.ts:93-123`).

## 4. Concurrency

IPC on browser main thread inside V8 (`ipc_dispatch.cc:577-608`). Cross-process = Mojo. Utility pid→wrapper map + `terminated_` guard (`electron_api_utility_process.cc:73-88`, `294-328`). `TRACE_EVENT` on dispatch (`:584-586`).

## 5. Structures & algos

`SerializedValue` payloads; `BuildArgv` + frame-target collection (`ipc_dispatch.cc:610-647`); string interning via `flat_hash_map` + `v8::Eternal` (`:48-60`); MessagePort entangle (`shell/browser/api/message_port.cc:38-43`).

## 6. Leverage

Content `RenderFrameHost` / `WebContents` frame anchoring; `ServiceProcessHost::Launch` for utility Node; `_linkedBinding` for native modules; `GetProcessTypeNameInEnglish` in gone events.

## 7. Steal

**Reuse:** one-time native registry + JS setup for hot IPC; frame-scoped delivery; utility process for Node/network offload.  
**Avoid:** `sendSync` on latency paths (`ipc_dispatch.cc:649-655`); treating the app as one process — always know `process.type` (`init.ts:93-99`).

## Gaps / open

Renderer Mojo Message handler and preload path not fully line-traced. Service-worker IPC skimmed. Sandbox/`nodeIntegration` matrix not opened. GPU child internals out of scope.
