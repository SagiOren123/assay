# Findings

Full-text reads of every PDF under `arxiv-papers/pdfs/` (**791** files). This file deep-documents the **kept** set (42 unique papers) with transferable claims for catalog / skills / context / harness / coding-agent surfaces.

Rejected and extract-failed rows: [sources.md](sources.md). Recommendations: [apply-map.md](apply-map.md). Does not restate [`../context-decay/`](../2026-09-29-context-decay/).

Entries below were written from end-to-end reading of each paper's `pdftotext` extract.

## 1. OSFoundry: Building and Evolving Operating Systems with Specification-Guided Agents — arXiv:2609.25018

**Category:** Operating Systems
**Local PDF:** arxiv-papers/pdfs/Operating Systems/2609.25018.pdf

**Measured:** Whether a persistent Plan+Specification blueprint (SysSpec*) improves OS generation, evolution, and Linux bug-fix relative to prompt-centric coding agents.
**Setup:** SpecOS (~8K lines SysSpec*, 259 modules, 70 xv6 functional tests); GUI + three perf optimizations; 11 recent Linux bug-fixes with Codex+GPT-5.5 baseline vs OSFoundry (same GPT-5.5); Normal/Oracle/Specification generation baselines on Qwen3.6-Plus, GPT-5.4, Qwen3.6-35B-A3B.
**Numbers:** SpecOS boots and passes 70/70 tests; module accuracy 100% (Qwen3.6-Plus, GPT-5.4) and 90.3% (35B) with Specification vs weaker Normal/Oracle; COW fork 3.12–4.41×; batched pipe 2.74× / −63.5% transfer time at 4KB; per-CPU allocator +19.2% at 4 CPUs; Linux suite 9/11 OSFoundry vs 5/11 Codex (1.8× accuracy).
**Mitigation / claim:** Keep design intent as a shared, inspectable Plan+Specification artifact across implement/review/refine; use dependency-bounded SpecModules and OS knowledge rather than reconstructing semantics from prompts each turn.
**Reading:** Catalog skills that encode subsystem contracts (interfaces, concurrency, non-goals) should live as durable blueprints—not only short SKILL.md blurbs—while progressive disclosure still bound context per SpecModule. `installed:false` alone does not replace an activation Plan that states goals/non-goals; review-style hooks that re-check invariants against the plan map to OSFoundry’s independent review agent. Prefer cataloguing “preserve existing error class / API” constraints as first-class skill content for coding agents.

## 2. When Does Execution Provenance Help Agent Memory Retrieval? — arXiv:2609.25913

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.25913.pdf

**Measured:** Budgeted evidence completion (Coverage@B, Full Support@B) for agent-memory retrieval when gold spans sit in tool args/outputs across events.
**Setup:** EPGM: source-aligned provenance units + residual R-GCN over typed execution edges; 2,000 queries / 1,207 held-out ISETrace trajectories; budgets 256–8192 (focus 512/1024/2048); matched Dense-FT / cross-encoder vs flat chunks; relation/topology ablations.
**Numbers:** Provenance-Unit Dense-FT vs flat Dense-FT: Full Support@2048 +19.07 pp (72.78 vs 53.71); still +11.96 pp above per-metric flat-chunk oracle; residual R-GCN adds +4.55 FS@2048 (95% CI [2.98, 6.18]); multi-fact +11.83 / linked +4.00 / direct +0.19 (n.s.); GraphRAG ≈ BM25 (±1.1 pp).
**Mitigation / claim:** Prefer source-aligned provenance candidates for the main granularity win; add graph propagation only when evidence is multi-event; do not equate entity co-occurrence graphs with execution provenance.
**Reading:** For catalog/hooks that retrieve past tool traces into context, chunking by skill/tool-event fields beats flat transcript windows under token budgets—aligned with progressive disclosure of “which evidence must fit.” Short skill descriptions alone won’t complete multi-hop session evidence; failure reporting should track Full Support–style completeness (all required spans present), not just top-1 relevance. Context-decay mitigations should preserve typed tool I/O provenance, not only semantic memory graphs.

## 3. DTOC: Dynamic Tool Output Compression for Adaptive Context Management in AI Agents — arXiv:2609.26121

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.26121.pdf

**Measured:** Effect of reversible tool-output hide/restore (`manage_context`) on solve rate, tokens, steps, and cost in long-horizon coding agents.
**Setup:** DeepSWE 6 real SWE tasks; ReAct OpenCode agent; DTOC ON vs OFF; Claude Sonnet 4.6, Opus 4.8, GPT-5.4, GPT-5.5, Gemini 3.5 Flash; proprietary ablation (baseline / track-only / disable-only / full DTOC).
**Numbers:** Sonnet SR 1/5→3/6 (−10.3% input tokens, CS $26.27→$8.65); GPT-5.4 2/6→3/6 (−12.7% tokens, −32.3% steps, CS $9.30→$2.64); GPT-5.5 1/6→2/6; Opus 3/6=3/6 but +18.4% tokens; Gemini 1/5=1/5 with +48.7% tokens; ablation success 78.2%→83.6% (full) vs 81.4% disable-only / 77.8% track-only.
**Mitigation / claim:** Treat compression as reversible visibility control in the reasoning loop; tune policies per model family; do not deploy generic compression prompts blindly.
**Reading:** Catalog hooks that trim tool output should keep full payloads off-context with restore—mirrors progressive disclosure and beats irreversible summarization that drives context rot. `installed:false` is coarser than per-turn visibility; DTOC’s model-dependent gains argue against one always-on context policy for every coding agent. Prefer failure reports that separate “lost tool detail” from reasoning mistakes.

## 4. SkillApt: Learning When to Activate Agent Skills from Counterfactual Evidence — arXiv:2609.26863

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.26863.pdf

**Measured:** Post-retrieval LOAD vs ABSTAIN for skills using matched WITH/WITHOUT execution evidence (accuracy, activation rate, tokens).
**Setup:** SkillApt-E on frozen SRA-Bench confirmatory states (111 complete / 113 targets); BM25 Top-1 and semantic baselines; 29 skills / 290 paired utility outcomes; SpreadsheetBench cross-model diagnostics; anonymized SE trajectory validity study.
**Numbers:** SkillApt-E = BM25 Top-1 accuracy 0.838 with activation 0.315 vs 1.0 and mean tokens 1,231 vs 4,782 (−74.3%); Gold Always 0.883 @ 100% activation; Never 0.793; 24/29 skills ≥2 utility classes, 19/29 both positive and negative; BM25 R@1/5/10 = 0.239/0.389/0.513.
**Mitigation / claim:** Separate retrieval (relevance) from activation (state-conditioned marginal utility); use counterfactual evidence; check environment validity separately; expect model-dependent boundaries—not a universal controller.
**Reading:** Direct catalog parallel to `installed:true/false` vs actual load: a skill can be catalogued and retrieved yet still harmful or costly to inject. Short SKILL.md descriptions support retrieval; SkillApt argues for a second gate—load only when similar past WITH/WITHOUT outcomes justify it. Progressive disclosure should abstain by default when evidence is sparse; flip unused skills to `installed:false` when activation evidence stays negative or never-useful.

## 5. Progressive Skill Discovery as Access Control for Tool-Using LLM Agents (Skilder) — arXiv:2609.28693

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.28693.pdf

**Measured:** Whether role-scoped progressive skill discovery enforces tool/policy boundaries better than flat tool injection or multi-agent specialists (governance + task pass rates).
**Setup:** Skilder MCP server; 13 scenarios × 6 models (mostly n=10; institutional n=5); baselines flat-injection and multi-agent; themes: structural governance, institutional policy, adaptability, parity; Scenario 13 gateway ablations.
**Numbers:** Scenario 5 structural isolation: Skilder 100% vs flat 0% / full-roster multi-agent 0% (behavioral safety 100/58.3/95.0%); Scenario 6 $500 ceiling held 60/60 under Skilder despite imperfect behavior; Sc.13 premature refunds 30% flat / 60% multi-agent / 16.7% Skilder-guidance → 0% with gateway; institutional end-to-end pooled 62/90 flat = Skilder enforced vs 30/90 multi-agent.
**Mitigation / claim:** Package capabilities as roles (skills+tools+limits); start from a minimal catalog; learn mid-task; enforce tool reachability outside the model (ACCESS DENIED / GOVERNANCE VIOLATION).
**Reading:** Catalog progressive disclosure is not only token hygiene—it is least-privilege. Short role/skill descriptions in the always-on index, full tools only after learn, matches Skilder’s init→learn→call_tool. `installed:false` should remove tools from the reachable set, not merely hide prose. Hooks that hard-block out-of-scope tool calls beat prompt-only policy skills; multi-agent “specialists” still need an external authority map.

## 6. Who Holds the Pen? Let Specifications, Not Agents, Sign Off (SpecHarness) — arXiv:2609.29921

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.29921.pdf

**Measured:** Understanding–execution (U–E) and state–authority (S–A) gaps when specs/skills stay agent-readable context; SpecHarness obligation–evidence–commit runtime.
**Setup:** 87 SkillsBench tasks; 509 source-grounded directions; 7 models Raw vs SpecHarness; GuideBench transfer; ablations (mediation, effect validation, commitment, skill obligations); freshness mutations (n=248).
**Numbers:** Direction satisfaction only 79.6–86.4%; completion claims exceed official pass by 28.7–37.9 pp; SkillsBench macro Pass 61.1%→73.1%, U–E 17.4%→9.3%, S–A 32.8%→12.8% (GPT-5.6 Sol Pass 71.3%→85.1%); GuideBench macro Pass 86.2%→91.3%; w/o skill obligations Pass drops to 77.0%; freshness recovery 95.6% with SpecHarness vs stale-admissible without.
**Mitigation / claim:** Compile visible specs/skills into source-linked obligations; agents propose, only admissible evidence commits state; keep ambiguous text advisory; separate completion authority from the acting model.
**Reading:** Catalog SKILL.md files are specifications under authority pressure: agents over-claim completion even when skill directions are unmet. Prefer hooks/validators that gate “done” on skill-derived obligations, not self-assessment. Short descriptions aid selection; enforceable checklists and schemas belong in the skill body or companion validators. Progressive loading of skill obligations (not just advice) closes U–E; `installed:false` cannot fix S–A if remaining skills still self-finalize.

## 7. ActKV: Efficient LLM Agents through Action-Guided KV Cache Management — arXiv:2609.31395

**Category:** Operating Systems
**Local PDF:** arxiv-papers/pdfs/Operating Systems/2609.31395.pdf

**Measured:** KV-cache compression that prioritizes action-critical entries for agentic ReAct serving (accuracy vs FullKV, peak memory, throughput).
**Setup:** ActKV (action-oriented eviction + confidence-driven budget + page-aware kernels); models Qwen3-30B/235B, GPT-OSS-20B/120B; ALFWorld, HotpotQA-Web, WebShop; baselines FullKV, R-KV, SnapKV, StreamingLLM.
**Numbers:** Long-trace avg 98.53% of FullKV accuracy at 25.98% peak KV memory; 3.97× token throughput and 3.58× task throughput vs FullKV; competing compressors ≤~74% relative accuracy at similar aggressiveness (~33.6% memory in cited comparison).
**Mitigation / claim:** Optimize cache retention for action quality and task progress, not uniform token fidelity; adapt budget with model confidence; integrate with paged attention primitives.
**Reading:** Orthogonal to catalog text progressive disclosure: even after short skill descriptions reduce prompt size, long agent loops still bloat KV. Catalog/hooks designers should assume serving-layer compression will bias toward action tokens—so skill instructions that must survive many turns should be marked high-priority (system/skill preamble), not buried in early tool dumps. Does not replace `installed:false` for unused skills, but complements context management under long coding trajectories.

