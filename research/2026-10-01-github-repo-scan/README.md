# GitHub scan — living research

Status: review

One research, updated in place on each run. Latest: **2026-09-29**. Do not add a dated sibling directory; add a row to
the run log, fold findings into the four files below, and add the run's raw rows under `data/`.

## Run log

| Date | Scope | Size | Notes |
|---|---|---|---|
| 09-17 | first sweep, 96 stars hit | 2,555 repos | five recommendations; none reached `config/` |
| 09-25 | all 202 stars; top-1,000 + 39 topic queries at ≥2,000★ (AI, terminal/CLI, design/docs) | 4,272 repos, 19 head-to-heads | the body of this README and `TOOLS.md` §1–19 |
| 09-29 | all 203 stars; 4 agent topics at ≥1,000★ (`claude-code` `agent-skills` `mcp` `ai-agents`) | 1,525 repos, 46 starred, 1,479 read, 580 new vs 09-25 | dated `Update 09-29` notes, `TOOLS.md` §20–22, `collections.md` Tier 9; raw rows in [`data/net-2026-09-29.tsv`](data/net-2026-09-29.tsv) |

## Applied 2026-09-29 — config walk

Every section of `TOOLS.md` and `collections.md` was walked against live config. Each carries an `**Applied 09-29**` note.
- **Override batch.** All 31 skills that were `installed: true` but overridden `off` in `settings.json` are now `installed: false`, so config
  alone says what runs.
- **Pending removal.** 7 more overrides need only removing after sync: six rows were already false, and `research` is turned on.

## Pending — practicality trial (separate task)

Decided in the 09-29 config walk: no pick from these clusters gets installed until it has been measured against what you run now.
Reuse the harness from [`2026-09-03-graphify-vs-zg`](../2026-09-03-graphify-vs-zg/README.md): isolated config dirs, fixed questions, graded answers, and cost per run.

