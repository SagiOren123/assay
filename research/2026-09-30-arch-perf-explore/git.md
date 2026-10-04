---
repo: git/git
url: https://github.com/git/git
clone_path: research/2026-09-30-arch-perf-explore/clones/git
sha: a018953
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# git — arch/perf craft note

## Method

**Scope:** pack generate / index-pack / send-pack path — not all of porcelain. Shallow + codegraph (1016 files).

## 1. Boundary

Builtins via `git.c` cmd table: `cmd_pack_objects`, `cmd_index_pack`, `cmd_diff`. Push path: `send_pack` → `pack_objects` (`send-pack.c:61-100`) → `odb_generate_pack`.

## 2. Hot path

Enumerate wants/haves → delta search (`--window` / `--depth` / `--threads` in `cmd_pack_objects`) → write pack → peer `index-pack` builds idx (+ optional rev-index). Thin packs fill missing bases on receive (`--fix-thin`).

## 3. Seams

**Deep:** odb pack generator + delta window. **Deep:** index-pack object_entry / fsck walk. **Glue:** builtins + packet/sideband protocol (`send_sideband`).

## 4. Concurrency

`delta_search_threads` for parallel delta matching; index-pack can use threads historically; send-pack async demux for sideband. Mostly process-isolated helpers historically (fork pack-objects); newer path uses in-process `odb_generate_pack`.

## 5. Structures & algos

OID arrays for haves/wants; sliding window delta; OFS_DELTA vs REF_DELTA; pack idx + rev-index; bitmap optional (`disable_bitmaps`).

## 6. Leverage

Content-addressed ODB; reuse existing deltas/objects flags; thin pack + negotiate commons (`push.negotiate`); progress regions via trace2.

## 7. Steal

**Reuse:** Negative boundaries (haves) + positive wants before packing (Pass1 C6 enumerate vs execute). Bound delta search with window/memory/depth knobs (C1).  
**Avoid:** Full repack without reuse flags; unbounded delta window on huge trees.

## Gaps / open

Exact delta-search loop / multithread partition not opened; commit-graph / multi-pack-index skipped.
