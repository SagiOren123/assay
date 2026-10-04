---
repo: microsoft/PowerToys
url: https://github.com/microsoft/PowerToys
clone_path: research/2026-09-30-arch-perf-explore/clones/PowerToys
sha: 66ac051
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# PowerToys — arch/perf craft note

## Method

**Scope:** FancyZones module interface + drag/snap path — not all utilities. Shallow + codegraph.

## 1. Boundary

Runner loads modules via `PowertoyModuleIface`; FancyZones `powertoy_create` → `FancyZonesModuleInterface`. Core logic in `FancyZones` (`FancyZones.cpp:216`).

## 2. Hot path

WinHook / input → `MoveSizeStart/Update/End` → `WindowMouseSnap` + `DraggingState` → zone layout apply. Reentrant hooks **post** to FancyZones window (`VirtualDesktopChanged` → `PostMessage` `:473-475`) so WndProc owns non-reentrant work.

## 3. Seams

**Deep:** FancyZonesLib (layouts, work areas). **Glue:** module DLL iface + settings observer. Other toys are separate processes/Dlls (Runner monitors PID, GPO gates).

## 4. Concurrency

UI thread + hook callbacks; PostMessage to escape reentrancy; Always `Disable` dragging state even if snapper null (stuck-state comment `:516-518`).

## 5. Structures & algos

Per-monitor work areas; layout templates/hotkeys; AppZoneHistory; monitor-rotation chord state.

## 6. Leverage

Win32 hooks + COM/winrt implements; GPO kill-switches at Main; BufferedPaint.

## 7. Steal

**Reuse:** Post work off reentrant hooks (Pass1 C5). Module interface so one tool crash doesn’t take the runner (process isolation pattern).  
**Avoid:** Doing heavy layout logic directly inside WinHookProc.

## Gaps / open

Runner process model / IPC to settings UI not opened.
