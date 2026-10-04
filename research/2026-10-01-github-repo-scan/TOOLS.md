# Tools

Software to install or drop, judged against what the dotclaude catalog already runs.
Collections (skill packs, rule sets, lists) are in [`collections.md`](collections.md).

# Summary

**Update 2026-09-29.** A second net (four agent topics, ≥1,000★; 1,525 repos, 1,479 unstarred, all read) was folded
in. Read its findings as *dated notes* (`**Update 09-29.**`) inside the sections below, plus
[sections 20–22](#20-recall-from-history-you-already-have). The net's new signal is your own config: `settings.json`
has `autoMemoryEnabled: false`, 20 of 22 plugins off and 38 skills overridden off. You prune, so the picks that
fit are ones that *cut or inspect* context. Two earlier picks are revised for that reason (memory in §2,
`context7`/`github` in §19); see the [final verdict](#final-verdict).

**4,272 repos swept, 19 head-to-heads, 7 things worth acting on.** The pattern from 09-17
holds and has sharpened: *you star in the areas where you have gaps, then install nothing
there.* You star seven memory tools and install none of them. You star five more code-intelligence
tools on top of the two you run, yet still have no semantic search. Twenty-one cloned repos feed the
catalog, and none of them has been through a scanner.

None of the five 09-17 recommendations has reached `config/` yet. Three still stand as they were (semantic
search, skill scanner, GitHub MCP), one has a much stronger candidate now (the skill scanner),
and one is unchanged but still small (ruler). Two new ones come out of this run: diff your
Obsidian skill against `kepano/obsidian-skills`, and add a destructive-command guard beside
`ssot-guard`.

## How to read this

Each section opens with **what you run**, meaning rows in `config/`, files in `custom/`, or
routing in `custom/CLAUDE.md`. Then comes a table of competitors and a **verdict**. The ★ column
locates a repo in the sweep; it doesn't rank it. In the agent-tooling band, counts run far out
of line with age and scope (a 3-month-old skill pack at 90k★ is normal here). Picks are chosen
on what the repo does and whether it fills a hole, never on rank.

**Nothing here was installed or run.** These are reading-level judgements from descriptions,
topics and your own files. Install before you believe any of them.

# Before anything else — nine you already clone

Cloned into `repos/` by `REPOS.md` (`dotclaude/REPOS.md`, outside this repo) and not starred. Seven feed tracker rows; two
are cloned but unused, which is worth deciding on too. Starring costs nothing and is the only
signal your profile has that you use them.

| Repo | ★ | Feeds |
|---|---:|---|
| [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 130.5k | `frontend.yaml` |
| [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch) | 96.8k | cloned, no tracker rows (the installed `autoresearch` comes from omc) |
| [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable) | 70.9k | `frontend.yaml` |
| [`HKUDS/CLI-Anything`](https://github.com/HKUDS/CLI-Anything) | 50.5k | cloned, listed in `INDEX.md`, no tracker rows |
| [`Yeachan-Heo/oh-my-claudecode`](https://github.com/Yeachan-Heo/oh-my-claudecode) | 39.4k | 5 trackers, 11 rows |
| [`phuryn/pm-skills`](https://github.com/phuryn/pm-skills) | 26.6k | `product-management.yaml` |
| [`EveryInc/compound-engineering-plugin`](https://github.com/EveryInc/compound-engineering-plugin) | 25.3k | `engineering-workflow.yaml` |
| [`AgriciDaniel/best-practices`](https://github.com/AgriciDaniel/best-practices) | <2k | `engineering-workflow.yaml` |
| [`dgreenheck/webgpu-claude-skill`](https://github.com/dgreenheck/webgpu-claude-skill) | <2k | `rules/domain-specific.yaml` |

`affaan-m/everything-claude-code` is starred under its new name, `affaan-m/ECC`. `REPOS.md` still
clones the old URL. GitHub redirects renamed repos, but the URL is worth updating.

**Applied 09-29.** Six of the nine are no longer cloned. `ui-ux-pro-max-skill`, `impeccable`, `pm-skills` and `webgpu-claude-skill` were commented out
by hand in `REPOS.md`, along with the starred `taste-skill`, `awesome-design-md` and `firecrawl`. Their 13 orphaned rows (all `installed: false`)
were then deleted, along with their `INDEX.md` source lines and the firecrawl note. `autoresearch` and `CLI-Anything` (cloned, no rows)
are commented out too. The ECC clone now uses `affaan-m/ECC.git`, pinned to the `everything-claude-code` dir so `source:` paths still resolve.
Still cloned and unstarred are `oh-my-claudecode` (4/11 installed), `best-practices` (1/1) and `compound-engineering-plugin` (0/2). Star those three.

# Part 1 — Head to head with what you already run

## 1. Code intelligence

**You run:** `codegraph` (default) and `graphify` (fallback), routed in `custom/CLAUDE.md`.
**You also star:** `codebase-memory-mcp`, `serena`, `Understand-Anything`, `zvec-grep`, `deepwiki-rs`.

| Repo | ★ | Kind | Against yours |
|---|---:|---|---|
| [`Graphify-Labs/graphify`](https://github.com/Graphify-Labs/graphify) | 121.3k | graph (code + docs + schemas) | **yours** |
| [`Egonex-AI/Understand-Anything`](https://github.com/Egonex-AI/Understand-Anything) | 84.2k | graph, teaching-oriented | starred; overlaps graphify |
| [`colbymchenry/codegraph`](https://github.com/colbymchenry/codegraph) | 72.1k | graph, auto-sync | **yours** |
| [`abhigyanpatwari/GitNexus`](https://github.com/abhigyanpatwari/GitNexus) | 47.6k | graph, zero-server | same shape as codegraph |
| [`DeusData/codebase-memory-mcp`](https://github.com/DeusData/codebase-memory-mcp) | 44.9k | graph, single binary | starred; same shape as codegraph, plus built-in static-embedding semantic search (no Ollama or API); trial arm |
| [`tirth8205/code-review-graph`](https://github.com/tirth8205/code-review-graph) | 31.8k | graph for review | same shape |
| [`oraios/serena`](https://github.com/oraios/serena) | 29.8k | LSP symbol retrieval + edit | starred; *different* shape — LSP, not graph |
| [`zilliztech/claude-context`](https://github.com/zilliztech/claude-context) | 12.6k | **semantic** code search MCP | the missing layer |
| [`MinishLab/semble`](https://github.com/MinishLab/semble) | 6.1k | **semantic** code search | the missing layer, lighter |
| [`zvec-ai/zvec-grep`](https://github.com/zvec-ai/zvec-grep) | 3.8k | local semantic grep | starred; young |

**Verdict.** Stop collecting graph tools: six in this table answer the same "who calls
what" question. The gap is still *meaning* search ("where do we handle retries?"), which a
graph can't answer. Add **`claude-context`**; it's an MCP server, so it slots in beside codegraph
without touching the routing. `semble` is the lighter fallback. Of the stars, only `serena` is
a different shape (LSP-backed edits), and it's the one worth keeping in mind.

**Update 09-29 (to §1).** Two more local semantic-search entrants: `redhat-et/ripwire` (2.4k, zero-dependency C++ CLI+MCP)
and `jgravelle/jcodemunch-mcp` (2.7k, symbol-level). `semble` and `ripwire` are lighter than `claude-context`,
whose README (from memory, unverified here) wants an embedding provider and vector store; that is heavier than your setup.
Your six code-intelligence tools are `codegraph`, `graphify`, `serena`, `codebase-memory-mcp`, `zvec-grep`, `Understand-Anything`.

**Applied 09-29: verdict revised, and the semantic-search pick withdrawn.**
- **Why.** The verdict above ignored your own benchmark, [`2026-09-03-graphify-vs-zg`](../2026-09-03-graphify-vs-zg/README.md).
  - Neither graphify nor zg improved answer quality.
  - graphify cut cost by 21%.
  - The model never chose to call zg, the semantic tool.
  - Running both was worse than either alone.
- **graphify is no semantic search for code.** It is AST-only ("Not a vector index"). Its semantic pass covers docs and media only.
- **Decision.** Keep `codegraph` and `graphify`. Add no semantic tool.
- **Consolidation candidate.** `giancarloerra/SocratiCode` (3.3k) is the only one claiming graph, impact, call-flow *and* hybrid semantic search in one tool. `grepai` makes a smaller claim. Even a pass would still leave graphify for non-code.
  - To test it: add a `socraticode` arm to the 09-03 harness with a forced discovery phase.
  - Status: pending, run as its own task.
- **`REPOS.md`.** The `codegraph` and `graphify` clones now carry a comment: they are reference clones for tools installed by their own installers, with no tracker rows.

**Update 09-30** ([explore](../2026-09-30-explore/README.md)).
- **`codebase-memory-mcp` joins the trial.** It is the only semantic arm that needs no Ollama or Qdrant, so it will actually index. Its "semantic" search uses fixed per-word vectors, not a model run at query time. Its `install` writes to ~45 clients and starts a daemon, so run it only with `--skip-config` ([note](../2026-09-30-explore/codebase-memory-mcp.md)).
  - **Trial result: no.** 0/18 unprompted use. Forced first, it made one `search_graph` call per run and used `semantic_query` 0 times, at 1.7–2× codegraph's input tokens ([report](../2026-09-30-trial/README.md#1-codebase-memory-mcp-vs-codegraph)). The clone was removed.
- **Skipped.** `sopaco/terrain` replaces `deepwiki-rs`: it bundles codegraph with RTK (already rejected) and LLM-written docs. `Hyper-Extract` overlaps graphify and needs its own LLM and embedding API keys. `turbovec` is a library.

## 2. Memory and learning from corrections

**You run:** `continuous-learning-v2` (ECC), `remember` (omc), and your own `save-session`.
**You also star:** `claude-mem`, `agentmemory`, `mem0`, `agentic-context-engine`, `semantica`,
`second-brain-os`, `smart-second-brain`, `claude-reflect`. That's eight, four of them new since 09-17.

| Repo | ★ | Kind | Against yours |
|---|---:|---|---|
| [`thedotmack/claude-mem`](https://github.com/thedotmack/claude-mem) | 94.7k | session capture → searchable store | starred; Claude-native |
| [`mem0ai/mem0`](https://github.com/mem0ai/mem0) | 66.0k | memory *library* for apps | starred; infra, not session memory |
| [`MemPalace/mempalace`](https://github.com/MemPalace/mempalace) | 59.3k | benchmarked memory system | unstarred |
| [`getzep/graphiti`](https://github.com/getzep/graphiti) / [`topoteretes/cognee`](https://github.com/topoteretes/cognee) | 31.2k / 31.0k | knowledge-graph memory | infra |
| [`rohitg00/agentmemory`](https://github.com/rohitg00/agentmemory) | 28.8k | coding-agent memory | starred |
| [`vectorize-io/hindsight`](https://github.com/vectorize-io/hindsight) | 28.6k | memory that learns | unstarred |
| [`gastownhall/beads`](https://github.com/gastownhall/beads) | 27.4k | issue-graph memory for agents | different shape: task memory |
| [`rohitg00/pro-workflow`](https://github.com/rohitg00/pro-workflow) | 2.9k | corrections → memory | same idea as claude-reflect |
| [`BayramAnnakov/claude-reflect`](https://github.com/BayramAnnakov/claude-reflect) | 1.7k | corrections → CLAUDE.md | starred |

**Verdict.** Pick one and install it; don't star a ninth. **`claude-mem`** fits best, because it
keeps its own store. `claude-reflect` and `pro-workflow` sync what they learn into `CLAUDE.md`. If that lands in
`~/.claude/CLAUDE.md`, it edits a *deployed copy* of `custom/CLAUDE.md`, which is exactly what
your `single-source-of-truth` rule forbids and `ssot-guard` exists to catch. `mem0`, `graphiti` and `cognee` are
libraries for building products, not session memory for you.

**Update 09-29 (to §2).** `settings.json` has `autoMemoryEnabled: false` and the `remember` plugin and `knowledge-ops` skill
off. Believe the config, not the stars: **the `claude-mem` pick below is withdrawn.** If memory returns,
`basicmachines-co/basic-memory` (plain Markdown, fits your vault) is the lighter fit; `MemPalace` (59k) and `beads` (27k)
are platforms. See §20 for recall without a memory layer.

**Applied 09-29.** No memory tool; `claude-mem` stays withdrawn and `basic-memory` is a note only. `continuous-learning-v2`,
`remember` and `knowledge-ops` were `installed: true` but overridden `off` in `settings.json`. They are now
`installed: false`, and their three `skillOverrides` entries are removed after the next sync. `save-session` is kept; it is the one memory
path in use, and it writes to the vault, not to `CLAUDE.md`.

**Update 09-30** ([explore](../2026-09-30-explore/README.md)).
- **`claude-reflect` (v3.2): reference only.** `/reflect` writes to `~/.claude/CLAUDE.md`, `~/.claude/rules/*.md`, project rules and commands, and `AGENTS.md`. The global targets are deployed copies of `custom/`. `ssot-guard` warns only for rules with tracker rows, so `CLAUDE.md` goes uncaught. Keep the idea: run a manual pass over transcripts for corrections (§20) ([note](../2026-09-30-explore/claude-reflect.md)).
- **`agentmemory`: skip.** It runs a daemon, 12 hooks and 54 MCP tools. By its own benchmark it roughly ties grep (R@5 1.00 vs 0.97).
- **`semantica`: skip.** It is an enterprise knowledge-graph and provenance platform, infrastructure like mem0, not session memory.

## 3. Token and context compression

**You run:** `caveman` (custom skill, also starred), which compresses *output*.
**You also star:** `headroom` (compress tool output) and `pxpipe` (render context as images).

| Repo | ★ | Compresses | Against yours |
|---|---:|---|---|
| [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) | 107.8k | agent output | **yours** |
| [`rtk-ai/rtk`](https://github.com/rtk-ai/rtk) | 81.7k | shell command output, via CLI proxy | complements caveman |
| [`headroomlabs-ai/headroom`](https://github.com/headroomlabs-ai/headroom) | 73.8k | tool output, logs, RAG chunks | starred; overlaps rtk |
| [`toon-format/toon`](https://github.com/toon-format/toon) | 25.4k | JSON → compact notation | for your own tool payloads |
| [`mksglu/context-mode`](https://github.com/mksglu/context-mode) | 24.1k | sandboxes tool output | overlaps rtk |
| [`teamchong/pxpipe`](https://github.com/teamchong/pxpipe) | 7.4k | text → images | starred; experimental |

**Verdict.** caveman handles what the model *says*; nothing handles what the tools *feed it*.
Try **`rtk`** first (single binary, no config change), and pick it *or* `headroom`, not both.

**Update 09-29 (to §3).** `alexgreensh/token-optimizer` (2.4k) finds "ghost tokens" and survives compaction: the *audit* step
before compressing. Pair with §21. `context-mode` overlaps `rtk`; pick one, `rtk` first.

**Applied 09-29.** The research was stale:
- **Output compression.** `caveman` is `installed: false` (`custom.yaml`). The always-on `information-report.md` rule now does output compression.
- **Tool-output compression.** Still uncovered. `rtk` and `headroom` go into the [practicality trial](README.md#pending--practicality-trial-separate-task),
  which has a `cost-xray` baseline. Install neither before then; both are manual installs, not config rows.
- **Config.** No change.

## 4. Statusline and usage

**You run:** `custom/statusline/statusline.sh`, showing model, directory, context % with
colour thresholds, and duration.

| Repo | ★ | Against yours |
|---|---:|---|
| [`jarrodwatts/claude-hud`](https://github.com/jarrodwatts/claude-hud) | 28.2k | plugin: context, active tools, running agents |
| [`sirmalloc/ccstatusline`](https://github.com/sirmalloc/ccstatusline) | 13.0k | configurable powerline statusline |
| [`Haleclipse/CCometixLine`](https://github.com/Haleclipse/CCometixLine) | 3.5k | Rust statusline |

**Verdict.** Keep yours. It's 85 lines of bash you fully own, and the alternatives mostly add
widgets. The one thing worth taking from `claude-hud` is showing *active subagents*, if you
start running the orchestration skills in `agent-orchestration.yaml` more.

**Update 09-29 (to §4).** Keep your statusline and `skill-telemetry`; `codeburn` (11.3k), `Claude-Code-Usage-Monitor` (8.7k),
`ccstatusline` and `claude-powerline` duplicate them. The gap is not display but *inspection*: §21.

**Applied 09-29.** Verified, no change:
- **Statusline.** `~/.claude/statusline.sh` is a symlink to `custom/statusline/statusline.sh` (85 lines, 5 s refresh).
- **Telemetry hook.** `skill-telemetry.sh` is wired as PostToolUse.
- **Every repo in this section is passed over.** `claude-hud`, `ccstatusline`, `CCometixLine`, `codeburn`, `Claude-Code-Usage-Monitor` and `claude-powerline` all add display on top of what you have.
  - `claude-hud`'s active-subagent widget matters only if the orchestration skills come back into use; most are overridden off.
  - Usage inspection goes to `cost-xray` in the [practicality trial](README.md#pending--practicality-trial-separate-task).

## 5. Skill catalog and distribution

**You run:** the `catalog` skill with YAML trackers plus `catalog.test.ts`, which enforces the filing rules.

| Repo | ★ | Kind |
|---|---:|---|
| [`tech-leads-club/agent-skills`](https://github.com/tech-leads-club/agent-skills) | 6.8k | validated skill registry |
| [`xingkongliang/skills-manager`](https://github.com/xingkongliang/skills-manager) | 5.0k | desktop app, syncs skills across 50+ tools |
| [`microsoft/apm`](https://github.com/microsoft/apm) | 3.9k | "agent package manager" |
| [`Observal/Observal`](https://github.com/Observal/Observal) | 3.4k | self-hosted registry with inspection |
| [`runkids/skillshare`](https://github.com/runkids/skillshare) | 2.7k | one-command sync across CLIs |
| [`Leon-Drq/openagentskill`](https://github.com/Leon-Drq/openagentskill) | 0.4k | "npm for skills" — starred |

**Verdict.** Keep the catalog. None of these does what yours does: curate *which* rows from 20
upstream repos are installed, with tests that hold the filing rules. `microsoft/apm` is the one
to watch. If a manifest standard emerges, it's the likeliest source, and the catalog could
emit it.

**Update 09-29 (to §5–6).** Highest-leverage no-install task: read **`microsoft/apm`'s manifest** and **`runkids/skillshare`'s** sync model
against your `catalog` (20 minutes). New in the row: `MoizIbnYousaf/ai-agent-skills` (installer),
`qufei1993/skills-hub` (desktop manager). `rulesync` (`dyoshikawa`, 1.5k) joins `ruler` for rules; still only if you target Codex.

**Applied 09-29.** Keep the catalog, and install nothing from this table. The `apm`/`skillshare` read is still open. The catalog now syncs
Claude, Cursor (`homes:`) and plugins. "20 upstream repos" is stale: rows come from 5 `repos/` clones (ECC 108, `skills` 35,
omc 11, compound 2, `best-practices` 1) and 9 `customRepos/`. The clones that fed no rows were handled in `REPOS.md`:
- `addyosmani/agent-skills` and `cc-thinking-skills` are commented out.
- `agent-rules-books` is labelled as reference material for `refactoring-pass` and `legacy-code-changes`.
- `archify` moved under the "reference clones" comment; its skill is hand-installed.
- `humanizer` is kept, pending the [practicality trial](README.md#pending--practicality-trial-separate-task).

**Update 09-30** ([explore](../2026-09-30-explore/README.md)).
- **`addyosmani/agent-skills` is kept as a reference clone.** Its floor-guard went into the §9 trial and lost (1 real signal in 21 flags), and its description-overlap check (`evals/README.md`) is a candidate for `catalog.test.ts`.
- **Passed: `sickn33/agentic-awesome-skills`.** It mirrors 2.6k skills chosen at runtime by an always-on MCP. Take skills from their upstreams instead.

## 6. Rules across harnesses

**You run:** six rule trackers in `config/rules/` plus a separate `config/cursor/`.

| Repo | ★ | Note |
|---|---:|---|
| [`intellectronica/ruler`](https://github.com/intellectronica/ruler) | 2.9k | one rules source → every agent's format |
| [`steipete/agent-rules`](https://github.com/steipete/agent-rules) | 5.7k | **archived** since 09-17 — drop it from consideration |

**Verdict.** Unchanged from 09-17. `ruler` is still the only tool aimed squarely at the
`config/rules/` ↔ `config/cursor/` duplication. It's small, so treat it as an experiment on one
tracker first.

**Applied 09-29.** The pick is withdrawn because its premise is gone. The catalog handles cross-harness installs with `homes: [claude, cursor]`
on one row. `config/cursor/` holds only `hooks.yaml` and `plugins.yaml`, with no rules. Revisit `ruler`/`rulesync` only for a harness that `homes:` can't target
(for example, Codex `AGENTS.md`). No config change.

## 7. Skill security — the gap

**You run:** nothing. The catalog installs from 21 cloned repos, and nothing reads a skill before it's installed.

| Repo | ★ | Kind |
|---|---:|---|
| [`NVIDIA/SkillSpector`](https://github.com/NVIDIA/SkillSpector) | 18.3k | security scanner for agent skills |
| [`Tencent/AI-Infra-Guard`](https://github.com/Tencent/AI-Infra-Guard) | 6.6k | red-team platform incl. skills scan |
| [`snyk/agent-scan`](https://github.com/snyk/agent-scan) | 3.1k | scans agents, MCP servers and skills |
| [`cisco-ai-defense/skill-scanner`](https://github.com/cisco-ai-defense/skill-scanner) | 2.6k | skill scanner |

**Verdict.** This was item 3 on 09-17, and it now has a clear winner: **`SkillSpector`**. It's
purpose-built for skills and has vendor backing. Run it over `repos/` before `catalog sync`,
or as a step inside the catalog skill.

**Update 09-29 (to §7).** Also scanning: `cisco-ai-defense/mcp-scanner` (MCP servers), `amElnagdy/guard-skills` (quality gates).
Still one scanner, not three: `SkillSpector` stays the pick; `snyk/agent-scan` if MCP servers need covering too.

**Applied 09-29.** The gap is real but narrower than above. Installed third-party rows total 52: `skills` 27, ECC 21, omc 3, `best-practices` 1.
So there are 4 upstreams to trust, not 21. `SkillSpector` is still the pick, as a **manual CLI** with nothing in `config/`. Run it once over those clones,
then after each pull. It is tracked as a pending task in [`README.md`](README.md#pending--practicality-trial-separate-task). Wiring it into catalog sync is a
separate feature. ECC `security-scan` (AgentShield over the deployed `~/.claude`) stays off: it audits config you author, and it
would add a skill listing to every session. No config change.

## 8. Skill authoring and quality

**You run:** `writing-amazing-skills` (with CRAFT/REVIEW/VOICE/WRITING references) and the
`skill-telemetry` hook. `skill-creator` sits in the plugin wishlist, uninstalled.

| Repo | ★ | Kind |
|---|---:|---|
| [`agentskills/agentskills`](https://github.com/agentskills/agentskills) | 25.7k | the Agent Skills **spec** |
| [`yusufkaraaslan/Skill_Seekers`](https://github.com/yusufkaraaslan/Skill_Seekers) | 15.0k | docs/repos/PDFs → skills |
| [`alchaincyf/darwin-skill`](https://github.com/alchaincyf/darwin-skill) | 6.1k | evaluate → improve loop |
| [`rebelytics/one-skill-to-rule-them-all`](https://github.com/rebelytics/one-skill-to-rule-them-all) | 2.9k | meta-skill that edits skills |
| [`yaojingang/yao-meta-skill`](https://github.com/yaojingang/yao-meta-skill) | 2.6k | engineering + eval + governance |
| [`microsoft/SkillOpt`](https://github.com/microsoft/SkillOpt) | 17.5k | text-space skill optimizer — starred |

**Verdict.** Keep yours. It's a stance and a craft guide, and these are generators and loops.
Add the **`agentskills` spec** as a reference inside `writing-amazing-skills`, since it's the
contract your skills are measured against. `SkillOpt` (starred) and `darwin-skill` are the two
to try if telemetry ever shows a skill that never fires.

**Update 09-29 (to §8).** New evaluators: `alibaba/skill-up` (1.1k, evaluate *and evolve*), `zjunlp/SkillNet` (1k).
Compare `SkillOpt` (starred) and `skill-up` against your `skill-quality-eval` RUBRIC files before building more harness of your own.

**Applied 09-29.**
- **One authoring skill.** `writing-for-agents` (mattpocock `skills`) was installed next to `writing-amazing-skills`. It is now `installed: false`, and yours is kept.
- **Spec link.** `writing-amazing-skills/SKILL.md` "Pick a branch" now links the `agentskills` spec.
- **Evaluators wait.** `skill-usage.jsonl` holds 1 row, so no skill can be judged "never fires" yet. Revisit `SkillOpt`/`skill-up`/`darwin-skill` against the
  `skill-quality-eval` rubric once telemetry has weeks of rows.
- **`skill-creator`** stays off.

**Update 09-30** ([explore](../2026-09-30-explore/README.md)).
- **`SkillOpt`: the part that fits Claude Code is SkillOpt-Sleep.** It mines transcripts nightly, gates candidate edits, and applies them on a manual `adopt`. Its `adopt` writes `~/.claude/skills/*` and `CLAUDE.md`, which are synced copies here, so point `skill_roots` at `custom/skills` before any run (unverified). A real backend sends transcript excerpts to the provider. Still waiting for telemetry ([note](../2026-09-30-explore/SkillOpt.md)).
- **Passed: `AREX-Skill`.** It is an ML auto-research skill library, outside your stack.

## 9. Guard hooks

**You run:** `skill-telemetry.sh` (installed), `ssot-guard.sh` (not installed), and the Biome
PostToolUse hooks from `biome-hooks`. **You also star:** `no-vibes`, `llm-dark-patterns`, `govctl`.

| Repo | ★ | Guards against |
|---|---:|---|
| [`Dicklesworthstone/destructive_command_guard`](https://github.com/Dicklesworthstone/destructive_command_guard) | 6.0k | destructive git/shell commands |
| [`disler/claude-code-hooks-mastery`](https://github.com/disler/claude-code-hooks-mastery) | 3.9k | reference hooks for every event |
| [`sheeki03/tirith`](https://github.com/sheeki03/tirith) | 2.7k | homograph URLs, pipe-to-shell |
| [`nizos/tdd-guard`](https://github.com/nizos/tdd-guard) | 2.4k | skipping TDD |
| [`waitdeadai/no-vibes`](https://github.com/waitdeadai/no-vibes) · [`llm-dark-patterns`](https://github.com/waitdeadai/llm-dark-patterns) | <0.1k | false-success closeouts — starred |

**Verdict.** Two actions. First, **install your own `ssot-guard`**: it's written, tracked and
set to `installed: false`. Second, add **`destructive_command_guard`**, since it's the one
guard every autonomous skill in `ai-agents.yaml` (`autopilot`, `autonomous-loops`) assumes
exists. `tdd-guard` is only worth adding if `tdd-workflow` becomes a habit.

**Update 09-29 (to §9).** ECC's `safety-guard` and `gateguard` rows are in `config/skills/` and were never compared to
`destructive_command_guard`. **Check them first**; if they don't block destructive git/filesystem commands, `dcg` is the pick.
New: `kenryu42/cc-safety-net` (1.6k, same job, smaller), `FailproofAI/failproofai` (5.2k, observability + enforcement),
`eugene1g/agent-safehouse` and `nolabs-ai/nono` (OS sandboxing, a different layer).

**Applied 09-29.**
- **`ssot-guard.sh`** is now `installed: true` in `hooks.yaml`. The `settings.json` PreToolUse `Edit|Write` wiring is manual, done after the walk's sync.
- **`dcg` is withdrawn.** `permissions.defaultMode` is `auto`, whose classifier already gates destructive actions. The autonomous skills that justified dcg are overridden off.
- **ECC `safety-guard`** is an on-demand skill, not a standing guard; it stays off.
- **Correction:** `biome-hooks` is overridden off, not running.
- **`llm-dark-patterns`** is not installed. It is a 28-hook suite, and its own eval shows mostly noise. `no-vibes` alone goes into the [practicality trial](README.md#pending--practicality-trial-separate-task).

**Update 09-30** ([explore](../2026-09-30-explore/README.md)).
- **`no-vibes` in the trial is scoped to Stop/SubagentStop only.** Its destructive-Bash branch duplicates `auto` mode.
- **Risk.** Its regexes would block the terse replies `information-report.md` asks for, and they don't accept `failure-evidence.md`'s Failed/Observed shape. Unverified: whether this build sends `last_assistant_message` to Stop hooks ([note](../2026-09-30-explore/no-vibes.md)).
- **`agent-skills` floor-guard joins the same row.** It is a diff scan for moves that lower the quality bar.
- **Trial result: no to both.** no-vibes blocked 23% of 593 real turns at precision 0.10, 53 of them turns with no success claim at all. floor-guard gave 1 real signal in 21 flags over 31 commits ([report](../2026-09-30-trial/README.md)). Both clones were removed.
- **`govctl` moved to §11.** Its hooks add context and advise; they don't block.

## 10. Code review and waste

**You run:** `cold-warm-review`, `refactoring-pass`, the `sniff-detective` and `minimalist`
agents, and `code-review` (mattpocock). **You also star:** `open-code-review`, `fallow`, `skylos`.

| Repo | ★ | Kind |
|---|---:|---|
| [`alibaba/open-code-review`](https://github.com/alibaba/open-code-review) | 41.1k | hybrid review system — starred |
| [`The-PR-Agent/pr-agent`](https://github.com/The-PR-Agent/pr-agent) | 13.1k | PR reviewer |
| [`repowise-dev/repowise`](https://github.com/repowise-dev/repowise) | 7.0k | code-health scores |
| [`kucherenko/jscpd`](https://github.com/kucherenko/jscpd) | 6.3k | copy/paste detector, 220+ languages |
| [`fallow-rs/fallow`](https://github.com/fallow-rs/fallow) | 4.9k | TS/JS static analysis — starred |
| [`sentrux/sentrux`](https://github.com/sentrux/sentrux) | 3.3k | architectural sensor for agents |

**Verdict.** Your review stack is judgement; it has no *measurement* under it. Give
`sniff-detective` one deterministic input: **`jscpd`**, which finds duplication, a waste signal
no prompt finds reliably. `fallow` does the same job for TS and is already starred.

**Update 09-29 (to §10).** `hyhmrright/brooks-lint` (1.5k, reviews grounded in 12 classic books) overlaps your book-derived
`refactoring-pass` and `legacy-code-changes`: diff its rules against those two. `backnotprop/plannotator` (9.1k) annotates
plans and diffs visually and fits the `grilling` → `to-spec` loop.

**Applied 09-29.**
- **What runs.** The review stack in use is `sniff-detective`, `minimalist` and `code-review`. `cold-warm-review`, `refactoring-pass`,
  `legacy-code-changes` and `diagnosing-bugs` are `installed: true` but overridden off; they go to the end-of-walk override batch.
- **To the [practicality trial](README.md#pending--practicality-trial-separate-task).** `jscpd` (as input to `sniff-detective`), `ponytail`
  (against `engineering-discipline.md`), and the PR-platform tools `pr-agent`, `open-code-review`, `repowise`, `sentrux`.
- **Withdrawn.** The `brooks-lint` diff: the two skills it targets are off.
- **Passed.** `plannotator`.
- **Config.** No change.

## 11. Spec-driven planning

**You run:** `to-spec`, `to-tickets`, `grill-with-docs` and `wayfinder` (mattpocock), and `architecture-decision-records` (ECC).

| Repo | ★ | Note |
|---|---:|---|
| [`github/spec-kit`](https://github.com/github/spec-kit) | 138.8k | GitHub's SDD toolkit |
| [`Fission-AI/OpenSpec`](https://github.com/Fission-AI/OpenSpec) | 70.3k | SDD for AI assistants |
| [`gsd-build/get-shit-done`](https://github.com/gsd-build/get-shit-done) | 64.5k | **archived** |
| [`bmad-code-org/BMAD-METHOD`](https://github.com/bmad-code-org/BMAD-METHOD) | 53.4k | agile-with-agents method |

**Verdict.** No change needed. The mattpocock skills are lighter and already installed. If you
ever want a heavier process, `spec-kit` is the one with an owner that will outlast the trend.

**Applied 09-29.** Holds; no config change.
- **In use.** `grilling` → `to-spec` → `to-tickets`, with `grill-with-docs`, `wayfinder`, `domain-modeling`, `codebase-design` and `prototype` on.
- **Passed.** `spec-kit`, `OpenSpec` and `BMAD`; `get-shit-done` is archived.
- **To the override batch.** ECC `architecture-decision-records` is overridden off and duplicates `domain-modeling`'s ADR role, so it is marked for `installed: false`.
  `triage` and `wizard` are overridden off and join the same batch.
- **Passed 09-30: `govctl`** (Rust CLI for RFC, ADR and work-item governance). It duplicates the chain above. Its `decision-analysis` skill (premortem, go/no-go) is noted as a reference ([note](../2026-09-30-explore/govctl.md)).

## 12. Orchestration

**You run:** `team-agent-orchestration`, `claude-devfleet`, `council`, `parallel-execution-optimizer` (ECC), and `autopilot` (omc). **You also star:** `orca`, `herdr`.

| Repo | ★ | Kind |
|---|---:|---|
| [`stablyai/orca`](https://github.com/stablyai/orca) | 77.9k | ADE for a fleet of agents — starred |
| [`code-yeongyu/oh-my-openagent`](https://github.com/code-yeongyu/oh-my-openagent) | 69.4k | OpenCode orchestration layer |
| [`herdrdev/herdr`](https://github.com/herdrdev/herdr) | 40.7k | terminal runtime for agents — starred |
| [`wshobson/agents`](https://github.com/wshobson/agents) | 39.9k | multi-harness plugin marketplace |
| [`BloopAI/vibe-kanban`](https://github.com/BloopAI/vibe-kanban) | 28.2k | kanban over coding agents |
| [`smtg-ai/claude-squad`](https://github.com/smtg-ai/claude-squad) | 8.5k | manage many terminal agents |

**Verdict.** `agent-orchestration.yaml` has eight rows installed and you star two orchestration
*apps*. That's enough surface. Before adding any, use `skill-telemetry` to see which of the
eight actually fire.

**Update 09-29 (to §12).** New primitive, not another runner: **`max-sixty/worktrunk`** (8.5k, worktree CLI) and
**`Ataraxy-Labs/weave`** (1.3k, merge driver); see §22. You star six runners; that is enough.

**Applied 09-29.**
- **`claude-devfleet` → `installed: false`.** It needs a separate DevFleet server over MCP (`localhost:18801`), and you don't run one.
- **On:** `team-agent-orchestration`, `council`, `parallel-execution-optimizer`. The first and last overlap; drop whichever never fires once telemetry has data (1 row so far).
- **To the override batch:** `team-builder`, `dynamic-workflow-mode`, `autoresearch` and `autopilot`.
- **Passed:** all the orchestration apps.

## 13. Deep research

**You run:** `autoresearch` (omc, via `karpathy/autoresearch`), `research` (mattpocock), and
`research-ops` (ECC). **You also star:** `hyperresearch`, `claude-deep-research-skill`.

| Repo | ★ | Kind |
|---|---:|---|
| [`mvanhorn/last30days-skill`](https://github.com/mvanhorn/last30days-skill) | 62.8k | recent-signal research across Reddit/X/HN |
| [`assafelovic/gpt-researcher`](https://github.com/assafelovic/gpt-researcher) | 29.6k | autonomous research agent |
| [`jordan-gibbs/hyperresearch`](https://github.com/jordan-gibbs/hyperresearch) | 3.5k | Claude Code deep-research — starred |

**Verdict.** Three installed and two starred already cover this. `last30days-skill` is
the one with a distinct angle (recency and social sources), if that's a need.

**Applied 09-29.** Before this walk, none of the three research skills was running: all were overridden off. One is kept: **`research` (mattpocock)**.
It is a primary-source background agent that writes one cited Markdown file, which matches how `research/` already works.
Its `settings.json` override comes off after sync.
- **`research-ops` → `installed: false`.** It wraps an ECC stack (`deep-research`, `exa-search`, …) that isn't installed.
- **`autoresearch` → `installed: false`.** It is an evaluator-driven improvement loop, not research. This section misfiled it.
- **`hyperresearch`** goes into the [practicality trial](README.md#pending--practicality-trial-separate-task) against `research`.
- **Passed:** `last30days-skill`, `gpt-researcher` and `claude-deep-research-skill`.

## 14. Diagrams

**You run:** `mermaid-diagrams` (custom, evidence-traced Mermaid) and `archify` (cloned, starred).

| Repo | ★ | Output |
|---|---:|---|
| [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design) | 42.4k | editorial HTML + SVG ("no Mermaid slop") |
| [`d2lang/d2`](https://github.com/d2lang/d2) | 25.5k | D2 diagram language |
| [`yizhiyanhua-ai/fireworks-tech-graph`](https://github.com/yizhiyanhua-ai/fireworks-tech-graph) | 11.5k | SVG/PNG tech diagrams |
| [`Agents365-ai/drawio-skill`](https://github.com/Agents365-ai/drawio-skill) | 9.7k | draw.io from code/IaC/SQL |
| [`likec4/likec4`](https://github.com/likec4/likec4) | 5.7k | architecture-as-code (C4) |
| [`coleam00/excalidraw-diagram-skill`](https://github.com/coleam00/excalidraw-diagram-skill) | 4.9k | Excalidraw |

**Verdict.** Keep `mermaid-diagrams`. Its evidence-tracing is the part no competitor has. If you
want a second renderer for polished output, **`diagram-design`** is the natural pair: Mermaid
for truth, diagram-design for presentation.

**Update 09-29 (to §14).** `diagram-design` is the only alternative to judge visually against an `archify` output, not on stars.
`oh-my-mermaid` (2.3k, last push 04-07) is stale. Note `archify` is starred and covers repo-grounded diagrams plus Mermaid input.

**Applied 09-29.** **`archify` is the main diagram tool.** It is hand-installed from its reference clone and covers repo-grounded diagrams,
Mermaid input and presentation-grade HTML/SVG. `mermaid-diagrams` is `installed: false` (it stays in `custom/`), so the "Mermaid + diagram-design"
pairing above is moot. All six repos are passed. No config change.

## 15. Obsidian

**You run:** `custom/skills/obsidian/`, with `obsidian-syntax`, `obsidian-todo`, `obsidian-vault` and
`save-session`. **You also star:** `axton-obsidian-visual-skills`, `claude-canvas`, `second-brain-os`, `smart-second-brain`.

| Repo | ★ | Kind |
|---|---:|---|
| [`kepano/obsidian-skills`](https://github.com/kepano/obsidian-skills) | 48.9k | agent skills for Obsidian CLI + open formats, from Obsidian's CEO |
| [`YishenTu/claudian`](https://github.com/YishenTu/claudian) | 15.5k | Claude Code inside the vault |
| [`AgriciDaniel/claude-obsidian`](https://github.com/AgriciDaniel/claude-obsidian) | 15.2k | self-organizing second brain |
| [`logancyang/obsidian-copilot`](https://github.com/logancyang/obsidian-copilot) | 7.8k | agents in Obsidian |

**Verdict. New, and the highest-leverage diff in this list.** `kepano/obsidian-skills` covers the
same ground as your `obsidian-syntax` and `obsidian-vault`, and comes from the person who
defines the formats. Diff them file by file. Where kepano's is correct and yours only restates
it, **adopt his** and keep your `obsidian-todo` and `save-session`, which are yours alone.

**Update 09-29 (to §15).** More vault+agent systems: `obsidian-mind`, `obsidian-second-brain`, and three LLM-wiki
implementations (Tier 9 in `collections.md`). Read them against your `custom/reference/llm-wiki.md`; none replaces the format-skills diff.

**09-29 walk: skipped, no change.**
- **Open bug.** `save-session` is the only installed Obsidian skill. Its link `../obsidian-vault/VAULT.md` (vault location) is dangling in
  `~/.claude/skills/`, because `obsidian-vault` is `installed: false`.
- **Fixes.** Either install `obsidian-vault`, or move `VAULT.md` into `save-session/`.

## 16. Writing and anti-slop

**You run:** `sharpening-wording`, `receipts`, the `information-report` rule, and `humanizer` (cloned). **You also star:** `no-ai-slop`.

| Repo | ★ | Kind |
|---|---:|---|
| [`blader/humanizer`](https://github.com/blader/humanizer) | 52.0k | **yours** |
| [`petergyang/no-ai-slop`](https://github.com/petergyang/no-ai-slop) | 11.2k | 20+ slop patterns — starred |
| [`conorbronsdon/avoid-ai-writing`](https://github.com/conorbronsdon/avoid-ai-writing) | 4.7k | audit + rewrite |
| [`Nanako0129/sepia`](https://github.com/Nanako0129/sepia) | 2.8k | de-AI writing skill |

**Verdict.** Covered. `sharpening-wording` and `receipts` do something none of these do: they
check claims, not just tone. Leave it.

**Applied 09-29.** The "covered" premise is false.
- **What is off.** `sharpening-wording`, `receipts` and every `content-writing.yaml` row are `installed: false`.
- **What is on.** Only `information-report.md`, and it governs chat replies only.
- **To the trial.** It now asks "no skill vs `sharpening-wording` vs `humanizer`" ([practicality trial](README.md#pending--practicality-trial-separate-task)).
- **To the trial (09-30).** `no-ai-slop` joins as a cheaper arm against `humanizer`: 97 lines vs 397, and it has a detect-only mode ([note](../2026-09-30-explore/no-ai-slop.md)).
  - **Trial result: still no skill.** The unedited original ranked 1st on 2 of 3 drafts. `no-ai-slop` ranked 2nd on all 3, and `humanizer` last on 2 ([report](../2026-09-30-trial/README.md)). The clone was removed.
- **Passed.** `avoid-ai-writing` and `sepia` do the same job as `humanizer`.
- **Config.** No change.

## 17. Frontend design skills

**You run** (cloned): `taste-skill`, `impeccable`, `ui-ux-pro-max`, and `awesome-design-md` (starred).

| Repo | ★ | Kind |
|---|---:|---|
| [`emilkowalski/skills`](https://github.com/emilkowalski/skills) | 41.1k | design-engineer skills |
| [`Nutlope/hallmark`](https://github.com/Nutlope/hallmark) | 29.1k | anti-slop design skill |
| [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) | 24.4k | HTML-native design skill |
| [`shadcn-ui/lint`](https://github.com/shadcn-ui/lint) | 2.8k | **agent-first linter** for Tailwind design systems |

**Verdict.** You have three taste skills. What's missing is enforcement: **`shadcn-ui/lint`**
turns design rules into a linter the agent must pass. It's brand new (September) and small, but
it's the only deterministic check in this band. It pairs with `css-engineering`.

**Applied 09-29.** The section is moot: no frontend is in use.
- **Clones and rows.** The four taste clones are commented out and their rows were deleted (section "Before anything else").
- **Everything else off.** `frontend.yaml`, `css-engineering` and `react-engineering` rows are all `installed: false`, and the `frontend-design` plugin is off.
- **Withdrawn / passed.** `shadcn-ui/lint` is withdrawn, and all four repos are passed. If frontend returns, start from your own `css-engineering`/`react-engineering`.
- **Config.** No change.

## 18. Documents to Markdown

**You star (none installed):** `docling`, `markpdfdown`, `anydoc`, `Stirling-PDF`.

| Repo | ★ | Kind |
|---|---:|---|
| [`microsoft/markitdown`](https://github.com/microsoft/markitdown) | 187.0k | Office/PDF → Markdown, Python |
| [`opendatalab/MinerU`](https://github.com/opendatalab/MinerU) | 80.6k | complex PDFs → Markdown/JSON |
| [`docling-project/docling`](https://github.com/docling-project/docling) | 67.9k | starred |
| [`datalab-to/marker`](https://github.com/datalab-to/marker) | 40.0k | PDF → Markdown |
| [`firecrawl/anydoc`](https://github.com/firecrawl/anydoc) | 22.0k | Rust, many formats — starred |

**Verdict.** Four stars, none in the catalog. It's fine as a toolbox, but if one goes into a
skill, make it **`markitdown`** (widest format coverage, simplest install). Reach for `MinerU`
only for layout-heavy PDFs.

**Applied 09-29.** Covered without new tools.
- **What already covers it.** `pandoc` and `pdftotext` are on PATH. `Read` handles PDFs natively, the `anthropic-skills` pdf/docx/xlsx skills are built in, and `graphify`
  ingests PDFs.
- **If needed.** `uvx markitdown <file>` runs it with no install and no row.
- **Passed.** All five; `MinerU` only for layout-heavy PDFs.
- **Config.** No change.

## 19. MCP servers — the other gap

**You run:** no MCP rows anywhere in `config/`. `context7` and `github` sit in the plugin wishlist with `installed: false`.

| Repo | ★ | Why |
|---|---:|---|
| [`upstash/context7`](https://github.com/upstash/context7) | 62.4k | current library docs; already in your wishlist |
| [`ChromeDevTools/chrome-devtools-mcp`](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 52.6k | browser debugging for frontend work |
| [`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp) | 37.6k | already in your wishlist as a plugin |
| [`github/github-mcp-server`](https://github.com/github/github-mcp-server) | 33.2k | official GitHub server |

**Verdict.** Flip `context7` and `github` to `installed: true` in `config/claude/plugins.yaml`.
They're already curated; they just never got switched on.

**Update 09-29 (to §19).** `settings.json` has `context7`, `github` and `playwright` plugins **off**. The 09-25 advice to flip
`context7` and `github` on conflicts with that pruning; leave them off until a task needs them.

**Applied 09-29.** No MCP server added, because `codegraph` is the only one needed.
- **GitHub.** The `gh` CLI covers it with no per-request schema cost; 09-03 measured that cost for MCP delivery.
- **Passed.** `context7`, `chrome-devtools-mcp` and `playwright-mcp`.
- **Plugins.** Every row in `config/claude/plugins.yaml` and `config/cursor/plugins.yaml` is commented out, deliberately. Plugins are
  managed in `settings.json` directly, not by the catalog; `learning-output-style` and `hookify` are on.
- **Config.** No change.

## 20. Recall from history you already have

**You run:** `save-session` (writes what *you* choose to the Obsidian vault). **You star:** nothing here.

| Repo | ★ | Kind |
|---|---:|---|
| [`Dicklesworthstone/coding_agent_session_search`](https://github.com/Dicklesworthstone/coding_agent_session_search) | 1.2k | TUI+CLI index across agents' local session logs |
| [`ctxrs/ctx`](https://github.com/ctxrs/ctx) | 1.1k | "instant recall": search history already on your machine |
| [`vshulcz/deja-vu`](https://github.com/vshulcz/deja-vu) | 1k | searchable session memory |
| [`jhlee0409/claude-code-history-viewer`](https://github.com/jhlee0409/claude-code-history-viewer) | 2.2k | desktop history browser |
| [`yigitkonur/cli-continues`](https://github.com/yigitkonur/cli-continues) | 1k | resume a session in another tool |

**Verdict.** New category, and it fits a memory-off setup: `save-session` keeps what you chose, these search everything else.
All are young (~1k★); `ctx` is the lightest. Try one before writing a search skill.

**Applied 09-29.**
- **Baseline.** It is free: `rg` over the `~/.claude/projects/*.jsonl` transcripts already on disk.
  - **09-30 caveat.** Transcripts are kept only for `cleanupPeriodDays` (default 30). It is unset here, and the oldest transcript on disk is from 2026-08-31, so every recall arm covers only one month until it is raised.
- **To the trial.** `ctx` goes into the [practicality trial](README.md#pending--practicality-trial-separate-task) against that baseline, on real recall questions.
- **Passed.** The other four.
- **Config.** No change.

## 21. Seeing what actually reaches the model

**You run:** `statusline.sh`, `skill-telemetry.sh`, and `research/context-decay`, which reasons from documentation.

| Repo | ★ | Shows |
|---|---:|---|
| [`tigerless-labs/cost-xray`](https://github.com/tigerless-labs/cost-xray) | 3.0k | what Claude Code / Codex *send* to the API, and what each part costs |
| [`liaohch3/claude-tap`](https://github.com/liaohch3/claude-tap) | 3.2k | intercepts and inspects agent API traffic |
| [`matt1398/claude-devtools`](https://github.com/matt1398/claude-devtools) | 4.0k | session logs and tool calls |

**Verdict.** The gap in your measurement: **run `cost-xray` or `claude-tap` for one session** and put the real payload numbers
in `research/context-decay`. Then drop it.

**Applied 09-29.**
- **Free baseline, missed above.** The built-in `/context` breaks down the live context.
- **Measure the sync.** Run `/context` before and after the walk's sync; that turns the override cleanup into a measured saving for `context-decay`.
- **Trial.** `cost-xray` is already in the [practicality trial](README.md#pending--practicality-trial-separate-task).
- **Passed.** `claude-tap` (same job) and `claude-devtools` (log viewer).
- **Config.** No change.

## 22. Worktrees and merge

**You star** six runners (herdr, orca, oh-my-claudecode, jcode, claudecodeui, bub) and run none daily.

| Repo | ★ | Kind |
|---|---:|---|
| [`max-sixty/worktrunk`](https://github.com/max-sixty/worktrunk) | 8.5k | CLI for git worktrees, built for parallel agents |
| [`Ataraxy-Labs/weave`](https://github.com/Ataraxy-Labs/weave) | 1.3k | entity-level merge driver; resolves false conflicts |
| [`Ataraxy-Labs/sem`](https://github.com/Ataraxy-Labs/sem) | 3.4k | entity-level diff, blame, impact analysis |

**Verdict.** What no runner gives you: a small worktree primitive and a merge that survives parallel edits.
`worktrunk` + `weave` (one `.gitconfig` line) add nothing to context. Only if you run parallel agents at all.

**09-29 walk: skipped, no change.** Built-in worktrees cover `worktrunk`.

# Part 2 — Terminal and CLI

Your stack from the stars: **kitty** and **warp** (terminals), a **ghostty** config generator, **NvChad**,
**fzf**, **lazygit**, **yazi** *and* **superfile**, and **thefuck**. TUI frameworks: **bubbletea**,
**ratatui**, **ink**. The `cli-engineering` customRepo already covers **shellcheck**, **bats**
and **shfmt**.

| Area | You have | Top-starred alternatives | Verdict |
|---|---|---|---|
| Terminal | kitty 35.1k, warp 65.2k | [`ghostty`](https://github.com/ghostty-org/ghostty) 61.5k, [`wezterm`](https://github.com/wezterm/wezterm) 29.0k | You star a *Ghostty config generator* but not Ghostty. Pick one daily terminal; three is the smell. |
| Editor distro | NvChad 28.5k | [`LazyVim`](https://github.com/LazyVim/LazyVim) 27.5k | Equivalent; stay. |
| File manager | yazi 42.4k, superfile 23.4k | — | Two starred for one job. yazi is the stronger project; drop one. |
| Git TUI | lazygit 82.7k | [`gitui`](https://github.com/gitui-org/gitui) 22.5k | lazygit wins. |
| Navigation / history / prompt | — | [`zoxide`](https://github.com/ajeetdsouza/zoxide) 39.7k, [`atuin`](https://github.com/atuinsh/atuin) 31.8k, [`starship`](https://github.com/starship/starship) 60.0k | **The real gap.** None starred; these are the three most-adopted shell upgrades after fzf. |
| Multiplexer | — (herdr for agents) | [`zellij`](https://github.com/zellij-org/zellij) 35.5k | Optional; herdr covers the agent case. |
| Reviewing agent diffs | — | [`modem-dev/hunk`](https://github.com/modem-dev/hunk) 9.4k, [`agavra/tuicr`](https://github.com/agavra/tuicr) 3.2k | New category: terminal diff viewers built for reviewing agent output. `hunk` fits `cold-warm-review`. |
| Shell script authoring | cli-engineering (shellcheck, bats, shfmt) | [`gum`](https://github.com/charmbracelet/gum) 24.4k, [`vhs`](https://github.com/charmbracelet/vhs) 21.0k, [`bashly`](https://github.com/bashly-framework/bashly) 2.5k | Add **gum** to `shell-cli-authoring` (interactive prompts) and **vhs** to `shell-cli-docs` (recorded demos). Neither is referenced today. |
| TUI frameworks | bubbletea, ratatui, ink | [`textual`](https://github.com/Textualize/textual) 37.3k, [`opentui`](https://github.com/anomalyco/opentui) 13.4k | Covered for Go/Rust/TS; add textual only if Python TUIs come up. |
| Dotfiles | — | [`chezmoi`](https://github.com/twpayne/chezmoi) 21.7k, [`omacom/omarchy`](https://github.com/omacom/omarchy) 43.1k | You star six Hyprland dotfile repos and manage none. `chezmoi` is the tool; `omarchy` is the opinionated Hyprland/Arch setup your ricing stars orbit. |

**Applied 09-29.** The table above judged from stars. Installed reality (PATH and `config.fish`):
- **Already decided.** One terminal (kitty) and one file manager (yazi); lazygit, fzf.
- **Not a gap.** `zoxide`, `atuin` and `starship` are **installed and wired**, so the "real gap" row is wrong.
- **Starred only.** `nvim` is absent, so NvChad is starred only.
- **Passed.** `gum`/`vhs` references in `cli-engineering` (neither is installed, so it would be a speculative edit), plus `hunk`, `zellij`, `chezmoi`, `ghostty` and `wezterm`.
- **Config.** No change.

# Part 3 — Design, diagrams and docs beyond agents

| Area | You have | Worth knowing | Verdict |
|---|---|---|---|
| Whiteboards | excalidraw 132.9k, tldraw 50.6k | [`drawio`](https://github.com/jgraph/drawio) 8.3k | Covered. |
| Text-to-diagram | mermaid 90.4k | [`d2`](https://github.com/d2lang/d2) 25.5k, [`plantuml`](https://github.com/plantuml/plantuml) 13.3k, [`kroki`](https://github.com/yuzutech/kroki) 4.3k | Mermaid is right for GitHub-rendered docs. `kroki` is the escape hatch if you need several formats behind one API. |
| Slides from Markdown | — | [`slidev`](https://github.com/slidevjs/slidev) 48.8k, [`marp`](https://github.com/marp-team/marp) 12.6k | Only if you present; nothing in the catalog needs it. |
| Docs sites | blume 1.7k (starred) | [`docusaurus`](https://github.com/facebook/docusaurus) 66.3k, [`starlight`](https://github.com/withastro/starlight) 9.3k | `blume` is new and "for humans and agents"; `starlight` is the safe pick. |
| Markdown lint | — | [`markdownlint`](https://github.com/DavidAnson/markdownlint) 6.4k, [`textlint`](https://github.com/textlint/textlint) 3.2k | This repo is mostly Markdown. `markdownlint` in pre-commit is cheap insurance. |
| ADRs | `architecture-decision-records` (ECC) | [`adr/madr`](https://github.com/adr/madr), [`adr-tools`](https://github.com/npryce/adr-tools) 5.7k | Covered by the skill. |

**Applied 09-29.** Mostly moot, and no config change:
- **Diagrams.** They go through `archify` (§14).
- **ADRs.** They sit with `domain-modeling`, since the ECC skill is overridden off and marked for the batch.
- **Candidate only.** `markdownlint` in pre-commit. The repo has no pre-commit today, so it would be a new repo feature, not a catalog change.

# Final verdict

**Act on these, in order of cost** (updated 2026-09-29; revisions marked):

1. **Star the nine repos you already clone.** Zero cost, and it fixes the profile signal.
2. **Install your own `ssot-guard`.** ~~Flip `context7` and `github` on~~ *(revised 09-29: leave them off; your config prunes plugins)*.
3. **Add `NVIDIA/SkillSpector`** before `catalog sync`. It was the skill-scanner gap on 09-17; it now has a clear candidate.
4. **Add `claude-context`** beside codegraph and graphify for semantic search, and stop starring graph tools.
5. **Diff `custom/skills/obsidian` against `kepano/obsidian-skills`.** Adopt his format skills and keep your todo and session skills.
6. **Add one input compressor (`rtk`)**, and stop starring more. ~~Pick `claude-mem`~~ *(revised 09-29: withdrawn; memory is off by config)*.
7. **Add `destructive_command_guard`** before leaning on `autopilot` or `autonomous-loops` — *after* checking ECC's `safety-guard` (§9).
8. **(09-29)** **Read `microsoft/apm` and `skillshare` against `catalog`** (§5), 20 minutes, no install.
9. **(09-29)** **Run `cost-xray` or `claude-tap` for one session** and feed `research/context-decay` (§21).
10. **(09-29)** **`worktrunk` + `weave`** if you run parallel agents (§22).

**Carried over, smaller:** `ruler` for the rules duplication; `gum` and `vhs` into
cli-engineering; `jscpd` under `sniff-detective`; `shadcn-ui/lint` for design enforcement.

**What to trust.** The head-to-heads, because both halves are checkable: the competitor's
README, and your own `config/` and `custom/`. Trust star counts far less. **Nothing was
installed.**