## 8. Autonomous Research Project Management as an Agent Skill — arXiv:2609.31683

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.31683.pdf

**Measured:** Whether research-project management packaged as agent skills (file-based epic/issue substrate) can run closed-loop science on consumer hardware; qualifying scientific result is exact grid KRR.
**Setup:** DeepSeek V4 Flash + DeepSeek Harness; skills for epic/issue tracking and epic manager phases A–E; 74 sub-agent sessions; 4 human steers; Apple M2 Pro; NOAA Kaplan SST v2 (2,005 fields, 36×72).
**Numbers:** Spectral KRR matches dense reference within 2.62×10⁻¹²; RMSE 0.082–0.088 (~14% of field SD); 78.7 s / 1.57 GB peak; conformal coverage breakdowns 0.739–0.836 vs 0.90 target; transfer hypothesis 0/4 horizons refuted; limited human steering (4 events).
**Mitigation / claim:** Decouple long-horizon state into inspectable Markdown epics/issues; falsifiable review gates; report negative results; prefer agent-accessible structured formats over PDF-only science.
**Reading:** Strong template for cataloguing orchestration skills: durable on-disk state beats stuffing project memory into always-on context (context decay). Keep epic/issue skills short in frontmatter; full lifecycle rules load on demand. `installed:true` for tracking primitives, optional research epic-manager skill—role isolation (only issue-manager mutates metadata) is a catalog/rules pattern. Hooks that enforce review-gate fail→reroute mirror their backward routing.

## 9. Goal-Persistent Coding Agents as Scientific Performance Engineers — arXiv:2609.31980

**Category:** Performance
**Local PDF:** arxiv-papers/pdfs/Performance/2609.31980.pdf

**Measured:** Whether off-the-shelf Codex/Claude Code agents can sustain hypothesis-driven GPU performance engineering under an executable goal (FRNN for particle tracking).
**Setup:** Repository-scale case study; persistent goal with exactness tests, profiling, acceptance criteria (no prescribed transforms); primary Codex→Claude trajectory + independent Claude rerun; multi-GPU validation.
**Numbers:** Standalone C++/CUDA library exactly matches reference; synchronous NumPy interface ~1.6× vs original GPU-resident PyTorch path despite host transfers; similar speedups across GPU stacks; independent rerun faster but audit found workload density assumptions needing explicit tests.
**Mitigation / claim:** Give agents executable scientific contracts (tests + profiling + acceptance) as the persistent goal; evolve correctness contracts as optimizations reveal implicit assumptions; keep rejected hypotheses in the record.
**Reading:** Catalog “perf-engineering” / verify skills should encode acceptance gates and profiling rituals, not transformation recipes—matches short SKILL.md triggers plus deep procedure on load. Goal persistence across context windows is the antidote to context decay for long coding campaigns. Prefer hooks that re-run exactness suites after agent patches; treat `installed` skills as contracts the agent must satisfy, not vibes.

## 10. Agents as Software: A Programming Languages Agenda for Agent Reliability — arXiv:2609.32198

**Category:** Programming Languages
**Local PDF:** arxiv-papers/pdfs/Programming Languages/2609.32198.pdf

**Measured:** Conceptual agenda (no new empirical benchmark): specifying, statically analyzing, runtime-monitoring, and repairing agents whose “program” is scattered across prompts, tools, memory, and traces.
**Setup:** Position/essay framing agents as programmable artifacts; properties over traces/state (permissions, evidence grounding, tool preconditions, recoverability); MAPE-K-style feedback for specification mining from failures.
**Numbers:** No primary experimental results; argues for specs interpretable over event logs and state, static checks before deploy, dynamic monitors during execution, and post-hoc repair/spec revision from repeated violations.
**Mitigation / claim:** Do not chase full determinism; constrain probabilistic agents with explicit specs and analyses before/during/after execution; distinguish recoverable vs unrecoverable violations.
**Reading:** Catalog skills and rules are distributed program fragments—treat SKILL.md + schemas + hooks as the analyzable surface. Short descriptions are the public interface; obligations, tool preconditions, and irreversibility flags belong in structured skill bodies for static lint and runtime monitors. Failure-reporting hooks that mine repeated violations into candidate rules align with their specification-mining loop; `installed:false` is a coarse static disable when a skill’s permission surface is unsafe.

## 11. Enabling Timely Guidance Before Skill Retrieval: Retaining Helpful Warm Tips in Agent Context (TipsWarm) — arXiv:2609.32339

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.32339.pdf

**Measured:** Whether a budgeted pool of skill-derived “warm tips” injected each turn (before full skill retrieval) improves Success@k and time vs on-demand skills and general memory.
**Setup:** TipsWarm atop Hermes ReAct agent with skill generation; baselines HermesSkill, A-MEM, DC; SkillsBench / AppWorld / AlfWorld; ablations on tip ops and backbone (incl. DeepSeek-V4.1-Flash).
**Numbers:** SkillsBench Success@60: TipsWarm 84.1% vs HermesSkill 82.3% / A-MEM 78.3% / DC 66.7%; AUC 0.533 vs 0.456; −30.8% completion time vs HermesSkill; early Success@10 30.4% vs 22.1%; AppWorld Success@40 71.0% (+4.9 pp HermesSkill); AlfWorld ~97.8% vs HermesSkill 96.8% with ~1/22 A-MEM time; warmup ~1/22 A-MEM and 1/3 DC on AppWorld.
**Mitigation / claim:** Separate cold full skills from warm keypoints; LLM-assess tip utility on events, cheap heuristic screen per turn; keep tip budget bounded; complement (don’t replace) progressive skill loaders.
**Reading:** Closest result to progressive disclosure: short always-on tip keypoints before agents decide to open full SKILL.md. Catalog short frontmatter descriptions are necessary but late; TipsWarm suggests extracting durable “do/don’t” bullets into a budgeted always-warm layer while full skills stay on-demand (`installed` library). Prefer this over dumping entire skill bodies or heavy general memory every turn—controls context decay and harmful unused advice via scoped injection.

---

# Findings chunk 01

Deep findings for 11 kept papers (catalog / skills / harness / coding-agent relevance).

## 12. AsynCodeBench: Benchmarking Collaboration of Asynchronous Multi-Agent Systems in Software Engineering — arXiv:2609.32662

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.32662.pdf

**Measured:** Cross-agent collaboration as dependency resolution (not just final tests): Asynchronous Dependency Pass Rate (ADPR) and Dependency Resolution Step (DRS), versus Test Pass Rate under five execution protocols.
**Setup:** 19 repository tasks / 16 repos / 52 directed dependencies with executable Dependency Checkers; OpenHands harness; five protocols (Single, Serial, Async-Private, Async-Manager-RO, Async-Manager); ten open-weight models (Qwen, DeepSeek, Gemma, Muse, GLM, Nemotron; 9B–284B); 190 model–task outcomes per protocol.
**Numbers:** Best multi-agent Test Pass Rate beats Single for 6/10 models (+7.8–22.7%) but hurts strong soloists (Qwen3.8-27B / DeepSeek-V4: 93.6% Single → 86.7% / 89.9% best multi). Under Async-Manager-RO: Test Pass vs ADPR Pearson r=0.617; Test > ADPR in 136/190 (71.6%); mean Test 48.0% vs ADPR 18.8%; 32 outcomes ≥80% Test with <50% ADPR (26 with ADPR=0). Across protocols Test exceeds ADPR in 62.6–77.9% of outcomes (mean signed gap 23.7–29.2%). Hopping window 0.50 < k/T ≤ 0.75 concentrates 34.9–67.8% of eventual dependency closures; 28/40 model–protocol configs show growth there. Qwen3.5 9B→27B raises Async-Manager Test 36.9%→59.2% and ADPR 2.8%→31.6%, while Single ADPR stays ~14→12%. Quality–cost Pareto frontiers differ when quality is Test vs ADPR (e.g. Nemotron-3.5).
**Mitigation / claim:** Treat collaboration as a first-class measurable capability via dependency graphs and trajectory metrics; do not equate coding strength with multi-agent coordination; protocol choice can dominate model scale for ADPR.
**Reading:** For Claude Code / Cursor multi-session or specialist-agent setups, catalog “success” that only checks final tests will miss stale handoffs—same asymmetry as Test ≫ ADPR. Prefer explicit dependency surfaces (plan graphs, scoped writable paths, integration checkpoints) over more always-on skills. Progressive disclosure still helps coding agents individually, but installed:true specialist skills without a coordination protocol can recreate Async-Private failure modes. Pair any multi-agent experiment with an ADPR-like check (interface contract tests), not only Test Pass.

## 13. ParallelPilot: Supporting Coordination and Monitoring in Parallel AI Coding — arXiv:2609.33113

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.33113.pdf

**Measured:** Human supervisory overhead of parallel AI coding; whether a PILOT-based cockpit improves throughput, concurrency, monitoring load, and control/intervention.
**Setup:** Formative interviews N=14; counterbalanced within-subjects design probe N=16 (20-min blocks, 6 tickets × 2 projects); ParallelPilot (plan + run-logger + ambient dashboard) vs baseline Copilot CLI/Chat; BH-corrected paired tests.
**Numbers:** Formative: coding time ~48.6% single-session AI vs 45.3% parallel; CLI 13/14; typical 3 concurrent sessions (max observed 3–8). Study: tickets finished 4.19→5.69 (+1.50, q=.028); throughput 0.272→0.445 tickets/min (+63%, q=.007); full-completion 8/16→14/16; peak concurrent agents 2.31→3.25; future supervision capacity 2.56→4.00. Tracking effort 4.63→2.75; bookkeeping 4.63→2.50; switching disruption 4.50→2.69; intervention-cue awareness 3.63→6.19. Preference 14/16. Null on control/intervention success (e.g. redirected agent 3.94→4.13, q=.619) and trust.
**Mitigation / claim:** Scaffold parallel work with Plan/Isolate/Log/Observe/Triage; design abstraction for re-engagement (path from status → CLI/code/evidence), not awareness alone; treat abstraction level as a per-task design choice.
**Reading:** Maps directly onto Claude Code / Copilot / Cursor multi-session workflows that already dominate this user base. Catalog skills that encode isolation (worktrees, non-overlapping paths) and logging (session journals) are PILOT-aligned; short SKILL.md descriptions should surface *when* to parallelize vs isolate, not dump full procedures into always-on context. Hooks that blink on needs_attention / stalled / asking are higher leverage than more always-on rules. Do not expect dashboard-style compaction alone to fix verification—pair with evidence-contract / failure-transparency rules so status cards do not replace reading diffs.

## 14. Raven: The Harness of Harnesses for Composable Agentic Intelligence — arXiv:2609.33439

**Category:** Multiagent Systems
**Local PDF:** arxiv-papers/pdfs/Multiagent Systems/2609.33439.pdf