| Group | Arms | Question | Measure |
|---|---|---|---|
| Code intelligence (§1) | `codegraph` (control) · `SocratiCode` · `grepai` · `ripwire` · `codebase-memory-mcp` (MCP only via `--skip-config`, its hooks off) | Can one tool replace codegraph and add semantic search? | quality, tool calls, cost, and whether the model picks it unprompted (force a discovery phase too); for cbm also index time and `semantic_query` use. Control to beat: free/codegraph 0.937 at $0.0710. **09-30: cbm is out.** It was never called unprompted (0/18), and `semantic_query` was never used ([report](../2026-09-30-trial/README.md#1-codebase-memory-mcp-vs-codegraph)). SocratiCode and grepai are still untested |
| Tool-output compression (§3) | none · `rtk` · `headroom` | Does compressing tool output cut tokens without hurting answers? | input and cache-read tokens, quality |
| Payload inspection (§21) | `cost-xray` | Is its per-request breakdown accurate and useful enough to keep? | its numbers against the harness's own token accounting |
| Anti-slop writing (§16) | no skill (`information-report.md` only) · `sharpening-wording` · `humanizer` · `no-ai-slop` | You run no prose skill today. Do you need one at all, and if so which? Does the 97-line `no-ai-slop` match the 397-line `humanizer`? `humanizer`'s clone feeds no row. | blind-graded before/after rewrites of the same drafts, input tokens per run, detect-mode precision. **Closed 09-30: no skill.** `no-ai-slop` ranked 2nd on 3 of 3 drafts and `humanizer` last on 2 ([report](../2026-09-30-trial/README.md)) |
| False-success closeouts (§9) | none · `waitdeadai/no-vibes` (Stop/SubagentStop only) · `agent-skills` floor-guard (diff scan) | Does an out-of-band check catch false-success closeouts that `failure-evidence.md`, `engineering-discipline.md` §4 and `verify` miss, without blocking honest terse replies? Is a diff-scoped check for a lowered quality bar better than a Stop hook? The rest of `llm-dark-patterns` is skipped (noise-level signal by its own eval), and no-vibes' destructive/secret/Task branches stay unwired (auto mode covers them). | Phase 1: replay recorded final turns from `~/.claude/projects/*.jsonl` through `no-vibes.sh`, hand-labelled catches vs false blocks. Phase 2, live, only if precision ≥0.8: extra turns and tokens from block-and-repair loops. **Closed 09-30: no to both.** no-vibes precision was 0.10, so Phase 2 was not run; floor-guard gave 1 real signal in 21 flags ([report](../2026-09-30-trial/README.md)) |
| Waste signal (§10) | `sniff-detective` · `sniff-detective` + `npx jscpd` output | Does a deterministic duplication report help it find more real waste? | confirmed findings per run, false positives |
| PR-platform review (§10) | `code-review` (mattpocock) · `pr-agent` · `open-code-review` · `repowise` · `sentrux` | Does any PR/platform reviewer find real defects your local stack misses, at a practical setup cost? | defects found on the same diffs, setup effort, cost |
| Deep research (§13) | `research` (mattpocock) · `hyperresearch` | Is the thin primary-source skill deep enough, or does the wiki-building agent answer materially better? | graded answers on the same questions, citations, cost. **Closed 10-03: hyperresearch dropped; a plain prompt matched `research` (0.939 vs 0.914) at 3.4× lower cost** ([report](../2026-10-03-research-skill-vs-prompt/README.md)) |
| History recall (§20) | `rg` over `~/.claude/projects/*.jsonl` · `ctxrs/ctx` | Does a recall tool beat plain grep over transcripts already on disk? | correct answers to real "what did we decide about X" questions, calls, cost |
| Write-less-code (§10) | `engineering-discipline.md` · `ponytail` | Does the pack beat your rule? | diff size and correctness, on a *coding-task* set (the 09-03 Q&A set doesn't fit) |

Also pending, and not a trial: a one-off `NVIDIA/SkillSpector` scan of the 4 upstreams that feed installed rows (§7).
Those are `everything-claude-code`, `skills`, `oh-my-claudecode` and `best-practices`.

Running `cost-xray` inside the other arms also gives the compression group its baseline. Budget is about 100+ runs at n=3; 09-03 ran 72.

Final report (stopped early; daemons killed): [`2026-09-29-practicality-trial`](../2026-09-29-practicality-trial/README.md).
09-30 run (no-vibes, floor-guard, no-ai-slop, codebase-memory-mcp — all "no"): [`2026-09-30-trial`](../2026-09-30-trial/README.md).

## Pending — pack reading list (separate task)

Big skill, agent and subagent packs worth one read each, **for gaps in what runs, not for replacements**. The stack is Python, TS and shell; review
(`code-review`, `sniff-detective`, `minimalist`); planning (`grilling` → `to-spec` → `to-tickets`); and skill authoring (`writing-amazing-skills`).
For each: list the skills or roles that do something nothing installed does. Anything picked goes through a tracker row with a `REPOS.md` clone, as usual.

| Repo | ★ | Read for |
|---|---:|---|
| [`hesreallyhim/awesome-claude-code`](https://github.com/hesreallyhim/awesome-claude-code) | 54.6k | index; read before the next scan |
| [`VoltAgent/awesome-agent-skills`](https://github.com/VoltAgent/awesome-agent-skills) | 35.0k | vendor-authored skills for Python/TS tooling |
| [`garrytan/gstack`](https://github.com/garrytan/gstack) | 134.2k | role tools (eng/design/CEO) you lack |
| [`wshobson/agents`](https://github.com/wshobson/agents) | 39.9k | agents and plugins for Python/TS work |
| [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) | 26.4k | 380 skills; skim for engineering gaps |
| [`trailofbits/skills`](https://github.com/trailofbits/skills) | 7.2k | `modern-python`, `property-based-testing`, `differential-review`, `second-opinion`, `sharp-edges` against your equivalents |
| [`VoltAgent/awesome-claude-code-subagents`](https://github.com/VoltAgent/awesome-claude-code-subagents) | 25.3k | subagent *roles* beyond `sniff-detective`/`minimalist` |
| [`tw93/Waza`](https://github.com/tw93/Waza) | 7.1k | engineering habits as skills, against `zoom-out` and `receipts` |
| [`0xNyk/council-of-high-intelligence`](https://github.com/0xNyk/council-of-high-intelligence) | 4.5k | against your `council` skill |

**LLM-wiki implementations** (one afternoon, against `custom/reference/llm-wiki.md`):
[`Astro-Han/karpathy-llm-wiki`](https://github.com/Astro-Han/karpathy-llm-wiki) 2.4k,
[`nvk/llm-wiki`](https://github.com/nvk/llm-wiki) 1k, [`lucasastorian/llmwiki`](https://github.com/lucasastorian/llmwiki) 1k.

**Internals, for `research/context-decay`** (read, then cite in `docs-comparison.md`):

| Repo | ★ | Read for |
|---|---:|---|
| [`Piebald-AI/claude-code-system-prompts`](https://github.com/Piebald-AI/claude-code-system-prompts) | 12.8k | the actual tool and subagent prompts your skill listings compete with |
| [`Windy3f3f3f3f/how-claude-code-works`](https://github.com/Windy3f3f3f3f/how-claude-code-works) | 3.7k | agent loop and context management |
| [`VILA-Lab/Dive-into-Claude-Code`](https://github.com/VILA-Lab/Dive-into-Claude-Code) | 2.1k | systematic analysis, paper form |
| [`humanlayer/12-factor-agents`](https://github.com/humanlayer/12-factor-agents) | 26.4k | one read against `engineering-discipline.md` |

## Update 2026-09-29

**What changed.** Stars 202 → 203 (one new, one rename). The 1,000★ floor found 580 repos below the 09-25 floor, mostly
1–3k★. Reconciled: per-topic totals 590 / 224 / 650 / 628, none near the 1,000 cap, merged 1,525 unique.
Untagged repos (most terminal/CLI) are outside this net; use 09-25 for those.

**New profile signal, from `settings.json`:** `autoMemoryEnabled: false`, 20 of 22 plugins off, 38 skills
overridden off. **Context minimalism.** Picks that cut or inspect context fit; always-on layers don't.
This *revises two 09-25 picks*: the `claude-mem` memory pick is withdrawn, and `context7`/`github` should stay off.

**Three things not searched for:** entity-level merge/diff (`weave`, `sem`); API-payload inspection (`cost-xray`,
`claude-tap`); session-history search instead of memory (`ctx`, `coding_agent_session_search`).

**Also new:** `microsoft/apm` and `skillshare` as catalog competitors (read, don't replace); `SkillOpt` vs `skill-up` for skill eval;
a check of ECC's `safety-guard` before adding `destructive_command_guard`.

**Star rank is a locator, not a ranking:** `rtk` 82k, `code-review-graph` 32k, `SkillSpector` 19k are all months old.

---

# 2026-09-25 body

A fresh, full re-run of the 09-17 scan. It covers all of `shokolit123`'s 202 stars and sweeps
three themes: AI and Claude tooling, terminal and CLI, and design, diagrams and docs. Every result is
cross-referenced against the dotclaude catalog.

**4,272 unique repos swept, 202 stars categorized, 119 of them hit by the sweep, 19 head-to-heads, 7 things to act on.**

## Summary

The stars sort into **11 categories and 34 subcategories**. Just over half (105) are AI-agent
tooling; the rest are terminal, Linux ricing, platform utilities and learning material. See
[`already-starred.md`](already-starred.md).

The finding hasn't changed since 09-17, only sharpened: **you star the areas where you
have gaps, then install nothing there.** You star eight memory tools and install none. You
run two code-graph tools, star five more code-intelligence tools, and still have no semantic search. You clone 21 repos
into the catalog and scan none of them. Meanwhile none of the five 09-17 recommendations has
reached `config/`.

Two findings are new this run. `kepano/obsidian-skills`, from Obsidian's CEO, overlaps your hand-written
Obsidian format skills. And three things you've already curated were simply never switched on: your own
`ssot-guard` hook, and the `context7` and `github` plugins.

## The lists

| File | What it is |
|---|---|
| [`TOOLS.md`](TOOLS.md) | **Software, head to head.** 22 areas you already run (19 from 09-25, 3 added 09-29), each with its competitors and a verdict; then terminal/CLI and design/docs tables; then the final verdict. |
| [`collections.md`](collections.md) | Skill packs, rule sets, templates, lists and specs, each mapped to the tracker or customRepo it would feed. |
| [`already-starred.md`](already-starred.md) | **All 202 stars, categorized**, with ★, description, and whether each is new since 09-17. |

## Method

**Stars.** The API path for starred repos is blocked in this sandbox (403). The stars tab was read with
cursor pagination instead: 7 pages, **202**, matching the profile counter. There are 24 new since 09-17 and
none removed. The 83 stars below the sweep's floor were looked up with `repo:` queries so every star has metadata.

**Pass 1** — repository search `stars:>1`, sorted by stars, 10 pages × 100. That's the top **1,000**
repos on GitHub, floor ≈33.7k★.

**Pass 2** — one query per topic at `stars:>=2000`, each checked for its total first. None
hit the 1,000-result cap (the largest, `llm`, returned 841), so each was paged to exhaustion.

| Theme | Topics |
|---|---|
| AI / Claude | `claude-code` `claude` `claude-code-skills` `agent-skills` `coding-agent` `ai-coding` `anthropic` `cursor` `mcp` `mcp-server` `model-context-protocol` `ai-agents` `agentic-ai` `agent-orchestration` `context-engineering` `prompt-engineering` `llm` `rag` `vibe-coding`, plus `"claude code" in:name,description` |
| Terminal & CLI | `terminal` `cli` `shell` `zsh` `terminal-emulator` `neovim` `command-line` `dotfiles` `tui` |
| Design, diagrams & docs | `design-system` `ui-components` `diagrams` `mermaid` `whiteboard` `documentation` `knowledge-base` `markdown` `pdf` `note-taking` |

**Reconciliation.** For all 39 queries, the merged set holds exactly the query's reported total
of repos carrying that topic at ≥2,000★. One inline page, for `cursor` page 2 with 3 rows, was added by hand.
Three queries first came up one short. The cause was the merge keeping only the last-seen topic list for
each repo. Taking the union of topics across all sightings fixed it.

**Reading.** All 4,153 unstarred rows were read one per line, grouped by pass, without keyword filtering.

Raw data is in [`data/`](data/):
- `repos.tsv`: all 4,272 rows, with `starred`, `pass`, `created` and `archived` columns so the next run can diff.
- `starred.txt` (now 203, updated 09-29)
- `net-2026-09-29.tsv`: the 09-29 net, all 1,525 rows, with `starred` and `vs_prior_scan` (`NEW`/`seen`/`starred-hit`).
- `overlap.tsv`: the 119 stars the sweep hit.
- `stars-taxonomy.tsv`: category and subcategory for all 202 stars.

## The profile the picks were scored against

Built from the 202 stars plus the hand-written parts of this repo, and confirmed before any pick was made:

1. **Claude Code skills and catalog curation.** 35 stars, plus `catalog`, `writing-amazing-skills`, this scan skill and the `skill-telemetry` hook.
2. **Context, memory and code intelligence.** 24 stars, 7 of them new; codegraph and graphify routing in `custom/CLAUDE.md`.
3. **Harness governance and guard hooks.** govctl, no-vibes, llm-dark-patterns, and a new four-repo Jev cluster.
4. **Engineering discipline.** `refactoring-pass`, `legacy-code-changes`, `cold-warm-review`, `sniff-detective`, and the `engineering-discipline` and `single-source-of-truth` rules.
5. **Writing and anti-slop.** `sharpening-wording`, `receipts`, `information-report`; humanizer, no-ai-slop, caveman.
6. **Terminal and CLI/TUI.** 18 stars, plus `customRepos/cli-engineering`.
7. **Diagrams and Obsidian-style knowledge.** `mermaid-diagrams` and the `obsidian` skills; excalidraw, tldraw, archify.
8. **Frontend, TS and design.** The `ts`, `react` and `css` customRepos; taste-skill and design-md.

Linux ricing (19 stars) and Windows/Android utilities (16) are categorized but not compared: this run's comparison was scoped to the dotclaude catalog.

## What changed since 09-17

- **Stars: 178 → 202.** The 24 new ones cluster in memory and retrieval (mem0, PageIndex, semantica,
  codebase-memory-mcp, two second-brain repos), a **Jev** cluster (laya, JevHarness, awesome-jev,
  fast-jev-compaction), and harness governance (no-vibes, llm-dark-patterns, envharness, google/ax).
- **Sweep: 2,555 → 4,272 rows.** 1,730 rows are new, mostly from the two new themes.
  177 of the new rows fall in the AI themes. That's churn in the 2k★ band rather than a wave of new
  projects: only 11 of them were created after August 1.
- **Two named repos were archived:** `steipete/agent-rules` (an 09-17 runner-up) and `gsd-build/get-shit-done`.
- **The 09-17 recommendations:** none of the five is in `config/` yet. `ruler`, semantic search and
  the GitHub MCP carry over unchanged; the skill scanner now has a clear candidate (`NVIDIA/SkillSpector`).

## Final verdict

Act on these, in order of cost (updated 09-29; revisions marked in `TOOLS.md`). The reasoning for each is in [`TOOLS.md`](TOOLS.md#final-verdict).

1. **Star the nine repos you already clone.**
2. **Install `ssot-guard`.** *(09-29: leave `context7` and `github` off; your config prunes plugins.)*
3. **Add `NVIDIA/SkillSpector`** ahead of `catalog sync`.
4. **Add `claude-context`** for semantic code search, and stop starring graph tools.
5. **Diff your Obsidian skills against `kepano/obsidian-skills`.**
6. **Install one input compressor (`rtk`)**, and stop starring more. *(09-29: `claude-mem` withdrawn, memory is off.)*
7. **Add `destructive_command_guard`** before relying on `autopilot` or `autonomous-loops`, after checking ECC's `safety-guard`.
8. **(09-29)** Read `microsoft/apm` and `skillshare` against `catalog`.
9. **(09-29)** Run `cost-xray` or `claude-tap` for one session; feed `research/context-decay`.
10. **(09-29)** `worktrunk` + `weave` if you run parallel agents.

**What this doesn't cover.** Linux ricing and platform utilities were categorized, not compared.
Themes outside the three passes (backend, devops, security, Go/Java/K8s) were only seen through
the top-1,000 pass. Those customRepos got collection pointers, not tool head-to-heads.

**What to trust.** The head-to-heads, because both halves can be checked. Star counts, much
less: in the agent band they run far out of line with age and scope. **Nothing here was installed or run.**

**Reproducing it.** Use the `github-top-starred-repos-scan` skill
(`custom/skills/github-top-starred-repos-scan` (now `dotclaude/archive/skills/github-top-starred-repos-scan/SKILL.md`, outside this repo)),
then diff against [`data/repos.tsv`](data/repos.tsv) and [`data/net-2026-09-29.tsv`](data/net-2026-09-29.tsv).
