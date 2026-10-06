# Classic multi-agent coordination (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md):

Blackboard architecture (Hearsay-II, 1970s) and other multi-agent coordination from classic AI. Includes contract-net (1980) and BDI agents, the closest ancestors of today's orchestrator and subagent setups. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Verdict

**Four mechanisms from 1980–1995 are still stated, in the same form, in post-2023 primaries. New `adopt` rows: 0.** Confidence: **medium**.

What stayed, in primary text:

1. A shared board, independent modules that only write that board, and a separate chooser of the next action. Hearsay-II (1980) [P: `hearsay2.txt` lines 321–335, 507–510]. BB1 (1984) puts the control decisions on their own board [P: `CS-TR-84-1034.txt` lines 42–45, 94–99]. LbMAS (2025) is still a control unit, a blackboard, and role agents, and the control unit picks who writes next [P: `2507.01701.txt` lines 47–58].
2. A task announcement with eligibility, a short task description, a bid specification, and an expiration, plus a directed award that skips bidding when the manager already knows the node, plus a node-available message when the net is busy and workers should volunteer. Smith (1980) [P: `The_Contract_Net_Protocol_Dec-1980.txt` lines 53–55, 202–205, 351–358, 377–387]. Anthropic's lead agent (2025) assigns a subagent an objective, an output format, tools and sources, and task boundaries [P: `multi-agent-research-system.txt` line 27]. Salemi et al. (2026) post a request and let subordinates volunteer, because a controller that assigns work has to know each worker's capabilities [P: `2510.01285v2.txt` lines 120–135, 157–163].
3. An intention as the course of action already chosen, dropped when it succeeds or becomes impossible, with an explicit policy for how stubborn that commitment is. PRS (1989) [P: `prs-ijcai89.txt` lines 118–130, 146–148]. Rao and Georgeff (1995) [P: `ICMAS95-042.txt` lines 188–194, 278–284, 296–297]. ChatBDI (2025) keeps the Jason BDI interpreter as the "intentional brain" and uses the LLM as the language layer [P: `p2541.txt` lines 12–26, 55–56].
4. Once a specific method exists, a compiled procedure can beat the flexible architecture on accuracy and cost. The Hearsay-II authors say so, and on the same test data HARPY was more accurate and faster [P: `hearsay2.txt` lines 1924–1938, 2152–2190]. Anthropic (2025) says most coding tasks have few truly parallel parts and are a poor fit for a multi-agent system, which used about 15× the tokens of chat [P: `multi-agent-research-system.txt` line 17].

Those four are already either in `delegation.md` (the announcement slots, and checking the artifact) or they do not have a place in this config. The two `INTEGRATION.md` rows that cite this topic, 1.1 and 1.6, were applied on 2026-10-04. The table below marks both skip. The other classic practices — a volunteer market, a numeric spawn cap, a standing intention stack, a ban on splitting coding work — are skip as well. Count of new `adopt` rows: 0.

Why medium: the four comparisons rest on saved primaries (Hearsay-II, Smith 1980, PRS, Rao and Georgeff, the 1984 BB1 report, and four post-2023 documents). Applying them to this config is inference. Assumption: a single-user Claude Code setup that names a subagent when it delegates, which is what `delegation.md` and `decision-review` show. What would change the verdict: a transcript of this user splitting one coupled coding change across several subagents (row 5 becomes adopt), or a pool of workers whose capabilities the parent cannot name (row 2 becomes adopt).

The 2025–2026 gain figures are the authors' own, on their own benchmarks [P: `2507.01701.txt` lines 328–329; `2510.01285v2.txt` lines 171–174]. LbMAS also says it spends fewer tokens [P: `2507.01701.txt` line 37].

## Method

PROTOCOL.md written 2026-10-04T22:07:12+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 PDFs and the Anthropic HTML for Hearsay-II, Smith 1980, PRS, ChatBDI, MAST, LbMAS, Salemi et al., and the arXiv abstract snapshot. Fetched Rao and Georgeff 1995 and the December 1984 BB1 report with `bin/fetch-url`. `bin/totext` on each PDF and on the Anthropic HTML. Compared sha256 of the Smith, Hearsay-II, and PRS copies with live URLs. The Smith file matches `reidgsmith.com`. The other two do not (caveats).