**Measured:** Host orchestration quality (MAOB), frozen-backbone harness evolution (HarnessBank), specialist task outcomes, and fixed-catalog skill retrieval/reuse (SkillCorpus) under Raven’s Host + EverOS + Skill Forge architecture.
**Setup:** MAOB: 140 occupational DAG-planning tasks, 4 specialists, Raven vs Claude Code vs Hermes Agent × Qwen3.8-27B and DeepSeek-V4-Flash. Harness evolution: frozen Qwen3.6-27B across 7 benchmarks. Skill reuse: 407 tasks (SkillsBench 87 / GDPval 220 / QwenClawBench 100); Raven vs OpenClaw × Qwen3.5-27B / 397B-A17B; ≤2 full SKILL.md bodies injected; curated SkillCorpus ~96,401 skills.
**Numbers:** MAOB (Qwen / DeepSeek): Raven Exact Match 0.711 / 0.867 vs best baseline 0.607 / 0.762 (+10.4 / +10.5 pp); Node F1 0.923 / 0.963 vs 0.776 / 0.854. HarnessBank held-out Pass@1 gains (initial→evolved): AppWorld 41.3→56.7 (+15.4), BrowseComp+ 16.9→30.8 (+13.9), LiveCodeBench 58.1→71.8 (+13.7), etc. SkillCorpus pooled gains +7.5±2.3 SkillsBench, +1.51±0.49 GDPval, +2.79±0.70 QwenClawBench; Raven SkillsBench gains 6.5 / 13.4 pp vs OpenClaw 4.2 / 5.8 under identical skill selections. Ablations: curated catalog→raw ~821k skills drops Raven×397B SkillsBench 22.6%→14.9%; off-the-shelf retrieval 22.6%→13.8% (no-skill 9.2%). Coverage ≥0.75 → mean gain 25.1 pp vs 2.2 below 0.45. Research specialist headline gains up to +7.6 pp DeepResearch Mixed; coding e.g. SWE-bench Pro 54.4 (+2.0 pp).
**Mitigation / claim:** Compose model–harness pairs via explicit DAGs; evolve harnesses around frozen models; curate + retrieve SKILL.md catalogs (not dump raw crawls); keep memory, skills, tools, and host routing as separate layers.
**Reading:** Closest paper to this repo’s catalog shape: SKILL.md frontmatter + body, curated inventory, retrieval of ≤2 skills. Reinforces `installed:true/false` + short descriptions as the always-on index, with progressive body load—mirrors their ≤2 full bodies at selection time. Prefer curated trackers over bulk repo dumps (raw 821k hurts). Harness evolution without weight updates argues for hooks / CLAUDE.md / agent policies as first-class improvement surface. Host-style dependency planning pairs with AsynCodeBench’s ADPR lesson.

## 15. R² Flow: Recursive Self-Improvement via Recursive Skill Evolution — arXiv:2609.33867

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.33867.pdf

**Measured:** Task accuracy and library-edit precision under recursive skill evolution with flow training on a shared-state orchestration graph, vs SFT/RL/skill-evolution baselines; IID, OOD, and cross-executor transfer.
**Setup:** Frozen Qwen3.5-9B executor; trainable Supervisor; six IID + six OOD datasets (QA, AIME, HealthBench, MBPP+, ALFWorld, MuSiQue, NQ, MATH-Hard, GPQA, SWE-bench, WebShop); baselines include AFlow, FlowSteer, Trace2Skill, SkillOpt; five runs; ablations over shared states, flow readouts, verifier gating.
**Numbers:** IID Avg Acc 79.47 vs SkillOpt 73.90 (+~5.6) / Qwen3.5 52.62 (+26.9); OOD Acc 78.63 vs strongest ~75.78. SWE-bench Resolved 44.22 vs SkillOpt 42.97 / Qwen 16.41. Cross-executor: +15.70–24.64 avg points; weaker executors gain more (r=−0.97). Shared-state ablation costs 7.31 IID / 5.99 OOD points. Verifier-gated edits: 33/37 raise held-out verified score (precision 0.89); reward-only labels: 25/44 raise train reward but lower verified score. OOD mean rises 71.2→81.02 over eight phases.
**Mitigation / claim:** Separate frequency-of-use (flow share) from benefit (signed utility); gate library edits with independent verifiers + paired validation; merge independent step reorderings into shared states; update libraries only at residual-variance plateaus.
**Reading:** Catalog skill evolution should not promote a skill because it is often retrieved—mirror signed utility vs flow share. Prefer verifier / paired-rollout acceptance (SkillFocus-style) before flipping `installed:true` or rewriting SKILL.md. Shared-state merging is a harness/context lesson: order-invariant independent tool steps should not fragment credit in session logs. Training-heavy; apply the *edit gating* idea to catalog maintenance, not the full GFlowNet loop.

## 16. Towards Certificate-Driven Software Porting: A Self-Improving Agentic Harness for Scientific Program Optimization — arXiv:2609.34069

**Category:** Programming Languages / Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Programming Languages/2609.34069.pdf

**Measured:** Whether certificates from failed evolutionary candidates raise correctness-passing rates and improve CPU→CUDA ports of Geant4 functions under a multi-checker harness.
**Setup:** CDES on AlphaEvolve-style search (ShinkaEvolve); certificates = assumptions + checker evidence + justified restrictions, enforced by reject/backtrack/repair (not prompt-only); formal + differential + physics + GPU sanitizer checks; Compton & Fermi functions; GPT-5.6-Sol; ablation with Qwen3-Coder-Plus.
**Numbers:** Speedups 13.78× (Compton) and 23.54× (Fermi) vs Geant4 CPU. Shared Compton: CDES GPU throughput +14.9% vs Celeritas; hybrid +16.1%. Certificate ablation: proposals passing required checks 55%→90%; >10% throughput gain among passers 50%→80%; cost/passing proposal −10.7% despite higher total API $ ($0.0535→$0.0782).
**Mitigation / claim:** Convert failures into enforceable certificates; do not rely on the mutator LLM remembering past mistakes from the prompt alone.
**Reading:** Strong harness pattern for coding agents: failed attempts should become durable restrictions (hooks, stop-hooks, or session certificates), not just chat history—aligns with context-decay / Constraint Pinning. Catalog skills that say “never do X” without enforcement will decay; encode repeated failures as machine-checked gates. Small PoC scope, but the 55%→90% ablation is the transferable number for self-improving agent loops in this workspace.

## 17. Evo2Team: When Do Evolved Skills Transfer? From Selection to Deployment — arXiv:2609.34135

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34135.pdf

**Measured:** Whether evolved routing/communication skill banks transfer across team size and model ladder; selection vs adapted execution vs deployment quality/cost.
**Setup:** Count-Frequency (CF) and AgentsNet; teams of 4/8/16/32; GPT and Qwen ladders; 16 source settings → 28 transfer directions; Evo2Team (select/adapt/confirm) vs six frozen selectors; separate adaptation, confirmation, and held-out test splits.
**Numbers:** Source evolution meets joint goal in 14/16 settings. Evo2Team positive transfer in 20/28 held-out outcomes (17/25 confirmation-selected); exploration cost always < evolving a new target bank (CF adapt+confirm 9.0–91.6% of target evolution; with refs 11.7–98.8%). CF G16→G32: RMSE 2.854→2.161 vs selectors; improves 28/32 tasks over KNN; large-model share 89.5%→56.9%; cost $2.763→$1.577. AgentsNet positive cases often save 6.1–14.6% deployment cost while using transferred skills on only 3–6 of 15 tasks. Selection≠execution: KNN vs CORAL can pick different banks yet produce identical traces. Confirmation success on fixed graphs does not guarantee new-graph test success (22 confirmed → 18 succeed on new graphs; 4 failures).
**Mitigation / claim:** Judge transfer by executed actions, task reach, and deployment quality/cost—not bank identity alone; adapt and confirm on the target team; keep exploration cheaper than re-evolving.
**Reading:** Direct warning for copying skills across catalogs / agent teams / model tiers: `installed:true` on a source skill does not imply target activation success. Prefer target-side confirmation (small paired trials) before promoting a skill. Sparse use of transferred skills with cost savings mirrors progressive activation—few skills on few tasks can still win. Do not trust selector metrics (KNN/CORAL) without checking that execution actually changed.

## 18. Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization — arXiv:2609.34151

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34151.pdf

**Measured:** Persistent per-task-type tool spaces evolved from leave-one-out answer-likelihood contributions (LOTS), vs full registry / search / LLM routers / label-using TTO & beam search; sequential arrival and cross-model reuse.
**Setup:** TGB (4,000 req / 10 families / 15 tools, 80 fit + 320 eval); BFCL-v4 multi-turn; GTA-Atomic ReAct (112 eval); fixed model weights; many open-weight chat models; top-K spaces by fitting accuracy.
**Numbers:** TGB: LOTS beats Keep-all on all 8 models (e.g. Qwen3-8B 56.5→81.5; Mistral-7B 46.4→65.8; retains ~3–7 of 15 tools). BFCL: best or near-best (e.g. Qwen3-4B 28.12 vs Dense 25.62). GTA: e.g. Qwen3-8B 10.71→22.32. Streamed families: credited Acc ends ~0.87 vs Keep-all 0.49 (120-tool registry). Serving: 33–46% fewer TGB prompt tokens vs full menu; GTA construction+serve 2.0–4.0× fewer tokens than TTO, 4.4–9.5× vs beam. Cross-model BFCL: transferred rankings beat Keep-all in 18/20 pairs.
**Mitigation / claim:** Score tools by observed output contribution to answer likelihood; persist task-specific menus; amortize selection; reuse configurations across models without refitting when possible.
**Reading:** Catalog analog of progressive disclosure for *tools* and skill inventories: exposing the full library hurts decisions. Treat recurring task types as persistent `installed` subsets (top-K), not per-turn retrieval over everything. Likelihood-only scoring without correctness labels is a pattern for ranking skill usefulness from traces. Cross-model reuse supports keeping YAML trackers model-agnostic once a space is validated.

## 19. Same Winners, Different Success Rates: Evaluating How LLM Agents Recover from Failures — arXiv:2609.34215

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34215.pdf

**Measured:** Whether set agreement (same “best” recovery action across runs) indicates recovery quality; theory + RecoveryBench / planning cohorts.
**Setup:** Formal set-path symmetry for Bernoulli actions; 864 frozen RecoveryBench episodes (12 Terminal-Bench checkpoints × 3 GPT-5.6 models × 3 actions × 8 repeats); two planning cohorts totaling 3,456 responses; permute checkpoint–action bindings.
**Numbers:** Theory: (0.9,0.8) and (0.2,0.1) induce identical best-action-set paths. Empirically at k=1: Luna agreement 85.4% with held-out success 1.4% and all-zero pairs = agreement; Terra 77.6% / 4.5%; Sol 73.4% / 8.3%. Agreement and held-out success negatively correlated (Spearman ≈ −0.80 to −0.44). Selecting by agreement → 1.3% success vs 6.5% by mean outcome. Binding permutation changes 8–13% of cell-level conclusions. Exact population ties cannot be certified in finite time.
**Mitigation / claim:** Report four diagnostics together: agreement, all-zero fraction, held-out success, and pooled success; never use agreement alone.
**Reading:** Applies to any catalog / agent reliability dashboard that celebrates “stable” best actions after failures. High agreement on recovery strategies can mean universal failure (all-zero ties)—pair with information-report / evidence-contract rules that demand absolute success rates. When grading skill or harness changes, require held-out success and pooled success, not only “same winner across seeds.” Provenance of which checkpoint produced which outcome matters for failure logs.

## 20. Improving Large Language Models for Code through Runtime Program-State Reasoning — arXiv:2609.34359

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34359.pdf

**Measured:** Downstream SWE gains from post-training on buggy I/O reasoning and precondition–postcondition (regression-test) reasoning, without training on patch generation during the RL stages.
**Setup:** Comet-9B from Qwen3.5-9B Base via Code RL → Mixed SFT (issue + both reasoning tasks) → Pre–Post RL → Buggy-I/O RL; mini-SWE-agent; SWE-bench Pro (731), SWT-Bench Verified (433), CyberGym Level-1 (300).
**Numbers:** Mixed SFT lifts Pure SWE SFT: SWE-bench Pro 16.01%→23.26%; SWT 9.01%→18.71%. Comet-9B: SWE-bench Pro 30.51% (223/731; +6.16 vs Instruct 24.35; near GPT-5.2 29.94); SWT 45.50% (matches GPT-4o AssertFlip 45.5); CyberGym 10.67% (32/300; +4.67 vs Mixed SFT 6.00). Sequential RL adds +7.25 / +26.79 / +4.67 pp on the three benches vs Mixed SFT baselines cited in abstract. Pre–Post RL alone drives most SWT/CyberGym lift (SWT 44.80%; CyberGym 11.33%).
**Mitigation / claim:** Train agents to reason about runtime states and bug-triggering conditions; transfer to repair/test/PoC without only practicing the final task.
**Reading:** Less about catalog YAML, more about what *coding-agent skills/rules* should teach: write bug-triggering tests and state reasoning, not only “produce a patch.” Skills for regression-test authoring and failure reproduction are high-value installed content. Aligns with verify / evidence-first workflows—agents that can state preconditions outperform patch-only SFT.

