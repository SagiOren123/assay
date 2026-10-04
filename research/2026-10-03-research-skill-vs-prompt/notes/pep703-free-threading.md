# PEP 703: optional GIL (free-threaded CPython), status as of 2026-10-03

Primary sources only. The "Unverified / discrepancies" section at the end lists claims I could not confirm and places where sources disagree.

## 1. The proposal

- **What it proposes.** PEP 703 adds a `--disable-gil` build configuration to CPython. It also makes the interpreter changes needed for thread safety without the GIL. Status is Final, Python-Version 3.13. https://peps.python.org/pep-0703/
- **Build config.**
  - `--disable-gil` is a configure flag. It defines the `Py_GIL_DISABLED` macro and adds `"t"` to `sys.abiflags`. It was added in 3.13. https://docs.python.org/3/using/configure.html
  - The default CPython build stays GIL-enabled. The free-threaded build is opt-in. https://peps.python.org/pep-0703/
  - The free-threaded build requires mimalloc. `--without-mimalloc` cannot be combined with `--disable-gil`. https://docs.python.org/3/using/configure.html
- **Motivation.** The GIL blocks parallelism in AI/ML and scientific workloads (NumPy, PyTorch, scikit-learn). It also forces multi-process workarounds. https://peps.python.org/pep-0703/
- **Compatibility approach.**
  - Free-threaded builds are not ABI compatible with the standard build or the stable ABI. The cause is the changed object header needed for biased reference counting. https://peps.python.org/pep-0703/
  - Extensions must be built separately for the free-threaded build. The PEP says: "At least for some time, there will be two versions of Python requiring separately compiled C-API extensions." https://peps.python.org/pep-0703/
  - C extensions that relied on the GIL need explicit locking. https://peps.python.org/pep-0703/
  - Extensions declare support through the `Py_mod_gil` slot, which was added in 3.13. If an extension does not declare support, importing it enables the GIL at runtime. https://docs.python.org/3/c-api/module.html
  - Extensions that cannot be used safely get the GIL turned back on, unless the user forces it off with `PYTHON_GIL=0` or `-X gil=0`. https://docs.python.org/3.13/whatsnew/3.13.html#whatsnew313-free-threaded-cpython
- **Acceptance conditions.**
  - The Steering Council accepted PEP 703 on 2023-10-24. Thomas Wouters posted the announcement for the whole Council. https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075
  - The proviso, also quoted in the PEP header: "the rollout be gradual and break as little as possible, and that we can roll back any changes that turn out to be too disruptive – which includes potentially rolling back all of PEP 703 entirely". https://peps.python.org/pep-0703/
  - The announcement defines three phases:
    - Phase I is experimental, build-time option only, and should last at least one major release.
    - Phase II is supported but not default.
    - Phase III makes free-threading the default build, and the SC decides when.
    - It also lists requirements before leaving Phase I: a unified ABI across both builds, free-threaded buildbots on major platforms, and CI checks.
    - Source: https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075
- **Performance claim in the PEP.** Overhead on the `--disable-gil` build, as stated in the PEP:

  | Scenario | Intel Skylake | AMD Zen 3 |
  |---|---|---|
  | Single-threaded | 6% | 5% |
  | Multi-threaded | 8% | 7% |

  Source: https://peps.python.org/pep-0703/. I read these figures through a page summary, not a verbatim quote, so re-check them.

## 2. Implementation

All items below are described in https://peps.python.org/pep-0703/ unless another URL is given.

- **Biased reference counting.**
  - Each object has an owning thread id, a non-atomic local count, and an atomic shared count.
  - Source of the header layout (`Include/object.h` in the 3.14 branch): `ob_tid`, `ob_flags`, `ob_mutex` (a per-object `PyMutex`), `ob_gc_bits`, `ob_ref_local` (uint32), `ob_ref_shared` (Py_ssize_t). https://raw.githubusercontent.com/python/cpython/3.14/Include/object.h
  - `Py_INCREF` and `Py_DECREF` (`Include/refcount.h`, 3.14) use the non-atomic local count when `_Py_IsOwnedByCurrentThread(op)` is true. Otherwise they use an atomic add on the shared count. When the local count hits zero, `_Py_MergeZeroLocalRefcount` runs. https://raw.githubusercontent.com/python/cpython/3.14/Include/refcount.h
- **Immortalization.**
  - Free-threaded builds mark immortal objects with `ob_ref_local == UINT32_MAX` (`_Py_IMMORTAL_REFCNT_LOCAL`). https://raw.githubusercontent.com/python/cpython/3.14/Include/refcount.h
  - The mechanism is conceptually from PEP 683 (immortal objects, Final, 3.12). https://peps.python.org/pep-0683/ That PEP does not mention PEP 703. It only mentions per-interpreter GIL use cases.
  - Free-threaded Python also immortalizes code constants (numeric, string and tuple literals) and strings interned by `sys.intern()`. https://docs.python.org/3.14/howto/free-threading-python.html