**Selection.** Kept Hearsay-II, Smith 1980, PRS, Rao and Georgeff 1995, and the 1984 BB1 report as the classic primaries. Kept LbMAS, Salemi et al., the Anthropic engineering post, and ChatBDI as the post-2023 primaries that restate the same mechanisms. Kept MAST for the failure rates that sit on the same line as the mode name. Dropped the actor paper and the AutoGen HTML: the protocol excludes them unless a claim in this README would otherwise repeat them unchecked, and this README does not. Dropped the arXiv snapshot as evidence; the file stays in `sources/` because it was copied. The 1985 Artificial Intelligence article was a redirect page, so BB1 is cited from the 1984 report.

Config check, read-only, hashed in the fetch log: `dotclaude/config/rules/delegation.md` and `engineering-discipline.md`, `skills/decision-review/SKILL.md`, `skills/writing-amazing-skills/SKILL.md`, `~/.claude/CLAUDE.md`, hooks, and `jq` key paths of `~/.claude/settings.json` (no values copied).

## Evidence

**Blackboard and the scheduler.** Knowledge sources are independent condition-action programs. They communicate through a global blackboard, subdivided into levels (phrase, word, syllable, and so on). Each hypothesis carries a label, a time interval, and a credibility rating [P: `hearsay2.txt` lines 321–351]. A heuristic scheduler calculates a priority for each waiting action and executes the highest [P: lines 507–510]. The point of that scheduler is to run only a limited subset of the invoked knowledge sources [P: lines 535–536]. The architecture figure names a focus-of-control database and a scheduler beside the blackboard [P: lines 567–574]. The introduction states a 1000-word vocabulary and correct interpretations for 90 percent of test sentences [P: lines 98–100]. Table 2, the end-of-1976 system plus the following three months, states 9 percent sentence semantic error and 19 percent sentence error (not word-for-word) [P: lines 1747–1748, and the footnote at 1950–1956].

**HARPY on the same data.** Hearsay-II and HARPY were tested on the same tasks and the same test data. HARPY's performance dominates in accuracy and computation speed [P: lines 1924–1928]. The authors name three causes: highly compiled efficiency, so HARPY can search more of the space; some weaker knowledge sources in Hearsay-II; and more debugging and tuning of HARPY [P: lines 1933–1938, 1950, 1990–1996]. Section 4.3 then states the general point: Hearsay-II uses knowledge interpretively, and once an adequate algorithm exists, equal or greater performance may be had by compiling it and executing it directly. The HARPY network is the example. "In such a case the flexibility of a system like Hearsay-II may no longer be needed" [P: lines 2152–2190]. Figure 13, the September 1976 official numbers, lists HARPY at 5 percent semantic error and Hearsay-II at 9 percent and 26 percent [P: lines 1913–1916].

**Control as its own board.** BB1's control problem is which potential action to perform at each point [P: `CS-TR-84-1034.txt` lines 90–92]. Control knowledge sources construct an explicit control plan on a control blackboard. "A simple scheduler, which selects both domain and control knowledge sources for execution, has no control knowledge of its own" [P: lines 94–99]. The abstract lists the parts: a user-defined domain blackboard, a pre-defined control blackboard, domain and control knowledge sources, and a basic control loop [P: lines 42–45].

**Contract net.** Smith names the connection problem: nodes with tasks must find the most appropriate idle nodes [P: `The_Contract_Net_Protocol_Dec-1980.txt` lines 47–55]. A contract is local mutual selection [P: lines 116–117]. A task announcement has four slots. The eligibility specification lists who may bid. The task abstraction is a short description used for ranking. The bid specification says what the bid must contain. The expiration time is the deadline for bids [P: lines 148–159, 167–180, 202–205]. The worked example is a distributed sensing task: signal managers and sensor nodes [P: lines 100–104, Fig. 1 at lines 138–154].

When the manager knows exactly which node should execute the task, "a directed contract can be awarded. No task announcement is made and no bids are submitted" [P: lines 351–358]. The node may still refuse [P: lines 367–370]. When the net is heavily loaded, a node sends a node-available message and waits for a directed award; the manager matches the node's eligibility against tasks it has not yet awarded. Smith says the choice between announcing and volunteering depends on load [P: lines 343–387]. He also says the slot contents are the user's job: the protocol supplies the framework, as PLANNER did [P: lines 210–218].

**BDI.** PRS has (1) beliefs, (2) current goals, (3) knowledge areas, which are plans, and (4) an intention structure of the plans chosen for execution. The interpreter selects plans from beliefs and goals, places them on the intention structure, and executes them [P: `prs-ijcai89.txt` lines 118–130]. An intention earlier in the ordering is realized or dropped before a later one runs [P: lines 146–148]. Metalevel knowledge areas choose among applicable plans, manipulate intentions, and compute how much reasoning time remains [P: lines 166–175]. The domain in the paper is malfunction handling for the shuttle Reaction Control System [P: lines 100–102].

