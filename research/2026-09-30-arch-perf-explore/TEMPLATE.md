---
repo: owner/name
url: https://github.com/owner/name
clone_path: research/2026-09-30-arch-perf-explore/clones/<dir>
sha: <git rev-parse HEAD>
indexed: codegraph # or grep-fallback
index_state: complete # complete | partial | failed | n/a
wall_clock_min: 0
status: partial # complete | partial | aborted | blocked
---

# <dir> — arch/perf craft note

## Method

<!-- How indexed; any fallback. -->

## 1. Boundary

<!-- Entry symbol(s) + path:LINE cite. -->

## 2. Hot path

<!-- Entry → leaf call chain with named symbols + cites. -->

## 3. Seams

<!-- ≥1 deep module + ≥1 glue layer + why; cites. -->

## 4. Concurrency

<!-- Mechanism + cite; or N/A — reason + proving cite. -->

## 5. Structures & algos

<!-- Concrete DS/algo + cite on/near hot path. -->

## 6. Leverage

<!-- Lang or OS facility + cite; tie to hot path or seam. -->

## 7. Steal

<!-- One reuse + one avoid, each with cite; optional where-in-your-stack. -->

## Gaps / open

<!-- Unanswered or uncertain. -->
