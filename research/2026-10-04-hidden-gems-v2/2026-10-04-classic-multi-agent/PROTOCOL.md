Written: 2026-10-04T22:07:12+03:00
# Protocol: classic multi-agent coordination (blackboard, contract net, BDI)

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Blackboard architecture (Hearsay-II, 1970s) and other multi-agent coordination from classic AI. Includes contract-net (1980) and BDI agents, the closest ancestors of today's orchestrator and subagent setups. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- If `research/2026-10-03-hidden-gems/INTEGRATION.md` already decided a lesson, carry that decision and say so. Do not re-litigate it. Rows that cite this topic: 1.1 (brief slots) and 1.6 (parent checks the artifact), both applied 2026-10-04 into `~/gitClones/dotclaude/config/rules/delegation.md`.
- Judgments that apply classic coordination to agents are labelled inference.
- INDEX.md must not contain the word unknown. Every source URL is an exact URL, looked up if the old index lacks one.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-classic-multi-agent/sources/` when the file is on disk (log path + sha256; record the exact URL in INDEX, looked up if the old INDEX says the URL was not recorded):

1. `hearsay2.pdf` — Erman, Hayes-Roth, Lesser, Reddy, "The Hearsay-II Speech-Understanding System", ACM Computing Surveys 12(2), 1980, doi:10.1145/356810.356816.
2. `The_Contract_Net_Protocol_Dec-1980.pdf` — Smith, "The Contract Net Protocol", IEEE Trans. Computers C-29(12), Dec 1980.
3. `027B.pdf` — Hewitt, Bishop, Steiger, "A Universal Modular ACTOR Formalism for Artificial Intelligence", IJCAI-73.
4. `prs-ijcai89.pdf` — Georgeff & Ingrand, "Decision-Making in an Embedded Reasoning System", IJCAI-89. Old index URL: https://laas.hal.science/hal-01980071
5. `p2541.pdf` — Gatti & Mascardi, "ChatBDI: Think BDI, Talk LLM", AAMAS 2025 extended abstract.
6. `2503.13657.pdf` — Cemri et al., "Why Do Multi-Agent LLM Systems Fail?" (MAST), arXiv:2503.13657.
7. `2507.01701.pdf` — Han & Zhang, blackboard LLM multi-agent (LbMAS), arXiv:2507.01701.
8. `2510.01285v2.pdf` — Salemi et al., data-science blackboard, arXiv:2510.01285.
9. `arxiv-abstracts.xml` — arXiv API abstracts used by the old run (abstract-only papers).
10. `multi-agent-research-system.html` — https://www.anthropic.com/engineering/multi-agent-research-system
11. `autogen-core-index.html` and `agent-and-agent-runtime.html` — AutoGen Core docs, actor model.

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources/` if the copy is missing or the exact URL still needs a live file:

12. Hearsay-II, an open PDF of the Computing Surveys article (ACM or a university mirror), if the old file is absent.
13. Smith 1980, an open PDF (IEEE or a university mirror), if the old file is absent.
14. Hewitt, Bishop & Steiger IJCAI-73, an open PDF (IJCAI proceedings), if the old file is absent.
15. Rao & Georgeff, "BDI Agents: From Theory to Practice", ICMAS-95, if an open PDF is reachable. The old run left this [S].
16. Hayes-Roth, "A Blackboard Architecture for Control", Artificial Intelligence 26, 1985 (BB1), only if an open PDF is reachable. The old run left this [S].
17. Current AutoGen Core page if the saved 0.4.7 HTML is the claim about the actor model.

Gap fillers only if the above fail: a second open mirror of the same edition, logged as a mirror. Do not substitute a survey or a textbook for the paper.

## Search plan

- Inventory the old `sources/` directory first (local). Copy what is present.
- Typed canonical URLs next: ACM doi for Hearsay-II, IEEE for Smith 1980, IJCAI for the actor paper, HAL for PRS, arXiv pdf URLs for MAST / LbMAS / Salemi, Anthropic engineering post, AutoGen docs. On block or 404: `bin/fetch-url` fallbacks, then one web search per missing primary for an alternative copy of the same document; log the query verbatim with the tool name.
- Web search only to recover exact URLs the old INDEX did not record, and to locate Rao & Georgeff 1995 and Hayes-Roth 1985 if they are not already on disk.
- Local config after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for brief slots, budgets, stop conditions, parent verification, spawn limits, shared scratchpad, plan/todo persistence, and directed assignment vs bidding.

## Inclusion / exclusion

- Include: Hearsay-II (1980) as the blackboard primary; Smith 1980 as the contract-net primary; Georgeff & Ingrand 1989 as the BDI/PRS primary (Rao & Georgeff 1995 if obtained); at least one post-2023 primary that revisits blackboard, contract net, or BDI in an LLM system, so "stayed solid" is a comparison across decades and not a memory of the old run; local config files as primary for "what the config does now".
- Exclude: Wikipedia, course sites, and blog posts as [P]; KQML and FIPA-ACL (their own run, `agent-communication`); Society of Mind and the actor model except where a saved primary is needed to avoid repeating an unchecked claim from the old run; agent-analogue claims presented as if they were in the 1970s–1990s papers; re-deciding INTEGRATION.md rows 1.1 and 1.6.
- A practice "stayed solid" only if the same mechanism is stated in a 1973–1995 primary saved here and in a post-2023 primary saved here. If the later paper was not obtained, do not claim the decades of stability.

## What the README must answer

Verdict up front: which practices are still the same mechanism decades later, and how many config rows are worth `adopt` (may be zero, because 1.1 and 1.6 were applied on 2026-10-04). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Practices aimed at other audiences go in one line under the table.