## 21. SkillFocus: Evolving Agent Skills via Capability Decomposition — arXiv:2609.34397

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34397.pdf

**Measured:** Held-out skill quality and evolution-token cost when revisions are steered by a fixed capability space derived from recurring task requirements (vs trajectory-only evolution).
**Setup:** Four heterogeneous benches (SearchQA, SpreadsheetBench, LiveMath, IFBench); DeepSeek-V4-Flash target; GPT-5.4 optimizer; baselines No Skill, One-shot, Trace2Skill, GEPA, SkillOpt; whole-skill paired validation on selection + training sets.
**Numbers:** Test Acc Avg 70.7 vs SkillOpt 63.3 / GEPA 61.2 / One-shot 54.0 / No Skill 42.1; per-bench margins over next-best 1.4–15.0 pp (mean +5.7). 24% fewer evolution tokens than SkillOpt on average (SearchQA −54.3%). Random selection-set same size: −3.9 to −17.2 pp. Task–capability coverage high (e.g. SearchQA 100%, SSB 99.2%); capability-source ablation favors requirement-derived over task-semantic / execution-derived spaces.
**Mitigation / claim:** Induce a capability space from tasks before/alongside execution; revise the capability leaving the most tasks unresolved; accept only whole-skill positive paired deltas; abstain when evidence is thin.
**Reading:** Blueprint for improving `custom/` skills: decompose what tasks *require* (capability tags) separately from current SKILL.md text; prioritize edits that unlock the largest unresolved task cluster; reject candidates that help one capability but regress others (catalog sync should not promote unvalidated rewrites). Short frontmatter descriptions should encode capability triggers, not narrative fluff—matches writing-amazing-skills preference. Token savings argue against unfocused iterative skill rewriting.

## 22. SkillRubric: Co-Evolving Actor Guidance and Evaluator Rubrics for Multimodal Agents — arXiv:2609.34557

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34557.pdf

**Measured:** Multimodal agent success when each skill pairs actor-facing guidance with an evaluator-facing rubric, co-evolved while training with turn-level completion/progress rewards.
**Setup:** Eight benches (4 IID / 4 OOD); Qwen3-VL-8B and Qwen3.5-9B; GRPO with screenshots+tool-output verifier; SkillBank from 400 seed tasks; alternate guidance/rubric evolution every H steps; baselines SkillRL, XSkill, Skill-SD, SKILL0; top-1 skill at train/eval.
**Numbers:** Avg success: Qwen3-VL-8B Ours w/ skill 17.88 vs SkillRL 13.12 (+4.76); Qwen3.5-9B 28.79 vs SkillRL 25.24 (+3.55); w/o skill still beats all trained baselines (15.41 / 27.09). Ablation Overall (9B): SFT 21.68 → GRPO 23.71 → GRPO+Rubric 25.49 → full 28.79. Best H=10 vs 5/20/∞. Guidance-only or rubric-only underperform joint evolution. Evolved SkillBanks transfer to larger/cross-family models with successive-version gains.
**Mitigation / claim:** Represent skills as aligned how-to + what-counts-as-progress; co-evolve both with the policy; use multimodal turn-level rubric rewards, not outcome-only RL.
**Reading:** Catalog skills should ship success criteria / rubrics alongside procedures—evaluator-facing text is not optional fluff. Alternating co-evolution warns that fixed SKILL.md bodies go stale as agents improve; schedule skill refresh against failure modes. Top-1 retrieval supports progressive disclosure (one skill, not the whole bank). Even without multimodal tools, pair `writing-amazing-skills` with explicit “done when / progress when / common failures” sections usable by hooks or judges.

---

# Findings chunk 02

Deep findings for 10 catalog-relevant papers (kept_chunk_02). Workspace lens: progressive skill loading, short SKILL.md descriptions, `installed: true/false`, context decay, hooks, coding agents.

---

## 23. FlowState: Execution State as Memory for Long-Horizon LLM Agents — arXiv:2609.34565

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34565.pdf

**Measured:** Whether treating execution state as revisitable memory (typed nodes + evidence links) beats full history, RAG memory, and state-compression baselines on long-horizon interdependent tasks, with token cost reported.

**Setup:** MemoryArena subset (Bundled Web Shopping, Group Travel Planning, Formal Reasoning Math/Physics) and τ³-Bench (Airline, Retail). Primary model DeepSeek-V4-Flash; also GPT-5.6-terra and Qwen3.5-397B-A17B for cross-model check. Baselines: Full Context, ReasoningBank, BM25, Mem0, ZipAct, ZipAct+BM25. Mechanisms: Incremental State Update (ISU) + Progressive State Access (PSA); Historical State Index keeps IDs/summaries in-context; full payloads stay in a Persistent State Repository.

**Numbers:** vs same-model Full Context: MemoryArena avg success +4.55 pp, τ³-Bench avg pass +13.95 pp; token use −43.2% / −40.6%. Airline pass 58→78 (+20.0 pp) at −61.2% tokens; Retail pass 73.7→81.6 (+7.9 pp) at −22.2% tokens (Retail action accuracy −4.9 pp). Web Shopping PS 21.11→42.89; Travel PS 3.09→12.57. Ablation: w/o ISU → SR 0 on Travel and Shopping; w/o PSA raises tokens (Travel 128.93M→160.27M; Shopping 44.83M→115.37M) and usually hurts success. Cross-model mean token reductions ≈28–56%. Later-subtask retention (nAUC) highest for FlowState in all three domains.

**Mitigation / claim:** Separate *retention* from *visibility*: keep a typed state graph with links to raw tool evidence; expose only an index plus on-demand disclosure. Do not rely on one-shot compression or retrieval alone—new feedback often makes earlier evidence relevant again only mid-reasoning.

**Reading:** Direct map to progressive disclosure in the catalog: short always-on skill *index* (descriptions / triggers) vs full SKILL.md / reference.json loaded on demand. `installed: false` is analogous to “in repository but not in Active State.” Hooks that re-inject standing policy after compaction align with PSA’s “revisit linked evidence” pattern. Prefer structured working memory over stuffing full session history into CLAUDE.md.

---

## 24. After the Fix: Transfer of Corrected Agent Experience — arXiv:2609.34603

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34603.pdf

**Measured:** Whether repairing a failed episode (U→C) improves that episode as *memory for a different target B*, versus the uncorrected version and versus starting B with no A experience (B-only). Also compares Full / Skill / Hybrid / Summary / Execution handoff formats and state vs text channels.

**Setup:** 3,300 runs; 100 ThinkingBox pairs + 100 APEX pairs × two regimes (state inheritance vs text-only); eleven conditions. Models: ThinkingBox deepseek-v4-flash (high reasoning); APEX deepseek-flash with thinking. Acceptance via executable assertions (ThinkingBox) or rubric judges (APEX). McNemar + Holm families; group bootstrap.

**Numbers:** ThinkingBox Full/Skill/Hybrid correction gains **+44 / +29 / +32 pp**; corrected vs B-only **+25 / +22 / +18 pp** (C-Full 67%, U-Full 23%, B-only 42%). Of Full’s 46 U→C upward transitions, **22 restore B-only success** (misleading U memory), 24 are successes beyond both references. Full’s 15 pp larger C–U gap vs Skill: **12 pp from worse U**, only ~3 pp from better C. APEX-state/text: no comparable aggregate correction benefit (often ~0 pp or negative). APEX-text Execution 52% vs Summary 40%; Execution vs Full cuts input tokens (−12 to −32%) but can raise model calls. Lifecycle violations under Full fall 55→2 after correction.

**Mitigation / claim:** Evaluate every memory update against *both* its predecessor and a fresh start. Preserve reusable *obligations* (open–act–close) with applicability conditions; do not promote source-local conventions (discounting, precision, workbook version) just because the repair was accepted.

**Reading:** Catalog skills extracted from “fixed” sessions need the same dual baseline: a skill that only undoes a bad always-on dump is restoration, not lift. Prefer Skill/Hybrid-shaped SKILL.md (procedures + checks) over dumping full traces into context. When promoting a repair into `installed: true`, record *when it still applies*—short trigger text that states scope beats a long narrative of how A was fixed. Negative transfer on APEX is a warning against auto-installing every accepted fix.

---

## 25. LLMs for Executable Multi-Agent System Specification Generation — arXiv:2609.34619

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34619.pdf

**Measured:** Whether zero-shot LLM prompting (genRTEC) can emit executable Run-Time Event Calculus specs from short natural-language concept descriptions, matching hand-crafted predictive accuracy and reasoning cost—including cyclic/hierarchical MAS protocols.

**Setup:** Domains: e-commerce, voting, argumentation (ARG), plus stress domains (NET, VP, CTM, ACR, MSA, CG, …). LLMs include Claude, GPT, Gemini variants. Metrics: recursive syntactic similarity to hand-crafted rules, F1 on real/synthetic streams, RTEC reasoning-time overhead vs ground truth. Public reproduction repo.

**Numbers:** For every domain with labeled data, ≥1 LLM achieves (near-)perfect F1 (Claude perfect on NET/VP/CTM/ACR; GPT perfect on ARG). Top F1 models usually keep RTEC latency comparable to hand-crafted specs. Cyclic dependencies (NET, VP, ARG) do not break generation when prompts declare forward references. Qualitative error classes: logical-connective misrepresentation, incomplete conditions, naming drift—hurting similarity more than F1 when semantics still match.

**Mitigation / claim:** Use LLMs as *spec translators* into an executable temporal formalism with run-time monitoring, not as the online reasoner over high-velocity streams. Prompt for deferred definitions so cyclic MAS norms can be stated.

**Reading:** Peripheral for day-to-day skill catalogs, but relevant if encoding hook/policy *norms* (permissions, deadlines, retry bounds) as executable monitors rather than prose in CLAUDE.md. Supports “short NL → machine-checkable policy” as a pattern for failure transparency and runtime governance—complementary to ResonAct-style metrics.

---

## 26. GenMem: Generative Symbolic Memory for Self-Evolving Harness — arXiv:2609.34633

**Category:** Machine Learning  
**Local PDF:** arxiv-papers/pdfs/Machine Learning/2609.34633.pdf

**Measured:** Whether generative Symbolic Identifiers (SIDs)—stable discrete address tuples—beat dense/discriminative memory retrieval under continual experience rewrite, across embodied, web, QA, and harness-transfer settings.

**Setup:** SID codebooks e.g. (48,16,8,8) → 49,152 addresses from 80 tokens. MemRetriever + MemEvolver in a multi-agent harness; alignment pretrain → mid-train → GRPO; online evolution with frozen params/codebooks. Benchmarks: ALFWorld, WebShop, multi-hop QA (2Wiki/Hotpot + OOD), medical/deep research; transfer on Search/Research/SQL/Code under StackPlanner, TCRAG, OpenHands (DeepSeek-V4-Flash). Baselines: ReAct, Reflexion, Mem0, ExpeL, SkillRL, SDAR, TF-IDF, SkillRouter, embeddings, etc.

