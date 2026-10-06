Written: 2026-10-04T22:20:36+03:00
# Protocol: GLP, lab notebooks, and the research contract

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Good Laboratory Practice (FDA 1978) and lab notebooks: rules for records you can reproduce and audit. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit CONTRACT.md, the parent README, TASKS.md, RUNS.md, CLAUDE.md, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- The topic note says this field was already adopted as `research/CONTRACT.md`. Check the contract against GLP. Do not recommend writing CONTRACT.md again. Do not propose the contract a second time.
- A config-table row is allowed only for a GLP requirement the contract does not already cover and that would change rules, skills, hooks, or settings. "Already the contract" is skip, with the GLP cite and the contract section. Decision cells stay empty.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets. Rules, skills, and hooks are searched only for a second, conflicting record practice.
- Judgments that apply GLP to agents or to this repo are labelled inference.
- The word "unknown" must not appear in `sources/INDEX.md`.

## Planned sources

The 2026-10-03 run's `sources/` holds only `INDEX.md`. The five documents it names are not on disk, so there is nothing to copy. Fetch them.

1. Current 21 CFR Part 58, Good Laboratory Practice for Nonclinical Laboratory Studies, from the eCFR versioner (official XML), as-of a date the API accepts on the day of the run. This is the codified text, not a claim that every word is still the 1978 original.
2. The 1978 final rule, Federal Register Vol. 43, 22 Dec 1978, p. 59986 (43 FR 59986), from govinfo, so the 1978 wording of the sections the contract cites can be compared with the current Part 58.
3. The 1976 proposed rule, 41 FR 51206 (19 Nov 1976), from govinfo, for the inspection findings the final rule says it answers. Drop the body if the file is only a full-issue scan and the GLP pages cannot be extracted.
4. FDA "Data Integrity and Compliance With Drug CGMP" Q&A guidance (Dec 2018), fda.gov/media/119267/download, for the ALCOA wording. Scope is CGMP, not Part 58; keep it only as [P] for what that guidance says, not as a GLP requirement.
5. OECD Principles of Good Laboratory Practice (ENV/MC/CHEM(98)17 or the current OECD PDF of the same principles), one official URL, as a check that the same record rules are still stated outside FDA. If the fetch fails, OECD claims stay out of the verdict.

Gap filler, only if 1 or 2 fails: the same document from a second official host (govinfo vs ecfr, or the GPO bulk XML). One web search, logged, for an alternative copy of the same document. Do not substitute a commentary site.

Lab-notebook handbooks (Kanare and similar) are not planned. The notebook rule under test is the one in Part 58 (ink, date, sign, do not obscure). A separate notebook manual is included only if a search finds an official, freely fetchable primary and the Part 58 text does not already state the practice.

## Search plan

- Typed canonical URLs first: eCFR versioner `title-21` part 58 and part 11 is not in the plan unless Part 58's electronic-record sentence is too thin to compare with the contract's fetch log; govinfo package or granule for FR-1978-12-22 and FR-1976-11-19; FDA media 119267; one OECD GLP principles URL. Tool: `bin/fetch-url -o <run>/sources/ URL`. Extract with `bin/totext`.
- On block, 404, or a file that is not the named document: `bin/fetch-url` fallbacks, then one web search for an official copy of the same document. Log the query verbatim and the tool name.
- After the GLP text is saved: `rg` the 1978 extract and the current Part 58 extract for the sections the contract already names (protocol, raw data, recording, QA independence, amendments, archives) and for the phrases the contract quotes.
- Config check after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, and `~/.claude/CLAUDE.md` for a second record rule (protocol, amendment, audit, raw data, QA, fetch log) that conflicts with `research/CONTRACT.md`. `jq` keys only of `~/.claude/settings.json`. Hash `research/CONTRACT.md` and record it as a local input.

## Inclusion / exclusion

- Include: the current official Part 58; the 1978 Federal Register text of the GLP final rule, or an explicit failure; local `research/CONTRACT.md` as the primary for "what the contract says now"; local rules, skills, hooks, and settings keys as the primary for "whether a second record rule exists".
- A practice "stayed solid" only if the same requirement is in the 1978 final rule and in the current Part 58 text saved in this run. If the 1978 text is not obtained, do not claim decades of stability for that section.
- Exclude: Wikipedia and blog posts as [P]; proposing a new research contract; lessons INTEGRATION.md already marked adopted, re-litigated as new adopts; Part 11, ALCOA+, and OECD as if they were the 1978 rule. Paper lab-notebook folklore (bound books, patent witnessing) stays out unless a saved primary states it.
- The 1976 proposal is context for why the rule exists, not a second set of requirements.

## What the README must answer

Verdict up front: which GLP record practices are in both the 1978 rule and the current Part 58, how they line up with `research/CONTRACT.md`, and how many config rows are worth `adopt` (expected zero). Then `## Fit with the user's config`: each row is a GLP requirement checked against the contract, Suggested `adopt` / `test` / `skip`, Decision empty. Practices aimed at regulated labs, not at rules/skills/hooks/settings, go in one line under the table.