- **Deferred reference counting.**
  - Functions, code objects, modules and methods skip refcount changes from interpreter stacks. They are freed only by the GC. https://peps.python.org/pep-0703/
  - In the 3.14 GC source, `_PyObject_HasDeferredRefcount()` identifies such objects. `disable_deferred_refcounting()` is applied to unreachable ones so they are collected. https://raw.githubusercontent.com/python/cpython/3.14/Python/gc_free_threading.c
- **mimalloc.**
  - It replaces pymalloc in the free-threaded build. https://peps.python.org/pep-0703/ and https://docs.python.org/3/using/configure.html
  - The GC walks per-thread mimalloc heaps (`gc_visit_heaps()`, using `mi_heap_visit_blocks`) instead of linked lists. https://raw.githubusercontent.com/python/cpython/3.14/Python/gc_free_threading.c
  - Objects must be allocated only through the object allocator domain. Buffers should use `PyMem_Malloc`. https://docs.python.org/3.14/howto/free-threading-extensions.html
- **Thread-safe containers and per-object locks.**
  - `dict`, `list` and `set` use internal locks. https://docs.python.org/3.14/howto/free-threading-python.html That page also recommends explicit `threading.Lock` over relying on those internal locks.
  - Critical sections (`Py_BEGIN_CRITICAL_SECTION`) are a deadlock-avoidance layer over per-object locks. They are suspended if the thread blocks. They expand to plain braces in GIL-enabled builds. `PyMutex` and critical sections were added in 3.13. https://docs.python.org/3/c-api/synchronization.html
  - Optimistic lock-free reads for list and dict are described in the PEP.
- **Stop-the-world GC.**
  - The GC uses `_PyEval_StopTheWorld`/`_PyEval_StartTheWorld`. `merge_refcount()` merges the biased counts during the pause. https://raw.githubusercontent.com/python/cpython/3.14/Python/gc_free_threading.c
  - The PEP describes a single generation (non-generational) design.
  - My page summary of the 3.14 source said the free-threaded GC "does not employ multi-generational collection". I did not read the source line by line to confirm this.
- **Specializing adaptive interpreter.**
  - The PEP says threaded no-GIL programs specialize each bytecode only once, which can reduce performance. https://peps.python.org/pep-0703/
  - In 3.14 the PEP 659 specializing interpreter is enabled in free-threaded mode. https://docs.python.org/3.14/whatsnew/3.14.html#whatsnew314-free-threaded-cpython
- **Borrowed-reference replacements.**
  - The docs recommend strong-reference APIs: `PyList_GetItemRef`, `PyDict_GetItemRef`, `PyDict_GetItemStringRef`, `PyWeakref_GetRef`, `PyImport_AddModuleRef`. https://docs.python.org/3.14/howto/free-threading-extensions.html
  - The PEP's original proposed names were different (`PyList_FetchItem` and similar). The shipped names are the `*Ref` ones above.
- **ABI and tags.**
  - Free-threaded wheels carry a `t` suffix, e.g. `cp314t`. https://docs.python.org/3.14/howto/free-threading-extensions.html
  - The executable is `python3.13t`. https://docs.python.org/3.13/whatsnew/3.13.html#whatsnew313-free-threaded-cpython
  - The extensions HOWTO says: "The free-threaded build does not currently support the Limited C API or the stable ABI." https://docs.python.org/3.14/howto/free-threading-extensions.html
  - PEP 803 (Final, Python 3.15) adds `abi3t`, a stable ABI for free-threaded builds. It makes `PyObject` opaque and uses the `abi3t` extension suffix and wheel tags such as `cp315-abi3.abi3t`. https://peps.python.org/pep-0803/
  - The 3.15 What's New says abi3t needs PEP 697 APIs and the PEP 793 `PyModExport_*` hook. It also says build tools (Setuptools, meson-python, scikit-build-core, Maturin) did not yet support it at the time of writing. https://docs.python.org/3.15/whatsnew/3.15.html#pep-803-stable-abi-for-free-threaded-builds
  - On Windows, from 3.14, build backends must define `Py_GIL_DISABLED` themselves. https://docs.python.org/3.14/whatsnew/3.14.html#whatsnew314-free-threaded-cpython
- **Runtime control.**
  - `PYTHON_GIL=0` or `1` and `-X gil=0` or `1` were added in 3.13. Setting 0 needs a `--disable-gil` build. `-X gil` takes precedence over the environment variable. https://docs.python.org/3/using/cmdline.html
  - `sys._is_gil_enabled()` reports whether the GIL is actually off in the running process. https://docs.python.org/3.13/whatsnew/3.13.html#whatsnew313-free-threaded-cpython
  - `sysconfig.get_config_var("Py_GIL_DISABLED")` returns 1 for a free-threaded build. The HOWTO calls it the recommended way to detect one. https://docs.python.org/3.14/howto/free-threading-python.html
- **Known limitations (3.14 HOWTO).** https://docs.python.org/3.14/howto/free-threading-python.html
  - Accessing `frame.f_locals` of a frame running in another thread may crash.
  - Sharing an iterator across threads can give duplicate or missing items.

## 3. Rollout status