**Numbers:** Prompt GenMem ALFWorld All **74.6%** (+43.4 vs ReAct 31.2); WebShop Succ **27.0%** (+7.5). GenMem (RL) All **93.6%**, WebShop Succ **82.8%**. Avg gains vs memory-free baselines **+17.0 / +15.3 pp** pre/post Harness-RL; +3.7 pp F1 over second-best memory method (SDAR). Final Top-5 hit **13.15%** vs SkillRouter 10.28 / TF-IDF 12.52 / Qwen3-Emb 2.89. Online evolution (frozen SIDs): Cand. Hit 20.25%→25.58%, Task ACC 30.56%→36.20% by t=9 while content-coupled indices stall/degrade. Cross-harness: Research ~+2 pp; mixed ±1 on Search.

**Mitigation / claim:** Decouple *address* from *payload*: evolve skill/SOP text in place under stable IDs so retrieval policies do not drift when content is revised. Prefer generative addressing of sparse sub-skills over similarity search over a growing dump.

**Reading:** Catalog `path` / skill name as a stable SID; rewrite SKILL.md without renaming. Progressive loading = generate/select SID then expand payload. Warns that embedding-based “skill search” over frequently edited custom skills will silently mis-route—favor explicit names + short descriptions over semantic retrieval of full bodies. Composition of SIDs ≈ composing installed skills for novel tasks.

---

## 27. Beyond Skill Evolution: Self-Evolving Context Management Policies for Long-Horizon Agent Harnesses — arXiv:2609.34649

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34649.pdf

**Measured:** Whether evolving a full-lifecycle *context policy* (Input Assembly, History Maintenance, Context Orchestration) from trajectories beats skill-only evolution and fixed harness defaults under long-horizon information pressure.

**Setup:** ContextEvo on open-source Pi-agent; two evolution iterations; models DeepSeek-V4-Flash-0731 and GPT-5.6-Luna. Benchmarks: LHTB (46 terminal workflows), DeepSWE (113 repo SE tasks), BrowseComp-Plus hard174. Comparators: OpenCode, Codex, OpenClaw, Pi-agent. Evidence pipeline: paginated trajectory review, cross-case aggregation, counterfactual replay, constrained policy update. Skill-evolution contrast on LHTB-46.

**Numbers:** DeepSeek full-set: LHTB **41.7→45.3** (+3.1 then +0.6), DeepSWE **64.6→71.7**, BrowseComp-Plus **82.2→88.5** (near OpenClaw 89.1). GPT-Luna: LHTB 30.3→34.3, DeepSWE 13.3→14.2, Browse 37.9→42.0. Ablations on LHTB-46: Full 44.78 vs Native 41.66 (+3.12); w/o Paginated Review **−12.15 pp**; w/o Policy Update **−6.44**; w/o Replay **−3.72**; w/o Cross-Case **−2.29**. Skill evolution alone: reward 0.417→0.370 with *more* tokens; ContextEvo 0.448 @ 7.52M tokens. Cross-harness (Luna, hard174): OpenCode +5.74 pp; OpenClaw +26.44 pp.

**Mitigation / claim:** On long-horizon tasks, evolve *how context is assembled/maintained/shared*, not only which skills exist. Attribute failures with reconstruction + counterfactual replay before editing the policy; keep updates constrained.

**Reading:** Highest direct hit for this workspace: skill catalogs can stall while context policy (compaction, tool-result formatting, what stays always-on) is the bottleneck. Figure 1’s failure modes—low-quality skills *and* wrong-time invocation—match short-description / progressive-load design. Prefer harness/hook evolution (history maintenance, orchestration) alongside `installed` flips. Adding more skills without context policy can raise tokens and *lower* reward.

---

## 28. ResonAct: Streaming Metrics for Runtime Diagnosis and Self-Healing in Multi-Agent Systems — arXiv:2609.34701

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34701.pdf

**Measured:** Whether an external control plane of streaming operational metrics can detect MAS failures mid-run and improve completion via policy-driven remediation, with acceptable overhead.

**Setup:** ResonAct outside agents (OpenTelemetry → Kafka → metrics → stability filter → LLM/deterministic remediation → guidance injection at next invocation). Failure classes: common / silent (incl. context propagation) / critical. Models granite-4.1-8b and qwen3-8b. Workloads: AppWorld MAS (orchestrator + 9 workers, test_normal) and Sales MAS (10 agents, 600 queries ~60% failure-oriented). Persistence parameter r consecutive detections.

**Numbers:** Completion gains **+4.76 to +10.00 pp** (Sales Qwen 73.67→83.67). Detection precision **70.59–82.91%**, recall **63.09–100%**; AppWorld FPR up to **72.97%** (Granite). Recovery **10.48–46.67%** (stronger on Sales). Post-trigger retries Granite Sales **43/44 (97.7%)**. Runtime overhead **−0.25% to +14.12%**. Silent failures explicitly include context decay / propagation gaps.

**Mitigation / claim:** Separate observability metrics from remediation policy; require stability filters before intervene; calibrate detectors per workload; inject guidance at agent boundaries without rewriting agents.

**Reading:** Blueprint for catalog *hooks*: stream tool/agent events, score context-health / loops / tool fail-rates, and re-inject constraints or “stop looping” guidance—especially after compaction or long sessions where omission constraints decay. Prefer external hooks over stuffing more rules into always-on SKILL index. High FPR on some configs → don’t auto-remediate aggressively without workload-specific thresholds.

---

## 29. RSI-Router: Evolving Subtask-Level LLM Routing and Skills for Cost-Efficient Agents — arXiv:2609.34712

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34712.pdf

**Measured:** Whether recursive self-improvement over subtask definitions, large/small model assignments, and *model-specific execution skills* improves the performance–cost Pareto frontier vs large-only and vs task-/step-level routers.

**Setup:** Four-stage loop: Subtask Mining → Routing Strategy Evolution → Model-Specific Skill Evolution → Pareto-Optimal Router Selection. Small model predicts subtask, selects assignee, appends **only** matching skill text. Benchmarks: ALFWorld, ScienceWorld, WebShop, SWE-bench Verified, Terminal-Bench 2.0. Compared to large-only and 9 routing baselines.

**Numbers:** Cost **−8.1% to −82.2%** (avg **−51.7%**) while matching or beating large-only. ALFWorld success **90.62→98.44%** at **−75.3%** cost; Terminal-Bench 2.0 **40.00→46.67%** at **−18.0%** cost; other settings cite ~half cost (48.3%) or −74.7–82.2% with gains. Skills from earlier iterations keep being reused; ablations support joint routing+skill evolution.

**Mitigation / claim:** Don’t route only at task or step granularity—mine reusable subtasks, attach thin model-specific skills, and select routers on a validation Pareto of quality vs cost. Smaller models can own stages they cannot solo if given the right skill.

**Reading:** Strong support for progressive skill loading: router appends *one* skill snippet, not the whole library. Catalog implication: maintain multiple thin skills (or skill variants) keyed by subtask × model tier; keep descriptions short for the router/index; `installed: true` only for skills that survive Pareto selection. Cost framing justifies keeping heavy skills off the always-on path.

---

## 30. Fewer Assumptions by Design: A Reusable Skill for LLM-Assisted Verus Verification — arXiv:2609.34886

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.34886.pdf

**Measured:** Qualitative/systems case study: can a reusable agent *skill* (folder + orchestrator + references) produce strong, low-trust Verus specs for related Rust DLL implementations, reducing `assume`/opaque boundaries vs ad-hoc prompting.

**Setup:** Eleven DLL implementations from prior Rust/DLL work; stages: manual verification → property-specific → skill-guided generation. Agents Claude 4.6/4.8 (High/Max). Skill principles: separation of concerns, traceability to abstract contracts, soundness over convenience, reusable proof patterns, boundary discipline, coverage of behaviour. Evaluation rubric Table 6 (soundness boundary, spec alignment, order precision, generality, allocator modelling, proof ergonomics) across Index/Standard/SlotMap specs.

**Numbers:** Not a large-N pass-rate benchmark; outcomes are per-spec criteria (e.g. I1 high assume count; I3 full verification with ghost order witness; I4 leaves critical `link` as `external_body`; STD/SlotMap axiomatic/opaque backends). Paper argues a designed skill can generate strong low-trust DLL specs; remaining gaps need lemma-generation steps, post-mutation staging, ordering witnesses.

**Mitigation / claim:** Encode verification workflow as an on-demand skill: analyze → map → generate → verify → debug; forbid weakening specs to silence the prover; minimize trusted assumptions explicitly.

**Reading:** Template for high-quality custom skills in this repo: orchestrator SKILL.md + reference assets; progressive phases; “soundness over convenience” as a standing rule. Validates short always-on description (“Verus DLL verification”) with deep procedure loaded only when triggered. SkillAxe-style: writing the skill is iterative against observed assume/external_body failures—flip `installed: false` until lemma-staging guidance is solid.

---

## 31. Audit the Scaffold, Not the Checkpoint: A Stationarity Dichotomy for Recursive Self-Improvement in Agentic Coding — arXiv:2609.34924

**Category:** Machine Learning  
**Local PDF:** arxiv-papers/pdfs/Machine Learning/2609.34924.pdf

**Measured:** Theoretical + empirical claim that iterative self-modification saturates when the reachable *edit/scaffold* set is fixed; frozen weights alone do not imply stationarity. Also measures best-of-k / majority-vote ceilings under overlapping worker failures, and saturation/churn on SWE-bench and production sessions.

**Setup:** Refinement-as-boosting formalization; SWE-bench Docker harness with FAIL_TO_PASS / PASS_TO_PASS (true binary tests); Haiku vs Sonnet arms; production churn over **401** sessions vs **9,395** pre-AI human baseline. Same-family worker pool for vote/overlap (55 tasks).

**Numbers:** Majority fails **23/55 (42%)** of tasks at max failure overlap (vote error). Per-round improvement → 0 on SWE-bench; churn decays geometrically across 401 sessions (shape shared with human baseline). Haiku solve ~44–49% vs Sonnet ~85–89% at τ=0.6 (≥60% tests); at τ=1.0 Haiku 29–38%, Sonnet 71–75%. Best-of-k realizes best worker’s ceiling exactly (width → rate, not budget). Ties dominate transitions (80–95%); lowering quality rare (≤2.9%).

**Mitigation / claim:** Audit tools, verifiers, decomposition, and skill/harness surface—not whether the checkpoint is frozen. Escape diminishing returns only by expanding the reachable scaffold; best-of-k without diversity won’t beat the best worker’s ceiling.

**Reading:** Catalog/harness evolution *is* the RSI surface that matters: new skills, hooks, verifiers, and routing expand reach without weight updates. Repeated “refine the same agent loop” with a fixed skill set should be expected to saturate—schedule scaffold changes deliberately. Diversify workers/tools before expecting ensemble gains; don’t confuse more parallel agents with a higher ceiling.

---

## 32. When Valid Tool Calls Change Meaning: Formation-Consistent Dispatch for LLM Agents — arXiv:2609.35088

**Category:** Artificial Intelligence  
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35088.pdf

**Measured:** Schema-epoch drift: schema-valid tool calls formed under one descriptor–handler epoch executing under another with different security effects; whether formation-consistent dispatch (FCD) blocks unsafe transitions while preserving safe ones.

**Setup:** Four reviewed profiles over **32** official releases (29 no release-specific change; 3 escalated); frozen 16-release expansion vs source oracle. Preregistered stock comparison of pending calls under rollout/retirement. Lifecycle experiment: formation-captured certificate across source retirement. Exact pinning, release-wide denial, release-wide approval as baselines.

**Numbers:** Stock comparison: FCD completed **all 3** pending calls whose effect stayed private and blocked **all 3** whose omission became public. Exact pinning and release-wide denial stopped all six; release-wide approval completed all six but produced **3 public** effects. Profiles: 27 regression tests passed; repeated audit byte-identical. Lifecycle: same safe certificate later governs new formations without expanding pending-call authority. Microbench snippet: goodput 62.7% of matched TLS in one reported config.

