# Arch/perf craft explore — agent contract

**Mission:** Harvest transferable architecture and performance craft from one shallow-cloned repo.

**Not this campaign:** Catalog fit. Do **not** use Replaces, Verdict, installed, or trial/skip as catalog labels. Different from `research/2026-09-30-explore/`.

**Allowed headings in the note:** `Method`, `1. Boundary` … `7. Steal`, `Gaps / open` (from `TEMPLATE.md`).

**Indexer:** Prefer codegraph. Drop of `colbymchenry/codegraph` as a *study target* does **not** ban it as indexer.

## Preconditions

1. Consult `STATUS.md`. Skip only if note `status: complete`. Resume `partial` (fill empty sections only; never wipe cites). Fix `blocked` before continuing.
2. Shallow clone (`--depth=1`) into `clones/<dir>/` per `MANIFEST.md`. If dir exists with `.git`, reuse. If dir exists without `.git`, stop — only `rm -rf` with explicit human `FORCE=1`.
3. Run `codegraph init` in the clone. Wait until index state is **`complete`** — not merely that `.codegraph/` exists. Prefer `codegraph status` (or equivalent). Cap ~30 min; on timeout use Grep+Read, set `indexed: grep-fallback` and `index_state` accordingly.
4. Soft wall-clock 60–90 min. On expiry: `status: partial`, list answered vs Gaps; do not invent.

**Disk gate:** Before Pass1 #4 (`uv`) and again before #7–#8 (`redis`, `llama.cpp`), check free disk. If tight, set `status: blocked` and stop.

**No history questions** (shallow clone; no blame).

## Cite format

`path/from/repo/root.ext:LINE` plus a symbol name that appears in that span.

## N/A rule

Never skip a question silently. Write `N/A — <reason>` plus a proving cite.

## Questions + Done-when

1. **Boundary** — How does work enter?
   - Done: name entry symbol(s) + cite; not a README paraphrase.

2. **Hot path** — Critical path for the main job?
   - Done: entry → leaf call chain (named symbols), not a module laundry list.

3. **Seams** — Deep modules vs glue?
   - Done: ≥1 deep module + ≥1 glue layer + why (information hiding or perf boundary), with cites.

4. **Concurrency** — Model and why it fits?
   - Done: cite the mechanism; if single-threaded, N/A + why + cite proving that path.

5. **Structures & algos** — What carries design or perf?
   - Done: name concrete data structure / algorithm + cite where used on or near the hot path.

6. **Leverage** — Language feature or OS facility that makes 2–5 cheaper or simpler?
   - Done: name facility (mmap, io_uring, SIMD, zero-copy, ownership, arenas, …) + cite; tie to hot path or seam.

7. **Steal** — One pattern to reuse; one anti-pattern to avoid.
   - Done: each tied to a cite; one line “where in *your* stack” optional but preferred.

## Reject / mush (ban)

- README or blog paraphrase with no symbols
- “clean separation of concerns” / “well-modularized” without cites
- Module list pretending to be a hot-path call chain
- Steal as slogan with no file cite

## Output

Copy `TEMPLATE.md` → `research/2026-09-30-arch-perf-explore/<dir>.md`. Fill all frontmatter (`repo`, `url`, `clone_path`, `sha`, `indexed`, `index_state`, `wall_clock_min`, `status`). Update `STATUS.md`.

**Complete note** = all frontmatter filled + all 7 sections non-empty + each answered section has ≥1 valid cite (or explicit N/A).

## Driver one-liner

Shallow-clone into `clones/<dir>`, wait for codegraph **complete**, answer this prompt into `<dir>.md`, update `STATUS.md`.
