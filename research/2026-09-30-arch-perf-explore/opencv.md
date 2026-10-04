---
repo: opencv/opencv
url: https://github.com/opencv/opencv
clone_path: research/2026-09-30-arch-perf-explore/clones/opencv
sha: 70fd477
indexed: codegraph
index_state: complete
wall_clock_min: 20
status: complete
---

# opencv — arch/perf craft note

## Method

**Scope:** `Mat` allocate/copy + `filter2D` + `parallel_for_` — not all modules. Shallow + codegraph (4565 files).

## 1. Boundary

User API: `cv::filter2D(InputArray, OutputArray, …)` (`filter.dispatch.cpp:1499`). Data plane: `Mat::create` / `Mat::copyTo`.

## 2. Hot path

`filter2D`: OCL try → getMat → `_dst.create` → HAL `filter2D` which tries replacement → DFT → ocv fallback (`:1426-1461`). `copyTo`: create dst if needed; continuous 2D uses row `memcpy` / IPP (`copy.cpp:503-525`). `Mat::create` no-ops if same shape/type (`matrix.cpp:923-929`).

## 3. Seams

**Deep:** core Mat/UMat/allocator. **Deep:** imgproc HAL backends. **Glue:** InputArray/OutputArray wrappers; OpenCL/CUDA optional paths.

## 4. Concurrency

`parallel_for_`: top-level parallelizes; **nested calls run serial** via atomic flag (`parallel.cpp:526-547`) — avoids oversubscription. Instrument region MT fork.

## 5. Structures & algos

Mat header + refcounted data; submatrix views (`SUBMATRIX_FLAG`); continuity flag; HAL dispatch ladder (replacement/DFT/ocv); ROI locate for borders.

## 6. Leverage

HAL / IPP / OCL plugs; submatrix views avoid copies; OutputArray create-if-needed pattern.

## 7. Steal

**Reuse:** Backend ladder with fallthrough (Pass1 C1 degrade). Nested-parallel guard (C2). In-place create no-op when size/type match.  
**Avoid:** Unconditional deep copies; nested `parallel_for_` expecting more speedup.

## Gaps / open

GPU Mat upload path only noted; DNN CUDA kernels not scoped.