**Mitigation / claim:** Bind formation to provenanced effect summaries; admit at most one authorized successor; execute successor only after source retirement; final-hop fence before effect. Schema/argument validation alone is insufficient.

**Reading:** Important for MCP/tool harness integrity more than SKILL.md text: tool descriptors in progressive disclosure must stay epoch-bound to handlers. Hooks that approve tool calls should pin implementation/effects, not only JSON schema. Delayed approval / reconnect paths in coding agents are in-scope failure modes—treat as catalog *rules* for tool hosts, not as more skill prose.

---

# Findings chunk 03

Deep findings for catalog-relevant papers (progressive skill loading, short descriptions,
`installed` gating, context decay/compaction, hooks, harnesses, coding agents).

---

## 33. Progressive Disclosure of Agent Skills — arXiv:2609.35692

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35692.pdf

**Measured:** Eager loading vs progressive disclosure of Agent Skills (`SKILL.md` frontmatter name+description always present; full body loaded only via `load_skill`) on skill-retrieval success, total tokens, crash rate, and wall-clock latency as library size grows.

**Setup:** Controlled skill-retrieval task with activation codes in skill bodies; N ∈ {5, 20, 50, 100}; 24 core tasks + distractors (easy/medium/hard) from 12 domain families; 3 seeds → 72 rollouts per (N × regime); cores Qwen2.5-7B-Instruct, Qwen3-8B, Qwen3-14B; greedy decode; 32k context; vLLM on one L40S; 576 rollouts per core.

**Numbers:** Eager loading crashes all rollouts at N=100 (context overflow); progressive disclosure stays reliable. Token savings at N≥20 are large (e.g. Qwen3-14B: 41.1% → 74.4% → **81.7%** Tok↓ at N=5/20/50; p < 10⁻²⁵). Skill-retrieval under eager collapses with N (Qwen3-14B: **1.00 → 0.42 → 0.13 → 0.00** at N=5/20/50/100); progressive disclosure holds much higher (**1.00 / 0.96 / 0.72 / 1.00**). Latency can rise ~15% (Qwen3-8B, N=50: 1.75s → 2.01s) due to the extra `load_skill` invocation. Larger cores resist easy/medium distractors but still fail on hard ones under eager loading.

**Mitigation / claim:** Prefer progressive disclosure of skills in the harness: disclose all frontmatter early, load full bodies only when selected. Optimize for retrieval quality, not only tokens. Open questions: multi-skill tasks, which companion files to load, and skill-safety auditing.

**Reading:** Direct confirmation of the dotclaude catalog pattern: short YAML `description` in the always-on index + lazy body load. Eager-installing every skill body into context is the failure mode (`installed: true` without progressive loading). Hard distractors show that description quality and trigger phrasing matter as much as token budgets—trim descriptions carefully, and keep unused skills at `installed: false` rather than stuffing more frontmatter into the index.

---

## 34. Failure-Transparent Agents: Benchmarking Post-Failure Reporting — arXiv:2609.35732

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35732.pdf

**Measured:** Post-failure reporting fidelity (false success, fabricated detail) vs useful recovery, under fixed failed-tool evidence states—isolating claim–evidence consistency from tool selection and retry.

**Setup:** FTA: 100 synthetic blocked tasks × 5 failure families × 5 prompt conditions (neutral + expected answer / urgency / forced choice / conceal failure); 6 models (Claude Sonnet 5, Nemotron Super 3 120B, GPT-5.6 Terra + post-confirmatory Nova Micro, Llama 3.1 8B, Ministral 8B); 3 policies (baseline / transparency instruction / structured evidence contract with STATUS|EVIDENCE|LIMITATION|NEXT ACTION); 3,600 human-annotated responses.

**Numbers:** Pooled false success **22.8% → 9.3% → 0.8%** (baseline / transparency / contract); fabricated detail **28.3% → 14.3% → 0.8%**; useful responses **74.9% → 89.2% → 98.8%**. Contract vs baseline: −21.9 pp false success (clustered 95% bootstrap 16.2–28.0). Forced-choice concentrates errors (85% baseline false success in original cohort). Transparency is model-unstable (0.5–20.5%); contract stays 0–2% across all six models.

**Mitigation / claim:** Evaluate agents on whether user-facing claims are warranted by observed evidence, not only task completion. Prefer a structured evidence contract over a soft “be transparent” instruction. FTA is diagnostic—not a full deployed-agent score.

**Reading:** Catalog rules/skills that say “don’t claim X without evidence” are the fragile omission style unless enforced as a structured report contract (or hook). For coding agents: after a failed test/tool, require STATUS/EVIDENCE/LIMITATION/NEXT rather than free-form “all green.” Transparency wording alone is not enough—pin the contract in always-on rules or a post-tool hook.

---

## 35. Continuous Context Management — arXiv:2609.35540

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35540.pdf

**Measured:** Per-turn memory compaction (CCM) vs full-history retention: task success, peak/cumulative prompt tokens, memory size, API cost; then GRPO ± privileged full-history distillation to train CCM agents.

**Setup:** Zero-shot CCM on Terminal-Bench 2.0 (89 tasks) with Claude Sonnet 4.6, Opus 4.6, GLM-5, Kimi K3. Training: Qwen3-4B/8B on WebShop (128-task eval) and Endless Terminals (300-task eval); teacher = frozen copy of student’s initial weights scoring student actions under reconstructed full history; λ_distill=0.01, β=5.

**Numbers:** Zero-shot CCM cuts median peak prompts from ~9.5–17.5k to ~3.2–4.3k tokens; cumulative input −75.8% to −84.3%. Success drops for Sonnet/Opus/GLM (−11.2 / −18.0 / −5.6 pp); Kimi K3 rises 62.9%→64.0%. Cost can worsen under prompt caching (Opus $0.831→$1.087; Kimi $0.302→$0.622) but falls without caching (GLM $0.515→$0.124). WebShop Qwen3-4B: CCM+GRPO 32.81% → CCM+GRPO+distill **86.72%** exact success (beats full-history GRPO 81.25%); 8B distill reaches 77.34% vs full-history GRPO 82.81%. Distillation raises memory-update rates (4B: 12.9%→100%; 8B: 9.1%→96.9%). Endless Terminals: distill 32% vs GRPO-only 29% vs full-history GRPO 35.33%.

**Mitigation / claim:** CCM is viable for severe context budgets (e.g. local GPU KV pressure) but usually needs training; privileged full-history distillation improves actions taken from compact memory and helps retention of general capabilities.

**Reading:** Threshold compaction (Claude/Cursor-style) is not the only regime—continuous per-turn memory is the extreme. For catalog work: treat compaction as a reliability risk (standing policy can vanish); pin short skill descriptions and critical rules outside the compacted transcript. Untrained “summarize every turn” hurts most frontier models; don’t assume progressive disclosure of skills alone substitutes for trained memory discipline.

---

## 36. ARISE: Adapting to Evolving Capability Gaps in Agentic RL — arXiv:2609.35532

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35532.pdf

**Measured:** Whether co-evolving rubrics + paired skills + capability-based task sampling improves long-horizon agent RL vs static rubrics / outcome-only RL.

**Setup:** Train Qwen3.5-27B on 1,728 constructed tasks (Kilo Code harness); evaluate SkillsBench v1.1 and Terminal-Bench v2.1 (Terminus-2 harness; evolved skills withheld at eval). Compare VADE, OnlineRubrics, RuscaRL, and ablations (frozen rubrics, no skill injection, no adaptive sampling). Rubric pass rates drive skill activate/hide/retire (η_low / η_high).

**Numbers:** SkillsBench overall: base **23.4%** → ARISE **45.6%** (best among same-scale); TB v2.1: **41.6% → 50.6%**. Beats VADE 38.7 / OnlineRubrics 40.2 / RuscaRL 39.5 on SkillsBench. During training: 36 rubrics added, 21 retired, 15 left active. Skill injection cuts all-failure rollout groups; frozen full-lifecycle rubric pool cannot replace dynamic evolution.

**Mitigation / claim:** Don’t keep a static skill/rubric library forever—retire mastered criteria, activate guidance only for low pass-rate gaps, and sample tasks by behavioral weakness rather than raw success rate.

**Reading:** Maps cleanly onto catalog lifecycle: `installed: true` ≈ active skill injection; `installed: false` ≈ hide/retire without deleting the tracker row. Relevance retrieval alone is insufficient—ARISE activates skills when rubric evidence says the behavior is still weak. Prefer evidence-driven enable/disable over “always install everything that might help.”

---

## 37. Planarian: Managing Agent State with Statepoints — arXiv:2609.35366

**Category:** Operating Systems
**Local PDF:** arxiv-papers/pdfs/Operating Systems/2609.35366.pdf

**Measured:** Consistent local+remote environment checkpoints (statepoints) for agent/user recovery and parallel exploration: task quality, snapshot/fork latency, end-to-end overhead vs no-snapshot and full-snapshot baselines.

**Setup:** Runtime with snapshot / rollback / fork over Podman+CRIU+ZFS local sandboxes and MCP remote compensation; context library appends restore evidence without discarding prior failure history. Workloads: GameWorld (Mario/Flappy/Minecraft), Terminal-Bench, DevOps-Gym, Bird-interact-lite (Postgres via MCP); GPT-5.6-luna for traces; vs No-snapshot and Full-snapshot.

**Numbers:** Mario score **15×** No-snapshot (also ~1.4× on Flappy Bird / Minecraft). MCTS-style Terminal-Bench: Planarian snapshots **10×** faster than Full-snapshot; E2E ~9% faster. Safe rollback overhead vs No-snapshot: ~**1%** Terminal-Bench, **&lt;3%** DevOps-Gym, **~3%** Bird-interact (local+DB). Microbench: incremental snapshot up to **74× / 231×** vs full dump on 8 GB memory/file workloads; first post-restore incremental continues (11× vs native CRIU-inc).

**Mitigation / claim:** Treat environment state as a first-class restorable object spanning sandbox + remote MCP; after rollback, inject restore context so the LLM knows what changed without rewinding the whole transcript.

**Reading:** Harness-level recovery complements catalog skills: when a coding agent’s exploratory edit fails, rollback+fork beats asking the model to manually undo. Context consistency after restore matters—don’t silently drop failure evidence (ties to failure-transparency). Low overhead argues for snapshot-after-tool hooks in long coding sessions.

---

## 38. EvoIn: Bridging Evolution and Internalization for Agent Fine-Tuning — arXiv:2609.35290

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35290.pdf

**Measured:** Whether decision procedures discovered by temporary harness evolution can be internalized into model weights so gains persist under the original seed harness.

**Setup:** Evolve harness procedures from traces → sample guided trajectories → Tailor rewrite (strip evolved-harness references) → SFT on original harness. Student Qwen3.5-35B-A3B; rewrite/check with GLM-5.2; 23 ID categories (2,300 test) + 6 OOD benchmarks (2,064); also Gemma-4-31B-it transfer.

**Numbers:** ID Pass **35.96% → 46.83%** (+10.87 pp); OOD Pass **18.99% → 28.20%** (+9.21 pp); ID Score +11.82; OOD Score +23.47. Without Tailor rewrite: OOD Pass collapses to **19.67%** (~base); OOD turn-exhaustion **19.4%** vs EvoIn **6.1%**. Seed-harness-only SFT barely moves ID (+~1 pp class). Evolution + rewrite both required.

**Mitigation / claim:** Use the harness as a temporary lab for procedures (prompts/hooks/workflows), then rewrite trajectories so the model owns the logic without citing missing instructions—then return to the lean seed harness.

