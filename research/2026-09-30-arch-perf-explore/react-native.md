---
repo: facebook/react-native
url: https://github.com/facebook/react-native
clone_path: research/2026-09-30-arch-perf-explore/clones/react-native
sha: 245bbfa
indexed: codegraph
index_state: complete
wall_clock_min: 22
status: complete
---

# react-native — arch/perf craft note

## Method

**Scope:** bridge/Fabric only — JSI `UIManagerBinding` / `RuntimeScheduler`, C++ `Scheduler`→`UIManager`→`ShadowTree` commit, platform seam (Android JNI int-buffer + iOS `RCTSurfacePresenter`). Not legacy bridge, Metro, or app JS. Shallow + codegraph. Paths under `packages/react-native/`.

## 1. Boundary

Android: `FabricUIManagerBinding.register` → `installFabricUIManager` (`ReactAndroid/.../FabricUIManagerBinding.kt:92-108`; `ReactCommon/.../FabricUIManagerBinding.cpp:580-600`). C++: `Scheduler` is `UIManagerDelegate`; binding is `SchedulerDelegate`. iOS: `RCTSurfacePresenter` holds `RCTScheduler` under mutex (`ReactApple/.../RCTSurfacePresenter.mm:128-132`).

## 2. Hot path

React commit → `ShadowTree::commit` / `tryCommit` → `mount` (`ReactCommon/react/renderer/mounting/ShadowTree.cpp:303-335`, `488-492`) → `UIManager::shadowTreeDidFinishTransaction` (`.../uimanager/UIManager.cpp:658-666`) → `Scheduler::uiManagerDidFinishTransaction` sync or `RuntimeScheduler::scheduleRenderingUpdate` (`.../scheduler/Scheduler.cpp:299-320`). Android: `FabricMountingManager::executeMount` → JNI `scheduleMountItem` → UI `DispatchUIFrameCallback.doFrameGuarded` → `IntBufferBatchMountItem.execute` (`FabricMountingManager.cpp:580-861`; `FabricUIManager.java:933-986`, `:1642-1684`; `IntBufferBatchMountItem.kt:68-69`).

## 3. Seams

**Deep:** C++ renderer (`ShadowTree`, `MountingCoordinator::pullTransaction` — `MountingCoordinator.cpp:71-93`). **Deep:** Java/Kotlin view layer. **Glue:** JNI batch opcodes (`MountItem.h:44-50`); feature-flagged push vs pull (`FabricUIManagerBinding.cpp:730-765`). iOS skips int-buffer; main-queue prop updates (`RCTSurfacePresenter.mm:192-213`). Events: `Scheduler` → `UIManagerBinding::dispatchEvent` (`Scheduler.cpp:85-98`).

## 4. Concurrency

`RuntimeExecutor` + `RuntimeScheduler` coalesce rendering updates (`Scheduler.cpp:312-317`). Shadow commits: revision locks / retry (`ShadowTree.cpp:308-333`). Android: commit thread builds batch; UI thread via Choreographer (`FabricUIManager.java:1618-1620`). `executeMount` holds `commitMutex_` (`FabricMountingManager.cpp:585-586`). Binding `shared_mutex` on install (`FabricUIManagerBinding.cpp:43-47`).

## 5. Structures & algos

MountingCoordinator latest-revision + diff (`MountingCoordinator.cpp:39-52`, `71-93`); ordered mutation vectors → compact int/object opcode buffers (`IntBufferBatchMountItem.kt:353-365`); per-surface merge on push model (`FabricUIManagerBinding.cpp:693-706`); revision merge (`ShadowTree.cpp:495-608`).

## 6. Leverage

Shared C++ Fabric across platforms; one JNI batch per commit; preallocated views skip Create; RuntimeScheduler off critical UI apply; Systrace/ReactMarker spans.

## 7. Steal

**Reuse:** coordinator pull + UI apply; coalesce per-surface callbacks; compact cross-language opcode buffers; Choreographer one-frame dispatcher.  
**Avoid:** `pullTransaction` on wrong thread (`FabricUIManagerBinding.cpp:684-687`); holding mount mutex across re-entrant scheduler calls without merge-by-surface.

## Gaps / open

Legacy MessageQueue/TurboModule not walked. Yoga/layout treated as black box. New Architecture flag matrix not enumerated.