Rao and Georgeff treat intentions as the output of the most recent selection, so the system can limit how often it reconsiders: too much reconsideration is expensive, and unconditional commitment can miss the objective [P: `ICMAS95-042.txt` lines 170–194]. A blindly committed agent refuses belief or desire changes that conflict with its commitments; a single-minded agent drops commitments when beliefs change; an open-minded agent also drops them when desires change [P: lines 278–284]. The interpreter loop ends each cycle with `drop-successful-attitudes()` and `drop-impossible-attitudes()` [P: lines 288–297]. OASIS sequences arriving aircraft with up to seventy or eighty concurrent agents and was in parallel evaluation at Sydney airport on live radar data [P: lines 333–347]. They describe the practical system as a simplified PRS [P: lines 332–333].

**The same mechanisms after 2023.** LbMAS has a control unit, a blackboard, and role agents. The control unit selects participants from the current blackboard; each selected agent reads the whole board and writes back; this repeats until a final solution is on the board [P: `2507.01701.txt` lines 47–58]. On six benchmarks the authors report an average of 4.33% over chain-of-thought and 5.02% over static multi-agent systems, and they set the maximum rounds to 4 [P: lines 320–329]. The abstract says the system spends less tokens [P: line 37].

Salemi et al. say a master-slave controller must keep an accurate model of each agent's capabilities, and that this is often unrealistic [P: `2510.01285v2.txt` lines 120–129]. Their central agent posts a request; subordinates volunteer [P: lines 110–112, 157–163]. They report 13% to 57% relative improvement in end-to-end success over the best baseline they tried, and up to a 9% relative gain in discovery F1 [P: lines 171–174].

Anthropic's research system is a lead agent that decomposes the query and spawns subagents. On an internal eval, Opus 4 as lead with Sonnet 4 subagents beat single-agent Opus 4 by 90.2% [P: `multi-agent-research-system.txt` line 15]. Token usage explains 80% of the variance on BrowseComp [P: line 16]. Agents use about 4× the tokens of chat; multi-agent systems use about 15× [P: line 17]. "Most coding tasks involve fewer truly parallelizable tasks than research" [P: line 17]. Early versions spawned 50 subagents for simple queries [P: line 25]. The delegation lesson they print is the slot list: objective, output format, tools and sources, task boundaries. Vague instructions made subagents duplicate work [P: line 27].

ChatBDI, a three-page extended abstract, keeps Jason as the BDI implementation and uses an LLM to move between natural language and KQML. The authors' phrase is an intentional brain for the LLM and a language actuator for the BDI agent [P: `p2541.txt` lines 12–26, 55–56].

MAST's figure caption says the percentages are prevalence in 1642 traces [P: `2503.13657.txt` line 92]. On the same line as the mode name, the extract has disobey task specification (11.8%), unaware of termination conditions (12.4%), and reasoning-action mismatch (13.2%) [P: lines 63, 71, 81]. Task verification is a separate category, with premature termination, no or incomplete verification, and incorrect verification [P: lines 83–85]. The diagram's columns are scrambled in the extract, so this run does not assign the bare percentages (15.7%, 44.2%, 23.5%) to a mode.

## Lessons (inference)

Each one applies a [P] claim above to agents. None of these is a result in the classic papers.

1. The announcement slots that still match a subagent prompt are Smith's four, in Anthropic's wording: goal, what counts as a result, which tools, and a deadline. That is the brief already required in `delegation.md`.
2. Smith already had both a directed award and a volunteer message. Which one to use depends on whether the manager can name the node. This config names the worker, so the directed award is the mode that fits, and it is already how a subagent prompt works.
3. The Hearsay scheduler's job is to run a subset, and Anthropic's early system spawned 50 subagents for a simple query. The piece that fits a rule loaded every session is the budget and the stop condition, which the brief already contains. A fixed maximum count is a number this run did not measure.
4. Rao and Georgeff's drop-successful and drop-impossible is the part of BDI that matches "when to stop." A standing intention stack, with blind versus open-minded commitment, is the architecture of PRS and OASIS, and these files do not contain one.
5. The Hearsay authors' own comparison with HARPY, and Anthropic's remark on coding, both say a flexible society loses to a compiled procedure when the task is regular. `decision-review` already adds one named reviewer for a large or sensitive diff. A further ban would be a rule aimed at a fan-out this config has no transcript of.