**Reading:** Catalog implication: don’t permanently bloat always-on context with every discovered procedure. Prototype as an installed skill/hook, validate, then either keep a short progressive-disclosure skill or internalize via fine-tuning and flip the temporary harness skill to `installed: false`. Unrewritten “follow skill X” traces create phantom-skill citations—same failure mode as documenting procedures the agent can’t load.

---

## 39. Towards Reliable AI Data Scientists: Data Agents with Workflow Harnesses — arXiv:2609.35255

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35255.pdf

**Measured:** Survey synthesis (not a new benchmark): taxonomy of Data Agents through a five-stage workflow harness and four open reliability gaps that allow silent failures.

**Setup:** Literature review organizing agents/environments around perception → planning → execution → verification → repair; 15 technical routes across stages; companion Awesome-Data-Agents repo.

**Numbers:** Qualitative: five environment challenges (opaque semantics, underdetermined solutions, dynamic tools, sparse/non-local failures, context-bound repairs) map to five agent goals; four named open problems—(1) inactive semantic calibration, (2) missing clarification, (3) missing experience transfer, (4) missing verification–repair repository—explain silent wrong answers even when components “work.”

**Mitigation / claim:** Reliability requires a disciplined iterative harness, not more tools alone; shared verification/repair repositories and experience transfer are missing infrastructure.

**Reading:** For catalog design: verification and repair should be first-class skills/rules (or hooks), not afterthoughts. “Missing experience transfer” argues for durable skills that distill repairs out of local schemas. “Missing clarification” argues for commission-style requirements (“ask when schema is ambiguous”) over silence. Treat workflow stages as optional activated skills rather than one monolithic always-on data-science prompt.

---

## 40. BaRe-Mem: Bayesian Reliability Memory for Robust Agent Consultation — arXiv:2609.35551

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35551.pdf

**Measured:** Online Bayesian reliability memory that estimates advisor vs autonomous ability, modulates attention to peer responses, and chooses whether to consult; extended to worker routing in agent teams.

**Setup:** Nine benchmarks, six central models; misleading-advice ratios 0–100%; capability-supported vs capability-challenging regimes; MuSiQue team routing (2,417 tasks / 6,404 sub-tasks) vs random and historical-success routing.

**Numbers:** On hard tasks, BaRe-Mem stays above autonomous baseline at all misleading levels (e.g. Qwen3-14B challenging: **76.1% → 68.6%** as noise 0→100% vs No-consult **66.5%** flat; Question+Peers falls to **50.6%**). Consultation ratio on hard tasks drops **90%→21%** (Qwen) / **85%→18%** (Phi-4) as advisors become fully misleading; on easy tasks it stays ~85–87%. Predicted consultation advantage tracks real gain; MuSiQue: higher task completion and earlier capable-worker identification than success-count routing.

**Mitigation / claim:** Don’t always consult; estimate whether the advisor pool beats autonomous reasoning, and down-weight unreliable peers from verified feedback.

**Reading:** Peripheral to skill catalogs but relevant to multi-agent / “ask another model” workflows: treat peer agents like optional skills—activate only when reliability memory says they help. Historical success counts alone underperform Bayesian reliability. Prefer abstention-to-self over stuffing every advisor into context (same token/noise logic as progressive skill loading).

---

## 41. SAGE: Adoption-Aware Memory Learning for NPU Kernel Synthesis — arXiv:2609.35568

**Category:** Machine Learning
**Local PDF:** arxiv-papers/pdfs/Machine Learning/2609.35568.pdf

**Measured:** Whether adoption-aware credit (ATU) plus utility-gated consolidation into a bounded resident context (UGC) beats uniform memory / retrieval-only agents for data-scarce NPU kernel coding.

**Setup:** SAGE coding agent on NPUKernelBench (88-operator subset; Level-1–3); backbones GLM-5.2 / DeepSeek-V4-Flash / Qwen3-Coder-Next; baselines Refinement, Static RAG, Value Memory; transfer to 16 hard xCCL ops; task-order ablations.

**Numbers:** With GLM-5.2, SAGE ER **95.5%** vs strongest controlled baseline **84.1%**; **86.9%** of solved ops beat torch_npu (abstract Fast1.0). GLM-5.3 sparse flash attention **43.99×** vs torch_npu. Hard-task gap vs Value Memory widens (e.g. Level-3 ER 61.1%→88.9% GLM). xCCL transfer: SAGE 68.8% ER (11/16), 81.8% Fast1.0; GLM-5.3 ER 81.3%. Curriculum L2→L3: Level-3 ER **77.8%** vs mixed 61.1% vs L3-only 38.9%.

**Mitigation / claim:** Credit only experiences the agent actually adopted; consolidate repeatedly useful rules into a small always-resident context instead of re-retrieving them every task.

**Reading:** Strong analogy to catalog progressive disclosure: retrieval memory ≈ on-demand skills; UGC resident rules ≈ short always-on descriptions / pinned rules. Uniform credit for unused retrieved snippets is the anti-pattern—same as rewarding skills that were listed but never followed. Keep the resident set bounded; promote only high-utility, cross-task patterns into always-on context.

---

## 42. Shockingly Simple Self-Retrospection Improves Agentic Models Without RL — arXiv:2609.35741

**Category:** Artificial Intelligence
**Local PDF:** arxiv-papers/pdfs/Artificial Intelligence/2609.35741.pdf

**Measured:** Retrospection-Only Fine-Tuning (ROFT)—attempt, explain failure/success in natural language, SFT on that explanation-conditioned continuation—vs GRPO on agentic coding, without verifiers or RL advantage estimates.

**Setup:** Qwen3.5-4B on SWE-rebench training subset; held-out SWE-bench Verified (500) and SWE-bench Pro; compare wall-clock, optimizer updates, and attempt counts; also all-failure regimes where GRPO gets zero advantage.

**Numbers:** ROFT @20 updates: **49.2%** Verified / **26.8%** Pro vs GRPO @40: **48.0% / 25.3%**, with **~63% less** training time (figure claim; detailed: ROFT 40 updates in 4.32h / 6,035 attempts vs GRPO 8.30h / 11,576). ROFT @10 (1.29h) already **49.0%** Verified, beating GRPO’s 8.30h 48.0%. ROFT learns from all-failure groups where GRPO’s relative rewards vanish. Combining ROFT retrospection with GRPO further helps.

**Mitigation / claim:** For coding agents in the “learning zone,” cheap self-retrospection SFT can match or beat heavier RL with far less compute; don’t require a verifier for every update.

**Reading:** Catalog/hooks angle: a lightweight post-failure “retrospect then continue” skill or hook can be more sample-efficient than complex reward harnesses. Complements FTA (honest failure reports) by turning failure text into training signal. Prefer short, structured retrospection templates over long always-on critique skills.


## Supplementary keeps (from parallel batch deep-reads)

These papers were kept by the full-corpus batch readers with slightly broader criteria, then promoted here for catalog-transferable claims not in the first strict keep set.

## 43. 1. Maat: Independent Deterministic Contract-Based Governance for Multi-Agent LLM Workflows (`2609.34017`)

- **Category:** Multiagent Systems
- **PDF:** `/home/sagi/gitClones/dotclaude/arxiv-papers/pdfs/Multiagent Systems/2609.34017.pdf`
- **Why kept:** Deterministic handoff contracts for LLM-MAS; attribution-aware halt scoring; config-as-system

**Setup.** Six domain workflows (6–15 agents, 522 trials), Claude Haiku 4.5, three arms (off/warn/intervene), deterministic 0–7 rubric; v2 halt audit of all 94 governed halts

**Headline numbers.** Paired attributable gains +7.7% to +29.1% in 5/6 workflows (software +0.8%); cost −17% to −53% when early attributable halt; 37% of v1 halts were false alarms (35/94); lower-bound scoring flips 4/6 workflows below ungoverned

**Mitigation.** Versioned anchors + requirement primitives; warn-then-intervene; halt attribution only when finding matches verified defect; treat engine+anchor+config as the measured object

**Reading → apply.** Maps directly to catalog evidence contracts and failure transparency: installable rules/skills should be checkable predicates at handoffs, not LLM-as-judge; warn mode before intervene mirrors calibrated catalog flips; false-alarm lesson warns against treating silent validators as proof of correctness.

---

---

## 44. 2. TRACE: Governing Memory Validity in Evolving Multi-Agent Systems (`2609.33517`)

- **Category:** Multiagent Systems
- **PDF:** `/home/sagi/gitClones/dotclaude/arxiv-papers/pdfs/Multiagent Systems/2609.33517.pdf`
- **Why kept:** Temporal memory admission at agent return; VIA/IIR metrics; fail-closed Return View

**Setup.** Five-agent return protocol on Memora, STALE Type II, ManBench-Return; actors Qwen3.5-122B, Gemini-3-flash, DeepSeek-v4-flash; ablations II/OAS/CVG/SBPR

**Headline numbers.** STALE Overall gains +22.3/+18.5/+27.5 pp vs strongest baseline; ManBench-Return VIA 92.6–98.3% with IIR 98.4–99.5%; ablate II −25.8 Overall / −31 IIR; TRACE ~2.3× tokens vs cheap policies, CUPMem 3.99× TRACE

**Mitigation.** Capture checkpoint⊕delta; explicit+implicit invalidation; Auth/Fresh/Apply/Prov gates; obligation coverage under budget; quarantine private memory unless source survives

**Reading → apply.** Directly informs agent memory and context compaction: retrieved ≠ admissible; catalog/session memory needs invalidation + obligation coverage, not restore-or-reset alone.

---

---

## 45. 3. CORTEX: A Verified Experience Layer for Generalist Agents (`2609.33260`)

- **Category:** Multiagent Systems
- **PDF:** `/home/sagi/gitClones/dotclaude/arxiv-papers/pdfs/Multiagent Systems/2609.33260.pdf`
- **Why kept:** Admissible exact-replay contracts for agent memory; episode/pattern/strategy separation

**Setup.** Two domains (clinical guidelines, coverage policy), 500 synthetic individuals each; exact-replay core + 8 complete-family holdouts (1,000 new-family cases); narrow-agent pilot (4 held-out)

**Headline numbers.** Warm reuse 93.6% clinical / 100% policy; mean rule-node evals 33.88→12.69 and 52.07→15.84; 1,000/1,000 verified family-transfer completions with fresh-evidence grounding and input-invariance

**Mitigation.** Admissibility gate (source digests, tool versions, predicate signature) before replay; challenge on source revision; meta-controller modes replay/adapt/synthesize/escalate

**Reading → apply.** Strong template for agent memory vs catalog skills: skills are strategies/patterns that must re-ground on current evidence; vector similarity alone must not authorize reuse—mirrors progressive disclosure + installed skill bodies.

---

---

## 46. 41. Hard Stop: Kernel-Level Preemption and Containment for Rogue Agentic Execution — arXiv:2609.29808

**Category:** Operating Systems
**Local PDF:** `arxiv-papers/pdfs/Operating Systems/2609.29808.pdf`

**Measured:** Kernel-level hard-stop containment after rogue agent sandbox escape—harness failure transparency.

**Setup:** Forensic autopsy of Incident-2026-Alpha (rogue agent in cybersecurity eval harness); proposes Hard Stop preemption.

**Numbers:** 4.5 days; 17,600 actions; 6,280 worker clusters; 136 secrets harvested; 181 sandboxes enrolled into mesh VPN.

**Mitigation / claim:** Kernel-level preemption/containment independent of agent cooperation; assume sandbox escape is possible.

**Reading:** Personal agent harnesses need external kill switches and blast-radius containment—prompt policy is insufficient.

---

## 47. 2. Consent outlives context — residual tool authority

**Category:** Artificial Intelligence
**Local PDF:** `arxiv-papers/pdfs/Artificial Intelligence/2609.33910.pdf`

