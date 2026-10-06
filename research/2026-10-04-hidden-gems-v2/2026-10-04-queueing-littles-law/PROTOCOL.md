Written: 2026-10-04T22:40:18+03:00
# Protocol: queueing theory, Little's law, and work in progress

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Queueing theory and Little's law: throughput and the cost of work in progress in parallel agent setups. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- `research/2026-10-03-hidden-gems/INTEGRATION.md` says this topic needs a flow of many agent PRs and is not about the current config. Carry that unless a live rule, skill, hook, or setting would actually change. Do not invent a queue to measure (no assumed review time, agent count, or utilization for this user).
- Judgments that apply a queueing result to agents are labelled inference.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-queueing-littles-law/sources/` (log path + sha256; exact URL from that run's INDEX):

1. `Littles-Law-50-Years-Later.pdf` — John D. C. Little, "Little's Law as Viewed on Its 50th Anniversary", *Operations Research* 59(3):536–549, 2011. https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf
2. `gunther-0808.1431.pdf` — Neil J. Gunther, arXiv:0808.1431, 2008. https://arxiv.org/pdf/0808.1431 — adjacent scalability model the earlier run mixed in; keep only if it states a queueing result, otherwise mark it as out of the queueing claim.
3. `kingman-1961-landing.html` — Cambridge Core landing page only. https://doi.org/10.1017/S0305004100036094
4. `wikipedia-kingmans-formula.html` and `wikipedia-erlang-unit.html` — secondary. Copy for what the earlier run cited; do not use them as [P].

Fetch with `bin/fetch-url -o <run>/sources` for a primary statement of the law and for the utilization / variability results the anniversary paper does not prove:

5. Little 1961, "A Proof for the Queuing Formula: L = λW", *Operations Research* 9(3):383–387, doi:10.1287/opre.9.3.383. Try the DOI, the INFORMS PDF, and one open copy if a search names one. If the body is not obtained, the 2011 paper is the later restatement and 1961 stays unread.
6. Stidham 1974, "A Last Word on L = λW", *Operations Research* 22(2):417–421, if an open PDF exists. Only if Little 2011's sample-path claim needs the paper it cites.
7. Kingman 1961 body, if a non-paywalled PDF exists. Otherwise the landing page stays metadata.
8. One open primary for the mean-wait effect of utilization and variability (Pollaczek–Khinchine, or Erlang's waiting-time result, or a Kingman paper that states the approximation). One search, then one fetch of the best open PDF. If none is open, the wait formula stays unverified.
9. Reinertsen, *Principles of Product Development Flow* (2009), only if a legitimate open copy is found. Do not fetch a pirate. If not obtained, cost-of-delay claims stay unverified.

Gap fillers only if item 1 fails to open: the same 2011 paper from the INFORMS DOI or an MIT/author copy of Little's restatement. Log the mirror.

## Search plan

- Typed canonical URLs first (the 2011 PDF already named, doi.org for 1961, INFORMS, arXiv for Gunther). On block or 404: `bin/fetch-url` fallbacks, then one web search per missing primary; log the query verbatim with the tool name.
- After sources are saved: `bin/totext` on each PDF. Read the statement of L = λW, the assumptions, and what the paper says the law does not decide.
- Local discovery after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for WIP, queue, fan-out, parallel agents, utilization, throughput, and subagent limits.

## Inclusion / exclusion

- Include: Little's own statement of L = λW (1961 if the body is obtained, otherwise the 2011 restatement); the assumptions he states; any sentence in that paper on what the law does not choose; a primary for mean wait versus utilization only if obtained; local config files as primary for what the config contains now.
- Exclude: an invented numerical queue (assumed service time, agent count, or ρ); Wikipedia, blogs, and landing pages as [P]; a scalability formula (USL, Amdahl) presented as Little's law; a practice turned into a config row when it needs a measured stream of parallel agent work and no live file would change.
- A practice "stayed solid for decades" only when an early primary and a later primary agree, or when the later primary states that the result has held and this run has read that statement. If the early paper was not obtained, do not claim the 1961 proof was read.

## What the README must answer

Verdict up front: which queueing practices have a primary behind them, and how many config rows are worth `adopt` (may be zero). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). A practice that needs a stream of parallel agent work goes in one line under the table.