## Fit with the user's config

`INTEGRATION.md` rows 1.1 and 1.6 cite this topic and were applied on 2026-10-04 to `delegation.md`. Those decisions are carried. Decision cells are empty for the user.

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Brief slots: goal, scope, output format, budget, when to stop. | Task announcement slots [P: Smith lines 202–205]. Anthropic: objective, output format, tools and sources, task boundaries [P: line 27] | `delegation.md:5` "state the goal, what is in and out of scope, the output format, the budget (time, tool calls, spend), and when to stop." | skip — already applied, INTEGRATION 1.1 | 0 | |
| 2 | Assign directly when the parent can name the worker. Let workers volunteer only when it cannot. | Directed award [P: Smith lines 351–358]. Node-available message when the net is busy [P: lines 377–387]. Salemi: volunteer because the controller cannot know capabilities [P: lines 120–129, 157–163] | Directed assignment is how a named subagent is briefed. `decision-review/SKILL.md:59` "run a fresh-context reviewer subagent" and "Give it the diff command, the intent sentence, the standards paths, and this lens list." No volunteer or bid protocol (`rg` for `bid` and `volunteer` over rules and skills, fetch log 22:10:51 and 22:11:04). | skip — this setup names the worker, and a volunteer market has nothing to attach to | 0 | |
| 3 | Cap how many workers run. The scheduler executes a subset. | Hearsay runs a limited subset [P: lines 535–536]. Anthropic spawned 50 subagents for simple queries [P: line 25] | The budget and the stop condition are row 1. No spawn cap in the rules (`rg` for `spawn` over `rules/*.md` hit nothing about agents; fetch log 22:11:04). | skip — the stop condition is the piece that fits; a numeric cap would be a rule with no transcript and no measured number. `writing-amazing-skills/SKILL.md:29` "A rule with no transcript behind it legislates for a problem you do not have" | 0 | |
| 4 | Drop the committed plan when the goal is met or has become impossible. | PRS: realized or dropped [P: lines 146–148]. Rao and Georgeff: `drop-successful-attitudes` and `drop-impossible-attitudes` [P: lines 296–297] | "When to stop" is row 1. `engineering-discipline.md:16` "If something is unclear, stop. Name what's confusing. Ask." `rg` for `reconsider`, `drop the plan`, and `intention structure` over rules and skills: no hits (fetch log 22:11:04). | skip — the stop condition and the "stop and ask" line are the pieces that fit; a BDI intention stack is an architecture these files do not have | 0 | |
| 5 | For one tightly coupled change, one agent, or one named checker. A society is for work that is actually parallel. | HARPY beat Hearsay-II on the same data, and the authors say the flexibility may no longer be needed once an algorithm exists [P: lines 1924–1928, 2188–2190]. Anthropic: most coding tasks are a poor fit, at about 15× the tokens [P: line 17] | Not a standing rule (`rg` for `tightly coupled` and `do not split`, fetch log 22:11:04). `decision-review/SKILL.md:59` already adds one reviewer subagent for a large diff or one touching auth, money, persisted data, or a public API. | skip — one named checker is already written for the diffs that warrant it, and a ban on any second agent would fight that line. No transcript here of a coding fan-out | 0 | |
| 6 | The parent checks the artifact before relaying "done". | The manager monitors execution and processes the results [P: Smith lines 104–105]. MAST lists task verification as its own failure category [P: lines 83–85] | `delegation.md:8` "re-run the check or recount the numbers yourself… The report is a claim, not evidence." | skip — already applied, INTEGRATION 1.6 | 0 | |

Under the table, practices that belong to people building an orchestrator or a multi-agent runtime, and that do not belong in a rule loaded every session: a shared blackboard with levels and a credibility rating on each entry; a control blackboard separate from the domain board (BB1); a bid protocol and a node-available message for a pool of workers the parent cannot name; a numeric fan-out cap for a research product that has already spawned dozens of agents.

