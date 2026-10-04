---
repo: gohugoio/hugo
url: https://github.com/gohugoio/hugo
clone_path: research/2026-09-30-arch-perf-explore/clones/hugo
sha: ec69d0e64931715e490ae411cba2b305636d20e0
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# hugo — arch/perf craft note

## Method

Shallow clone + codegraph. Explored `HugoSites.render` / `renderPages` / `pageRenderer`.

## 1. Boundary

CLI `hugo build` → `HugoSites.Build` → render pipeline. Sites × output formats nested loops (`hugo_sites_build.go:426-482`).

## 2. Hot path

Prepare pages (`preparePagesForRender` / `shiftToOutputFormat`) → `renderPages`: walk page tree → worker pool `pageRenderer` (`site_render.go:71-120`) → resolve template → `renderAndWritePage` with **buffer pool** (`bp.GetBuffer`/`PutBuffer`, `site.go:1633-1634`) → publisher.

## 3. Seams

**Deep:** page map / doctree, template store, resources. **Glue:** commands + config segments filter. Multi-site via `HugoSites`.

## 4. Concurrency

`GetNumWorkerMultiplier()` page renderers; channels for pages/errors; cancel via `h.Done()`. Partial re-render / RecentlyTouched for server mode (`BuildCfg`).

## 5. Structures & algos

Radix/doctree walk for pages; per-page `pageOutputs` shifted by format; segment filters; deferred executions post-pass.

## 6. Leverage

Go templates + resource pipeline; live-reload inject only on HTML when watching; generator tag only on home (perf comment `site.go:1672-1674`).

## 7. Steal

**Reuse:** Worker pool over independent pages + pooled render buffers (Pass1 C3/C4). Partial rebuild keyed by touched URLs in server mode.  
**Avoid:** Serial page render; allocating a fresh buffer per page without pooling.

## Gaps / open

Resource image pipeline / JS bundling not opened; incremental dependency manager only noted.
