# Classic multi-agent coordination as ancestors of LLM orchestrator/subagent setups

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Date: 2026-10-04. Markers: [P] verified in primary source (saved copy in `sources/` where noted), [S] secondary / well-known citation not re-read this run, [U] unverified.

## Question

Blackboard (Hearsay-II, BB1), Contract Net, BDI/PRS, Society of Mind, actors, and wider distributed AI (DAI): how each worked, where it ran, what failed. How each maps to today's LLM patterns (shared scratchpad, task bidding, plan/intention tracking, orchestrator-worker), and which 2023–2026 papers revisit them explicitly.

## Method

- Read the original papers where an open copy exists: Smith 1980 (CNP), Erman et al. 1980 (Hearsay-II), Hewitt et al. 1973 (actors), Georgeff & Ingrand 1989 (PRS). Saved to `sources/`.
- Pulled arXiv abstracts via the arXiv API (`sources/arxiv-abstracts.xml`) and full PDFs for the main revival papers. Grepped the PDFs for the claims quoted below.
- Modern practice anchors: Anthropic's multi-agent research post and AutoGen Core docs (both saved).
- Not fetched: BB1 (Hayes-Roth 1985), Rao & Georgeff 1995, Minsky 1986 book, DVMT. These are marked [S].
- Agent communication languages (KQML, FIPA-ACL) are out of scope here and get their own run.

## Verdict

- **Every current LLM multi-agent pattern has a 1973–1995 ancestor.** The modern difference is the medium. Agents now speak natural language instead of typed slots or performatives, and capability matching is done by an LLM reading prose, not by a hand-coded eligibility spec.
- **Orchestrator-worker (Anthropic Research, Claude Code subagents) is Contract Net with the bidding removed.** The manager decomposes and assigns directly ("directed contracts"). Smith's paper already had this shortcut [P]. The 2025 blackboard revival argues the reverse case: once the lead cannot know what each worker is good at, let workers volunteer [P].
- **The old failure modes come back unchanged.** Control and scheduling was the hard part of blackboards. Commitment and decommitment was the hard part of CNP. Under-specified task announcements are failure FM-1.1 in MAST (disobey task spec, 11.8%) and the reason Anthropic's subagents duplicated work [P].
- **The cost lesson also carries over.** Hearsay-II's general, flexible architecture lost on accuracy to HARPY's compiled network [P]. Multi-agent LLM systems use about 15× the tokens of chat and are a poor fit for tightly coupled work such as most coding [P].
- **Use the classics as design checklists, not as code to copy.** The revival papers report modest gains (blackboard LbMAS: +4–5% average; data-lake blackboard: 13–57% relative), each on the authors' own benchmarks [P].

## Comparison