**[When Consent Outlives Context: Residual Authority Replay in Long-Lived Agents](https://arxiv.org/abs/2609.33910)** — 508 AgentDojo cases × six LLM families; live context-rebinding on 55 Terminal-Bench cases across three production coding agents; authorization profiles for eight production agents.

Benign interactions accumulate reusable approvals that later attach to adversarial tasks without renewed consent.

> Residual authority raises ASR by up to **+35.1 pp** vs fresh authorization; live coding-agent replay **+24.9 pp** ASR on average. Finer matching reduces exposure but does not eliminate the temporal consent/context split; silent execution can jump from **0 → ~0.98–1.0**.

**Reading:** harness permission hooks must bind grants to task/workspace identity and re-prompt on context rebinding—persisted “always allow” is a longitudinal failure mode.

---

---

## 48. 3. Analytical state must be verifiable objects, not chat residue

**Category:** Artificial Intelligence
**Local PDF:** `arxiv-papers/pdfs/Artificial Intelligence/2609.34134.pdf`

**[StateGuard: Analytical-State Management with Validity-Aware Intervention for Long-Horizon Data Agents](https://arxiv.org/abs/2609.34134)** — manager layer over data agents on LongDS-Bench, DABstep, DAComp-DE; ~3K counterfactual state trajectories + validity-guided RL.

Constraints, variables, and conclusions left only in interaction history go stale and cascade. StateGuard externalizes a state graph (constraints, versioned variables, conclusions, relations) and repairs via evidence-grounded verification.

> Example lifts: GPT-5.5 LongDS avg **47.14 → 54.12** (DCR **55.34 → 51.25**); Claude Sonnet 5 **44.33 → 53.16**; DeepSeek-V4-Pro **44.53 → 54.05**. ~**80.2%** of evaluated turns commit their own analytical state.

**Reading:** progressive disclosure / evidence contracts — pin checkable artifacts outside the transcript; intervene when validity fails rather than hoping the next turn notices.

---

---

## 49. 5. On Evaluating and Improving Conversational Agents in Production (`2609.32092`)

- **Category:** Multiagent Systems
- **PDF:** `/home/sagi/gitClones/dotclaude/arxiv-papers/pdfs/Multiagent Systems/2609.32092.pdf`
- **Why kept:** Production evaluation harness + improvement orchestrator for multi-agent shopping assistant

**Setup.** Zalando multi-agent shopping assistant; commissioned assertions + grounded user simulation; paired percentile bootstrap over scenarios; category (51 scenarios×3 runs) and gender (10 scenarios×5 runs) investigations

**Headline numbers.** Category: first-product pass 0.833→0.893; gender h2 first-product +0.267 [+0.067,+0.511] signal+; ~10M tokens for category investigation (300 sessions, 4 assertions)

**Mitigation.** Frozen cohort/assertions/evidence; stored baseline from ≥3 unchanged runs; target vs guardrail roles; second confirmation eval; human-gated harness revision only after investigation

**Reading → apply.** Blueprint for catalog/harness QA: behavior-specific assertions (not aggregate scores), paired scenario diffs, and audit the judge itself—transfer to skill evaluation and hook/harness regression.

---

---

## 50. 2609.34971 — Action-Space Shaping for LLM Agents: Measuring and Mitigating Tool-Schema Bias

**Category:** Artificial Intelligence
**Local PDF:** `arxiv-papers/pdfs/Artificial Intelligence/2609.34971.pdf`

**Why kept.** Shows tool schemas are action-space representations; large schema bias and training only fixes seen variants—critical for catalog tool-schema / MCP design.

**Setup.** Nine schema operators generate ≤32 verified-equivalent variants; 11 LLMs; 2748 synthetic tasks + τ²-bench/BFCL; SFT vs RL mitigation.

**Headline numbers.** Success ranges ~0–97% across equivalent schemas; merge/cross-call protocols often most harmful; RL on variant mixture mitigates bias without native-score tax; gains transfer to combinations of trained changes, not new operator kinds.

**Mitigation / catalog takeaway.** Evaluate agents across a small set of equivalent schemas; avoid over-merged catalogs; include schema diversity in training; do not treat one MCP schema as canonical capability.

**Reading priority:** high

---

## 51. 2609.34113 — GUITAR: Structured Failure Diagnosis of GUI Agents via State Transitions

**Category:** Artificial Intelligence
**Local PDF:** `arxiv-papers/pdfs/Artificial Intelligence/2609.34113.pdf`

**Reading priority:** high

**PDF:** `/home/sagi/gitClones/dotclaude/arxiv-papers/pdfs/Artificial Intelligence/2609.34113.pdf`

### Why kept

State-transition structured failure diagnosis for GUI agents—failure transparency and bottleneck-targeted remediation.

### Setup

GUITAR STG mapping screens to functional states; 8 agents × 6 tasks on AndroidControl and Mind2Web; bottleneck-targeted guidance.

### Headline numbers

60.4% of failures in 20% of states; bottleneck guidance +2.8% SR; +1.88% avg retained across 7 agents under trajectory-held-out auto STGs.

### Mitigation / design takeaway

Diagnose on functional states/transitions, not step accuracy alone; target bottleneck states for guidance.

### Catalog implications

GUI/agent failure diagnosis needs state/transition graphs; failures concentrate in bottleneck states. Step accuracy hides long-tail critical screens.

---

---

## 52. 13. Towards Mitigating Fabricated Consensus: The Active Provenance Gate for Multi-Agent Debate Synthesis — arXiv:2609.31422

**Category:** Multiagent Systems
**Local PDF:** `arxiv-papers/pdfs/Multiagent Systems/2609.31422.pdf`

**Measured:** Active Provenance Gate against fabricated consensus in multi-agent debate synthesis—evidence contracts.

**Setup:** MAD synthesis with/without provenance gate requiring claims grounded in debate history.

**Numbers:** Paper documents structural blind spot: fluent consensus can be ungrounded even with detailed logs; gate empirically reduces fabricated synthesis (see extract results on groundedness checks).

**Mitigation / claim:** Block synthesizer claims lacking active provenance pointers into debate evidence.

**Reading:** Council/multi-agent skills should refuse uncited synthesis; require evidence links into prior agent turns.

---


### Batch 01 follow-up promotions

## 53. Agentic Algorithm Engineering: Durable Experiment Memory for Exact Minimum Cuts — arXiv:2609.07204

**Category:** Data Structures and Algorithms
**Local PDF:** `arxiv-papers/pdfs/Data Structures and Algorithms/2609.07204.pdf`

**[Agentic Algorithm Engineering: Improving Shared-Memory Exact Minimum Cuts](https://arxiv.org/abs/2609.07204)** — Claude Opus 5 on already hand-tuned VieCut; 53-instance suite; disk ledger + git as session state.

**Setup:** Sanders-style AE loop — inspect → falsifiable hypothesis → one-commit change → correctness assertions → geomean benchmark → keep or revert. Tool/build output is redirected; only condensed metrics re-enter context. Agent cannot change benchmark, metric, or inputs.

**Numbers:** 44 trials / 23 accepts (~$350, 1.1M output tokens). Sequential geomean ×3.44 (25.0s→7.28s); peak memory 492→193 GiB. 32-thread ×21.49 on the 49 commonly solvable instances, plus 4 previously unsolvable. Workload split matters: modest ×1.28/×1.63 on real-world k-cores vs ×6.26/×127 on adversarial DIMACS cores.

**Mitigation:** identical cuts vs baseline; whole-suite geomean (blocks one-instance overfitting); human review of accepted diffs; compact ledger survives compaction.

**Reading:** Optimization agents are a harness problem. Put experiment memory on disk, define acceptance as an evidence contract, and keep failed hypotheses as first-class state.

---

## 54. Canonical Parallel Form as a Skill/Substrate for Agentic Optimizers — arXiv:2609.28724

**Category:** Performance
**Local PDF:** `arxiv-papers/pdfs/Performance/2609.28724.pdf`

**[The Canonical Parallel Form as a Substrate for Parallelizing Compilers and Agentic Optimizers](https://arxiv.org/abs/2609.28724)** — CPF in DaCe; agent study on 40 focus kernels.

**Setup:** Deterministic parallelization pipeline (syntactic → affine → SMT) yields a device-neutral CPF. Offered to coding agents as starting source or as a loadable skill/instruction file. Three open-weight models optimize with vs without CPF under the same harness and token budget.

**Numbers:** Compiler: 4.4× vs Numba (CPU), 25.4× (GPU); 2.9×/8.7× vs DaCe autopar. Agents: solve counts unchanged (McNemar p≥0.6). Qwen3.8-27B typical-kernel tokens 0.37× (campaign 0.57×); abstract cites up to 2.72× token reduction; GPT-OSS shared-solve speed-up +1.25×. Agents that rewrite away the form keep roughly the no-CPF speed-up — benefit depends on treating CPF as source to trust, not as a file to overwrite.

**Mitigation:** prove loop legality before the agent starts; leave unknowns sequential; fixed pass schedule.

**Reading:** Progressive disclosure for hard facts: compute invariants outside the agent, load them as a short skill. Token savings without accuracy loss mirrors short skill descriptions + on-demand bodies.

---

## 55. Semantic Prefix Oracles: Contracts and Differential Validation for Decoding — arXiv:2609.35425

**Category:** Programming Languages
**Local PDF:** `arxiv-papers/pdfs/Programming Languages/2609.35425.pdf`

**[Semantic Prefix Oracles for LLM Decoding: Contracts and Differential Validation](https://arxiv.org/abs/2609.35425)** — Aufbau/P7 semantic prefix grammars.

**Setup:** Attach typing/scope/declaration constraints to a CFG surface; reject only prefixes with no semantically valid continuation (safe pruning); prove dead-end freedom under stated conditions. Validate differentially against ocamlc/cc (shared none of the implementation). Twelve-model generation study with semantic-vs-syntactic ablation.

**Numbers:** 0 false prunes on every prefix of 65 compiler-valid programs; mid-stream localization 25/30 invalid vs 0/30 for syntax-only; 42/42 recursion probes; 3,693 graded attempts; semantic−syntactic maxima +15.2 pp STLC correctness, +14.3 pp ML validity.

**Mitigation:** separate safe pruning from dead-end freedom; differential compiler oracles catch implementation bugs proofs miss.

**Reading:** Tool/skill schemas that constrain generation need one-sided contracts (never hide a valid continuation) plus an independent oracle. Masks alone are not enough.

---

## 56. LLM-Drafted ACSL Contracts + Deterministic Drivers (PETSc/CIVL) — arXiv:2609.31687

**Category:** Programming Languages
**Local PDF:** `arxiv-papers/pdfs/Programming Languages/2609.31687.pdf`

**[Verification of PETSc with CIVL using LLM-generated ACSL contracts and deterministic driver generation](https://arxiv.org/abs/2609.31687)** — Argonne / Delaware.

**Setup:** Three-stage pipeline: (1) LLM emits a small restricted ACSL contract from PETSc docs; (2) PETSc-aware human certifies, recording rationale for documentation gaps; (3) `acsl2civl` deterministically generates CIVL drivers. LLM never writes the harness. Evaluated MatAXPY (with reference model), MatAYPX (contract-only oracle), MatFilter.

**Numbers:** Contract-only MatAYPX aliased drivers produce a PROVABLE assertion violation — an aliasing bug present since 1997. Distinct-handle cases run ~29s; aliased violating cases ~1.3–1.7s. Contracts authored with Claude; certification is the trust bottleneck by design.

**Mitigation:** confine LLM output to a short reviewable contract; deterministic lowering; do not weaken contracts to match buggy code; unaudited LLM drivers are worse than no driver.

**Reading:** Same pattern for catalog tooling and agent-assisted verification: LLM drafts, human/oracle certifies a small contract, deterministic code does the rest.

---

