# Arch/perf craft explore — 2026-09-30

Status: done

Harvest transferable **architecture** and **performance** craft from external repos.
Not a catalog install campaign — that is [`../2026-09-30-explore/`](../2026-09-30-explore/) (What / Replaces / Verdict). Do not mix Verdict language into notes here. Do not add clones to `../../REPOS.md` (`dotclaude/REPOS.md`, outside this repo).

**Working index (all 60 tiers):** `repos_to_explore_design_arch_perf.md` (old path outside this repo; no longer exists)

## Phase gates

Stop and get explicit OK before: scaffold → Pass1 dives → Pass2 → Defer/megas → synthesis/promote. Never auto-advance.

**Defer rule:** same 7Q template, but Method must name **one scoped subsystem** (do not try to map the whole mega).

## Agent runbook (summary)

1. Pick next from [`STATUS.md`](STATUS.md) (serial).
2. Shallow `--depth=1` clone into `clones/<dir>/` ([`MANIFEST.md`](MANIFEST.md)); reuse if `.git` present.
3. `codegraph init` — wait until index is **`complete`** (not merely `.codegraph/` exists); ~30 min cap → grep-fallback.
4. Answer [`prompts/explore.md`](prompts/explore.md) into `<dir>.md` from [`TEMPLATE.md`](TEMPLATE.md).
5. Update `STATUS.md`. Leave clone indexed; never `REPOS.md`.

Disk gate before Pass1 #4 (`uv`) and #7–#8 (`redis`, `llama.cpp`). Resume fills empty sections only.

**Driver:** Shallow-clone into `clones/<dir>`, wait for codegraph **complete**, answer `prompts/explore.md` into `<dir>.md`, update `STATUS.md`.

## Files

| File | Role |
|------|------|
| [`STATUS.md`](STATUS.md) | Pass1 state machine |
| [`MANIFEST.md`](MANIFEST.md) | Pass1 clone map + commands |
| [`TEMPLATE.md`](TEMPLATE.md) | Locked note frontmatter + headings |
| [`prompts/explore.md`](prompts/explore.md) | Done-when, cites, reject/mush |
| [`prompts/synthesis.md`](prompts/synthesis.md) | Post-Pass1 promote stub |
| `clones/` | Gitignored shallow clones |

## Pass1 order

`ripgrep` → `fzf` → `scrcpy` → `uv` → `alacritty` → `caddy` → `redis` → `llama.cpp`

`colbymchenry/codegraph` is Drop as a *study target*; it remains the required indexer.