| Classic | Mechanism | Deployed / tested | What failed or limited it | Modern analogue | 2023–26 revival (explicit) |
|---|---|---|---|---|---|
| Blackboard: Hearsay-II (Erman et al. 1980), BB1 (Hayes-Roth 1985) | Independent knowledge sources (KSs) read and write a shared multi-level blackboard. A scheduler picks which KS fires next ("focus of control"). | ARPA speech understanding: 1000-word vocabulary, 90% of test sentences interpreted correctly [P] | Scheduler and control complexity. HARPY's compiled network was more accurate and cheaper [P]. BB1 turned control itself into a blackboard problem [S] | Shared scratchpad, group-chat memory, an LLM "control unit" choosing the next speaker | Han & Zhang 2025 (arXiv:2507.01701) [P]; Salemi et al. 2025 (arXiv:2510.01285) [P] |
| Contract Net (Smith 1980) | Manager broadcasts a task announcement (eligibility, bid spec, expiration). Contractors bid, manager awards. Recursive: a contractor can become a manager. Directed contracts skip bidding. | Simulated distributed sensing system (DSS) [P]. Later the FIPA Contract Net IP [S] | Message overhead, which focused addressing and eligibility specs were added to curb [P]. No decommitment or price model (later work: Sandholm's TRACONET and leveled commitment) [S] | Orchestrator → subagent dispatch, tool or agent routing by capability description, "agent cards" | Lajili & Brahmi 2026 LLM-MR-CNP (arXiv:2608.12371) [P abstract]; Ye & Tan 2026 Agent Contracts (arXiv:2601.08815) [P abstract] |
| BDI / PRS (Georgeff & Ingrand 1989; Rao & Georgeff 1995) | Beliefs, goals (desires), and intentions (committed partial plans) from a plan library. Interpreter loop with meta-level reasoning to reconsider intentions. | PRS: space shuttle Reaction Control System malfunction handling [P]. OASIS air-traffic management at Sydney [S] | Hand-written plan libraries. Hard to know when to reconsider intentions (bold vs cautious agent) [S] | Plan/todo tracking, a persisted plan file, re-planning on tool failure | ChatBDI (Gatti & Mascardi, AAMAS 2025: Jason/JaCaMo + LLM, KQML bridge) [P]; BDI Ontology + LLM (arXiv:2511.17162) [P abstract] |
| Society of Mind (Minsky 1986) | Mind as many simple, mindless agents, with intelligence emerging from their organization | A theory, not a deployed system [S] | Never specified tightly enough to implement directly [S] | Role-play agent societies, debate, "mindstorms" | Zhuge et al. 2023 NLSOM (arXiv:2305.17066) [P abstract] |
| Actor model (Hewitt, Bishop, Steiger 1973) | Everything is an actor. Asynchronous message passing, no shared state. | Became the basis of Erlang/Akka-style runtimes [S] | Ordering and failure handling are left to the programmer. Supervision (Erlang/OTP) supplied the missing piece [S] | Agent runtime with async message bus | AutoGen Core: "Agents are developed by using the Actor model" [P] |
| DAI / FA/C (Lesser & Corkill; DVMT) | Nodes with partial views exchange tentative results and converge | Distributed Vehicle Monitoring Testbed [S] | Organization design and coherence. Agents working at cross-purposes [S] | Parallel subagents with partial context and synthesis by a lead | Covered implicitly by MAST failure taxonomy (arXiv:2503.13657) [P] |

## Body

### Blackboard (Hearsay-II → BB1)
- Hearsay-II integrated diverse KSs at several levels of abstraction (signal → phones → syllables → words → phrases) and used a heuristic scheduler to pick the next action ([P] `sources/hearsay2.pdf`; Erman et al., ACM Computing Surveys 12(2), 1980, doi:10.1145/356810.356816). Note: the saved copy carries reprint page numbers (starts at p. 349), not the Computing Surveys pagination.
- Result: 1000-word vocabulary, correct interpretation of 90% of test sentences [P].
- Failure: in the same evaluation, CMU's HARPY was more accurate. The authors attribute this mainly to HARPY's "highly compiled efficiency", which allowed a wider search, and to more tuning [P §3.5]. In their account, flexibility cost search power.
- BB1 (Hayes-Roth, Artificial Intelligence 26(3), 1985) made control decisions themselves knowledge sources on a separate control blackboard [S].
- LLM revival 1: **Han & Zhang 2025**. Their LbMAS has a control unit (itself an LLM), a blackboard, and role agents. The control unit selects agents each round until consensus [P]. Reports +4.33% over CoT and +5.02% over static MAS on average, with fewer tokens than baselines [P].
- LLM revival 2: **Salemi et al. 2025** (UMass/Google). The central agent posts requests and subordinate agents *volunteer*. The explicit motivation is that a "master-slave" controller cannot know each sub-agent's capabilities. Reports 13–57% relative gain in end-to-end success and up to 9% in discovery F1 [P].

### Contract Net (Smith 1980)
- Framed as solving the "connection problem" (which node does which task). Negotiation is local, two-way, each side evaluates from its own perspective, and agreement is reached by *mutual selection* [P `sources/The_Contract_Net_Protocol_Dec-1980.pdf`, IEEE Trans. Computers C-29(12):1104–1113].
- Messages have slots: task announcement (eligibility spec, task abstraction, bid spec, expiration time) → bid → award. Eligibility specs and focused addressing exist to cut "extraneous message traffic" [P]. Testbed: a simulated distributed sensing system [P].
- What it lacked (later DAI literature): commitment and decommitment semantics, pricing, and protection against contractor overload. These were addressed by TRACONET and leveled-commitment contracts [S]. It was standardized as the FIPA Contract Net Interaction Protocol [S]. ACL details are deferred to the KQML/FIPA run.
- LLM revival: **LLM-MR-CNP** (Lajili & Brahmi 2026) extends CNP with semantic CFPs, multi-round proposal revision, negotiation memory, and *deterministic validation* of hard constraints around the LLM [P abstract]. **Agent Contracts** (Ye & Tan 2026) reuses the CNP contract metaphor for resource budgets, time bounds, and success criteria per agent [P abstract].

### BDI / PRS
- PRS (Georgeff & Ingrand, IJCAI-89) is aimed at real-time settings: it balances reactivity against goal-directed reasoning and uses meta-level reasoning over intentions. It was applied to malfunction handling for the shuttle's Reaction Control System [P `sources/prs-ijcai89.pdf`].
- Rao & Georgeff 1995 ("BDI Agents: From Theory to Practice", ICMAS-95) link BDI theory to practice and describe an air-traffic management application [S]. The OASIS/Sydney detail is from secondary sources.
- Weakness: everything depends on human-authored plan libraries [S]. LLMs now *generate* the plans, which removes the bottleneck but loses the guarantees.
- LLM revival: **ChatBDI** (AAMAS 2025 extended abstract) keeps Jason for "thinking" and an LLM for "talking", with KQML as the bridge [P `sources/p2541.pdf`]. **BDI Ontology** (Zuppiroli et al. 2025) couples a formal BDI ontology with LLMs [P abstract].

### Society of Mind
- Minsky 1986: intelligence emerges from many simple agents [S].
- **NLSOM** (Zhuge et al. 2023, with Schmidhuber) assembles societies of up to 129 members that "interview each other in a mindstorm" in natural language. Modularity comes from the shared language [P abstract, `sources/arxiv-abstracts.xml`].

### Actors
- Hewitt, Bishop & Steiger, IJCAI-73: a single kind of object, the actor, with communication by message passing and no assumptions about primitive data or control structures [P `sources/027B.pdf`].
- AutoGen Core (v0.4+): "Agents are developed by using the Actor model". It uses asynchronous messaging, event-driven and request/response models, and runs locally or distributed [P `sources/autogen-core-index.html`]. Supervision and restart semantics come from Erlang, not from Hewitt. See the sibling note [proven legacy standards](../../2026-10-03-proven-legacy-standards/README.md) (ICS, Erlang supervision).

### Modern orchestrator-worker, measured
- Anthropic Research: a lead agent plus parallel subagents. The multi-agent setup beat single-agent Opus 4 by 90.2% on an internal eval [P `sources/multi-agent-research-system.html`]. Token usage alone explains 80% of the variance on BrowseComp [P]. Cost is about 15× the tokens of chat [P]. It is a poor fit for "most coding tasks", which have few truly parallel parts [P].
- Classic failures reappear. Vague task descriptions led agents to "duplicate work, leave gaps" (the CNP announcement-spec problem). Early versions spawned 50 subagents for simple queries (a control and scheduling failure). Subagents were run synchronously, which created bottlenecks (a blackboard-style opportunism trade-off) [P].
- **MAST** (Cemri et al. 2025): 1600+ traces from 7 frameworks, 14 failure modes in 3 categories: system design, inter-agent misalignment, task verification [P `sources/2503.13657.pdf`]. Top modes: step repetition 15.7%, reasoning-action mismatch 13.2%, not recognizing termination 12.4%, disobeying task spec 11.8% [P].

## Top lessons for AI-era work

1. **Write the task announcement as a CNP slot list.** Every subagent prompt should state the objective, eligibility (what this worker is for), output format (bid/result spec), and expiration (budget or turn cap). Missing slots produce the duplicated work and gaps Anthropic reported.
2. **Default to directed contracts.** Have the orchestrator assign directly when it knows worker capabilities. Use volunteer or bidding (blackboard style) only when it cannot, for example with many heterogeneous tools or data shards.
3. **Make control explicit and separate.** Termination, next-speaker choice, and spawn limits belong to a controller with hard caps, not to ad hoc agent chat. Blackboard history shows control is where these systems succeed or fail.
4. **Track intentions in a persisted plan/todo,** with explicit reconsideration triggers such as tool failure or new evidence. That is BDI commitment with an exit, and it addresses MAST's step-repetition and termination modes.
5. **Wrap LLM negotiation in deterministic validation** of hard constraints (budgets, schemas, tests), as LLM-MR-CNP does. Never let a bid or a self-report be the proof.
6. **Give each worker a contract budget** for tokens, time, and tool calls (Agent Contracts). At about 15× token cost, unbounded fan-out is the main failure.
7. **Treat a shared scratchpad as a blackboard with a schema** (levels or sections, provenance per entry), not as an append-only chat log that every agent rereads.
8. **Use actor semantics for the runtime** (async messages, no shared mutable state) and add Erlang-style supervision for restarts. Hewitt gives isolation; OTP gives recovery.
9. **Check whether a compiled pipeline beats the agent society.** HARPY beat Hearsay-II. A fixed workflow often beats dynamic multi-agent orchestration on tightly coupled tasks such as most coding.
10. **Verify in a separate step.** MAST's third category (task verification) means a dedicated checker or test run, not the worker grading itself.

## Unverified / caveats

- BB1 control-blackboard details, Rao & Georgeff 1995 content (OASIS at Sydney), Minsky 1986, DVMT/FA/C, TRACONET and leveled commitment, FIPA CNP standard number, and Erlang/Akka lineage of actors are all [S]. None were fetched this run.
- Revival-paper numbers are the authors' own, on their own benchmarks, with no independent replication. Most papers are arXiv preprints, not peer-reviewed. The exception is ChatBDI, which is an AAMAS extended abstract.
- The Anthropic 90.2% figure is from an internal eval and not reproducible externally.
- LLM-MR-CNP, Agent Contracts, BDI Ontology, and NLSOM were read from abstracts only. Full PDFs were not reviewed.
- A search snippet claimed CNP is "used in production" by the Microsoft Agent Framework and LangGraph. It came from a course site and is [U]. Excluded.
- "Planless agents: BDI plan generation using LLMs" (Springer 2025) appeared in search results with no primary source located [U]. Excluded.
- The Hearsay-II saved copy is a reprint (page numbers start at 349). Quotes are checked against it, not against the ACM original pagination.
