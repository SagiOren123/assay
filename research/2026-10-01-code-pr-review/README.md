# Code-review & PR-review — god specs

Status: done — specs drafted, not installed; ship needs approval
Reviewed by: sagi, 2026-10-06

Research campaign: inventory how starred / cloned / installed review tools approach the problem, name the distinct **routes**, then draft two drop-in replacement skill specs.

**Status:** specs drafted; **not** catalog-installed. Ship (swap into `custom/` + tracker) needs a separate approval.

## Deliverables

| File | What |
|---|---|
| [inventory.md](inventory.md) | Per-source review skills / agents / platforms |
| [routes.md](routes.md) | Named routes + comparison matrix |
| [subsume-map.md](subsume-map.md) | What today’s stack becomes after swap |
| [specs/code-review/SKILL.md](specs/code-review/SKILL.md) | Standalone single-file `code-review` |
| [specs/pr-review/SKILL.md](specs/pr-review/SKILL.md) | Standalone single-file `pr-review` |

## Decisions (grilled)

- **Split:** `code-review` = local/branch diff quality (agent-primary); `pr-review` = merge-ready PR artifact (human-primary; may invoke code-review).
- **Architecture:** written from scratch, one full pass. `code-review` = discover candidates across intent, correctness, tests, security, and decision (is this the right change, or a patch the current codebase already answers), then try to refute each. A concrete better move is a blocker, same as a defect. Tone is a senior maintainer: direct, demanding, no hedges. `pr-review` = load the PR read-only, run `code-review` on the diff, add PR-level checks (description, evidence, CI attribution, threads, scope, mechanics), one verdict, drafts; posts only when asked, behind a checkpoint. The thermo-nuclear code-quality bar is inlined here; the skill does not call that reviewer.
- **Names:** keep simple — intended eventual swap of the live `code-review` install.
- **Evidence:** literature / prompt / README synthesis only (no planted-diff trial this pass).
- **GitHub:** optional `gh` post only when the user asks.

## Corpus

### Pulled (already in `repos/`)

`skills` (mattpocock), `everything-claude-code`, `compound-engineering-plugin`, `oh-my-claudecode`, `agent-skills` (addyosmani)

### Cloned for this pass

`open-code-review`, `skylos`, `pr-agent`, `fallow`, `superpowers`, `repowise`, `sentrux`

### Read-only (no clone)

Claude plugin caches (`code-review`, `pr-review-toolkit`), Cursor thermos / team-kit review skills, custom sniff / minimalist / cold-warm / thermo / make-pr-easy-to-review

### Skipped

`ponytail`, `px0`, vercel-labs, trailofbits

## How to read

1. Skim **routes.md** for the conceptual map.
2. Use **inventory.md** when you need a source citation.
3. Read the two **specs/** as the proposed replacements.
4. **subsume-map.md** before any catalog surgery.
