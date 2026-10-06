Written: 2026-10-04T22:09:01+03:00
# Protocol: legal drafting and precision in rule files

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Legal drafting. How contracts and statutes achieve precision (defined terms, rules of construction). Relevant because prompts and specs are also documents meant to be read without ambiguity. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- Carry `research/2026-10-03-hidden-gems/INTEGRATION.md` cluster 2 without re-litigating: precedence line skip (2.1); RFC 2119 legend skip (2.2); scope each rule skip (2.4); one home per rule skip (2.5) because `single-source-of-truth` exists.
- Judgments that apply drafting practice to agents are labelled inference.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-legal-drafting/sources/` if the files are on disk (log path + sha256). The old INDEX has no exact URL for most rows; look the URL up and record it. If a file is missing, fetch it.

1. UK Office of the Parliamentary Counsel, *Drafting Guidance*, March 2024 (Parliament library deposit DEP2024-0367, or the current gov.uk HTML if that is the same edition).
2. Australia OPC, *Plain English Manual* (1993; Drafting Direction status).
3. EU, *Joint Practical Guide* of the European Parliament, the Council and the Commission.
4. US House Office of the Legislative Counsel, *Manual on Drafting Style*, HLC 104-1, November 1995.
5. PLAIN, *Federal Plain Language Guidelines*, March 2011, rev. 1 May 2011.
6. CRS R45153, *Statutory Interpretation: Theories, Tools, and Trends* (updated 10 March 2023), congress.gov.
7. Kenneth A. Adams, *A Manual of Style for Contract Drafting*, 5th ed., chapter 3 excerpt and quick-reference chart (author-hosted), if still reachable.
8. FAR 52.215-8 Order of Precedence—Uniform Contract Format, acquisition.gov.

Fetch only if the copy is missing or the old run flagged a newer primary that changes the claim:

9. Current House Legislative Counsel drafting guide (`legcounsel.house.gov`), if it supersedes the 1995 manual on the points the 1995 manual is cited for.
10. Current UK OPC drafting guidance page, if the deposited 2024 PDF is not the live text.
11. A current Adams page on the categories of contract language only if the chapter-3 PDF is gone.

Do not fetch Scalia & Garner *Reading Law*, Garner's dictionary, Dickerson, or Llewellyn as books. They stay [S] via CRS or PLAIN quotes. RFC 2119 is out of scope for new recommendations (INTEGRATION 2.2 already skipped a legend).

## Search plan

- After this file is written, list the old `sources/` directory. Copy what is there. For each missing file, one web search for the exact official or deposited URL, then `bin/fetch-url -o <run>/sources` with the absolute binary. On block or 404, log it and try one alternative copy of the same document.
- `bin/totext` on each PDF and HTML that a [P] claim will cite.
- Local config, read-only, after the sources: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, and `~/.claude/CLAUDE.md`, for defined terms, modal verbs (must, shall, never, always, may), precedence, "means"/"includes", exceptions, and one-home-per-rule. `jq` keys only of `~/.claude/settings.json`.

## Inclusion / exclusion

- Include: drafting-office manuals that state a rule in the drafter's own words; FAR 52.215-8 as a primary for an explicit precedence clause; CRS R45153 as a primary for how US statutory canons are described to Congress, and as [S] for the books it quotes; local config files as primary for what the config says now.
- Exclude: Wikipedia and blogs as [P]; agent-analogue claims presented as drafting doctrine; re-deciding INTEGRATION rows 2.1, 2.2, 2.4, and 2.5; a practice claimed to have "stayed solid for decades" unless at least two primaries, separated by years, state the same rule, or one primary says the rule is long-standing and a second primary still states it.
- A canon of construction is a fallback used by readers, not a drafting habit, unless a drafting manual tells the drafter to rely on it.

## What the README must answer

Verdict up front: which drafting practices have stayed solid, the primary evidence, and how many config rows are worth `adopt` (may be zero). Then `## Fit with the user's config` in the INTEGRATION table shape. Practices aimed at other audiences (courts, large drafting offices, contract parties) go in one line under the table.