`~/.claude/CLAUDE.md` has no delegation, subagent, or blackboard wording (`rg` in the fetch log). `~/.claude/settings.json` key paths include `permissions`, `hooks`, `statusLine`, and `enabledPlugins`. `sandbox` is absent (`jq 'has("sandbox")'`). Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`. None of these hold a coordination rule.

## Unverified / caveats

- [U] That the copied `hearsay2.pdf` is byte-identical to https://mas.cs.umass.edu/Documents/Erman_Hearsay80.pdf. The download on 2026-10-04 has a different sha256. Both are 41-page PDFs of this article. Quotes were checked against the reprint extract, whose page headers are a collected volume and whose pages start at 349.
- [U] That the copied `prs-ijcai89.pdf` is byte-identical to the current HAL `/document` download. The sha256 differs. The saved PDF's first page prints https://laas.hal.science/hal-01980071 [P: `prs-ijcai89.txt` line 14]. Quotes were checked against the saved extract.
- [U] The 1985 journal text of Hayes-Roth, "A Blackboard Architecture for Control", Artificial Intelligence 26(3). The DOI returned an HTML redirect to ScienceDirect. BB1 is cited from the December 1984 Stanford report, which is the architecture the journal article was written from. Anything that appears only in the 1985 article is not claimed here.
- [U] Which bare percentage in the MAST figure belongs to step repetition. The extract places 44.2% near that label and 15.7% near the system-design category, in a multi-column figure. This run cites only the percentages that share a line with the mode name.
- The Anthropic 90.2% figure and the 15× token figure are from Anthropic's own post about an internal evaluation [P: lines 15–17]. They are not reproduced in this run.
- LbMAS and Salemi et al. report their own benchmark gains. Both papers are arXiv preprints. ChatBDI is a three-page extended abstract.
- The Hearsay-II reprint is [P] for the words in that file. Fidelity to the ACM page breaks (213–253) was not re-checked against the UMass PDF.
- `writing-amazing-skills` is the user's stance about when to add a rule, and `disable-model-invocation: true` is line 4 of that file. Using line 29 to justify rows 3 and 5 is inference from a file that is a primary for "what the config says."

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the nine files named in `fetch-log.md` "Local copies" from `research/2026-10-03-hidden-gems/2026-10-03-classic-multi-agent/sources/`. Fetch `https://cdn.aaai.org/ICMAS/1995/ICMAS95-042.pdf` and `http://i.stanford.edu/pub/cstr/reports/cs/tr/84/1034/CS-TR-84-1034.pdf` with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`.
3. `bin/totext` on the PDFs and the Anthropic HTML. Confirm: Hearsay lines 321–335, 507–510, 535–536, 1924–1938, 2152–2190; Smith lines 202–205, 351–358, 377–387; PRS lines 118–130 and 146–148; Rao and Georgeff lines 278–297 and 333–347; BB1 lines 90–99; Anthropic lines 15–17 and 25–27; Salemi lines 120–135 and 157–163.
4. Re-read `~/gitClones/dotclaude/config/rules/delegation.md` and `decision-review/SKILL.md` around line 59. Same result means: (a) the brief slots and the parent check are already in `delegation.md`; (b) Smith states both a directed award and a node-available message; (c) zero new `adopt` rows. Wording can differ.

## Deviations

- Planned to copy the actor paper and the two AutoGen HTML files. Left them in the 2026-10-03 folder. This README does not repeat those claims, which is the protocol's condition for leaving them out.
- Planned the 1985 Artificial Intelligence article if an open PDF was reachable. The DOI returned an HTML redirect. Used the December 1984 Stanford BB1 report instead.
- Planned a Hearsay-II or Smith fetch only if the old file was missing. Both files were present. Smith was then downloaded to compare sha256 and matched. Hearsay-II and the HAL `/document` URL were downloaded the same way and did not match; the copied files stayed the ones quoted.
- WebSearch call times were logged in one batch at 2026-10-04T22:13:29+03:00, when this log was opened. The calls had returned before the fetch that started 2026-10-04T22:08:44+03:00.
- The arXiv abstract snapshot was copied and then not used for any [P] claim. The full papers for NLSOM, LLM-MR-CNP, Agent Contracts, the BDI ontology paper, and AutoGen were not fetched.

## Amendments

None.

## Relation to earlier runs

Extends `../../2026-10-03-hidden-gems/2026-10-03-classic-multi-agent/` by reading Rao and Georgeff 1995 and the 1984 BB1 report, which that run left as secondary, and by checking each lesson against the live config. Agrees with that run that the scheduler, the announcement slots, the directed award, and the HARPY comparison are in the 1980 papers, and that Anthropic's lead-and-subagents post restates the slot list. Adds Smith's node-available message as the 1980 form of "let the worker volunteer," which Salemi et al. use in 2026. Agrees with `INTEGRATION.md` rows 1.1 and 1.6: those two lines are already in `delegation.md`, and this run adds no further `adopt`. The earlier run's "step repetition 15.7%" is not carried; in the MAST extract, 15.7% sits on the system-design category line, and the diagram is too scrambled to reassign it.