### 3.13 (Phase I, experimental)
- The 3.13 What's New says: "CPython now has experimental support for running in a free-threaded mode... This is an experimental feature". It also warns to "expect some bugs and a substantial single-threaded performance hit". https://docs.python.org/3.13/whatsnew/3.13.html#whatsnew313-free-threaded-cpython
- Official Windows and macOS installers offer an optional free-threaded build. The executable is `python3.13t`. pip 24.1 or newer is needed for packages with C extensions. Same source.
- `python -VV` and `sys.version` contain "experimental free-threading build". Same source.

### 3.14 (Phase II, officially supported)
- PEP 779 sets the criteria for moving from Phase I to Phase II. https://peps.python.org/pep-0779/
  - Phase I is experimental (3.13). Phase II is supported but optional (targeted for 3.14). Phase III makes free-threading the default and needs "community support, willingness, and showing clear benefit".
  - Performance target: at most a 15% single-threaded penalty. The PEP reported about 10% on Linux and Windows and about 3% on macOS.
  - Memory target: at most about 20% higher (geometric mean). The PEP reported 15-20% observed.
  - C API: stable APIs shown through third-party adoption without breaking changes since 3.13, and PEP 387 policy afterward.
  - Internal documentation must improve.
- The Steering Council accepted PEP 779 and removed the "experimental" tag for 3.14. https://discuss.python.org/t/pep-779-criteria-for-supported-status-for-free-threaded-python/84319/123 The post lists six Phase II conditions: C API/ABI and Stable ABI work, rules for new experimental projects, performance and memory guard rails, documentation, preparation for high-level concurrency primitives, and benchmark infrastructure. The guard rail it states is at most 10% degradation, with discussion of up to 15%.
- What changed in 3.14. https://docs.python.org/3.14/whatsnew/3.14.html#whatsnew314-free-threaded-cpython
  - The specializing adaptive interpreter is now enabled in free-threaded mode.
  - Single-threaded overhead is now "roughly 5-10%, depending on the platform and C compiler used".
  - The new `-X context_aware_warnings` flag and `thread_inherit_context` flag both default to true on free-threaded builds. They make `warnings.catch_warnings` safe across threads and tasks.
  - On Windows, extension builds must define `Py_GIL_DISABLED`.
- The 3.14 free-threading HOWTO gives average pyperformance overhead of "about 1% on macOS aarch64 to 8% on x86-64 Linux systems". https://docs.python.org/3.14/howto/free-threading-python.html
- GC note: 3.14.0 to 3.14.4 shipped an incremental GC. From 3.14.5 it was reverted to the generational GC from 3.13, after memory-pressure reports (cpython issue 142516). https://docs.python.org/3.14/whatsnew/3.14.html#whatsnew314-incremental-gc The page does not say whether this affects the free-threaded build's separate GC.

### After 3.14
- 3.15 (documentation shows 3.15.0rc3) adds `abi3t` via PEP 803. https://docs.python.org/3.15/whatsnew/3.15.html#pep-803-stable-abi-for-free-threaded-builds
- PEP 779 expects a stable ABI for free-threading by 3.15. https://peps.python.org/pep-0803/
- **Phase III (free-threading as the default).** The Steering Council wrote that any decision to move to Phase III, "with free-threading as the default or sole build of Python is still undecided, and dependent on many factors both within CPython itself and the community." https://discuss.python.org/t/pep-779-criteria-for-supported-status-for-free-threaded-python/84319/123 I found no primary source scheduling Phase III, and the 3.15 What's New I read does not announce it.

## Unverified / discrepancies
1. **Env var name.** PEP 703 text says `PYTHONGIL`. The shipped, documented name is `PYTHON_GIL` (plus `-X gil`). Use the docs name: https://docs.python.org/3/using/cmdline.html
2. **PEP 779 acceptance date.** The discuss.python.org post fetched says June 15, 2025. The PEP page summary I fetched says June 16, 2025. I did not resolve this.
3. **Overhead numbers by source.**
   - PEP 703: 5-6% single-threaded.
   - PEP 779: about 10% on Linux and Windows, about 3% on macOS.
   - 3.14 What's New: 5-10%.
   - 3.14 HOWTO: 1% to 8%.
   - The sources measure different things. I did not find one authoritative 3.14 figure.
4. **Not retrieved.** The body of the 3.14 What's New section "PEP 779: Free-threaded Python is officially supported" came back truncated, so I did not read what it says about phases.
5. **Source access.** Most pages came through WebFetch's summarizer, not raw reads. Quotes are as returned, but exact wording and the PEP 703 numbers are worth spot-checking.
6. **Not checked.**
   - The `cp313t` tag name, specifically. I confirmed the `t`-suffix pattern through `cp314t` in the 3.14 HOWTO.
   - The 3.13 mimalloc vendored directory. The README URL I tried returned 404.
   - The Phase II "internal documentation" deliverable.
   - The PEP 703 claim that two stdlib tests needed `gc.collect()`.
   - Any 3.15 plan for deferred or other free-threading work beyond `abi3t`.
