---
repo: astral-sh/uv
url: https://github.com/astral-sh/uv
clone_path: research/2026-09-30-arch-perf-explore/clones/uv
sha: 06fdf0cdb591adae479feb5b769b0213eabb229c
indexed: codegraph
index_state: complete
wall_clock_min: 30
status: complete
---

# uv — arch/perf craft note

## Method

Shallow clone (52M) + `codegraph init` (835 files, index up to date in ~1.4s). Explored installer/client/resolve paths via codegraph; spot-read `Concurrency` and `main`.

## 1. Boundary

CLI entry is `uv::main` (`crates/uv/src/lib.rs:3037`, `unsafe fn main`). Global settings build a `Concurrency` knobs object (`settings.rs:117-140`). Commands like `pip`/`sync`/`install` call into `commands::pip::operations::resolve` (`operations.rs:105`) and install planners.

## 2. Hot path

Typical install/sync:

resolve requirements (`operations::resolve` with `RegistryClient`, `FlatIndex`, `InMemoryIndex`, `Concurrency`) → plan cached vs remote (`Planner` in `uv-dispatch` install path `:421-440`) → download/prepare remote wheels (`Preparer` / `DistributionDatabase`) → `Installer::install` (`uv-installer/.../installer.rs:87`) which **rayon-spawns** blocking `install` over `wheels.par_iter()` (`:111-126`, `:172`).

Network metadata fetch goes through `RegistryClient` (`registry_client.rs:223`) with cached HTTP middleware.

## 3. Seams

**Deep:** `uv-resolver` (resolution), `uv-client` (`RegistryClient`), `uv-installer` / `uv-install-wheel` (filesystem links), `uv-cache` (on-disk wheel cache / shards).

**Glue:** `crates/uv` command layer + `uv-dispatch::BuildDispatch` orchestrates resolve→prepare→install for builds (`install` at `uv-dispatch/.../lib.rs:397`).

## 4. Concurrency

Explicit `Concurrency` struct (`uv-configuration/.../concurrency.rs:10-28`): separate limits for **downloads**, **builds**, **installs**, **cache_reads**, each backed by an `Arc<Semaphore>` (`downloads_semaphore` at `:28`, constructed `:65-71`). Settings default downloads via `DEFAULT_DOWNLOADS` and threads via `Concurrency::threads` (`settings.rs:117-140`).

Installer bridges async→rayon: `initialize_rayon_once()` then `rayon::spawn` + oneshot (`installer.rs:111-126`); sync path uses `par_iter().try_for_each` (`:172`).

Client also caps CPU work parsing large index HTML: `parse_concurrency` semaphore (parallelism min 4) and `parse_memory` (8 MiB) (`registry_client.rs:212-215`).

## 5. Structures & algos

- **`Concurrency` + Tokio semaphores** — independent budgets for IO vs CPU phases (`concurrency.rs`).
- **`FlatIndex`** — `FxHashMap<PackageName, Vec<FlatIndexEntry>>` for `--find-links` (`flat_index.rs:25-31`).
- **Cache shards** — wheels indexed under `<index>/<package>/…` (`registry_wheel_index.rs:231-238`).
- **PubGrub-style resolver** lives in `uv-resolver` (not fully unrolled here); command path times resolve with `Instant::now()` (`operations.rs:136`).
- **`HashStrategy`** for collect vs verify policies (`uv-types/.../hash.rs:23-26`).

## 6. Leverage

**Tokio async** for network + **Rayon** for CPU-bound wheel install — bridged deliberately so the async runtime is not blocked (`Installer::install` spawn pattern).

**Hardlinks/clones/`LinkMode`** for wheel install speed (symlink guarded when cache is temporary, `installer.rs:98-103`).

**Process file lock** on environments (`PythonEnvironment::lock`, `environment.rs:311-314`) for cross-process safety.

**HTTP cache middleware** (`CachedClient`) and range-request metadata to avoid full wheel downloads when possible (`metadata_range_request` field on client).

## 7. Steal

**Reuse:** Split concurrency budgets by phase (download vs build vs install) with semaphores (`Concurrency`), not one global thread pool. Steal for any agent that fetches + compiles + writes artifacts.

**Avoid:** Running heavy filesystem installs on the async executor — uv offloads to rayon (`installer.rs:111-126`). Blocking the Tokio runtime with `par_iter` without a bridge is the anti-pattern.

## Gaps / open

- Resolver internals (forking, preferences, conflict sets) not deep-dived.
- Exact default numeric values for `DEFAULT_DOWNLOADS` / thread helpers not copied into the note.
- Build isolation / PEP 517 frontend path only touched via `BuildDispatch`.
