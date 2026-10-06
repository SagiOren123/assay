Written: 2026-10-04T22:20:01+03:00
# Protocol: pre-web technical writing (IBM, Bell Labs, Carroll)


Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

The craft of technical writing before the web. IBM's style guides, Bell Labs' writing programs and minimalism in manuals (Carroll, 1990). Aimed at docs and prompts. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- Carry, and do not re-litigate, these `INTEGRATION.md` cluster 2 decisions if the same lesson comes up: 2.3 a one-line reason when next editing a rule (adopt, no bulk rewrite); 2.6 skill descriptions already say when (no change); 2.5 one home per rule, already in `single-source-of-truth` (skip); 2.8 staged rollout (skip, personal setup). 2.7 (regression-test / eval, suggested test) is the same lesson as the old run's "measure outcomes" if the evidence still supports it; carry the suggestion and say so.
- Judgments that apply the craft to agents or to this config are labelled inference.
- Do not save a pirated full text of a book. A publisher page, a legal excerpt, or a library landing page that is not the work itself is [S] and is not quoted as [P].

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-pre-web-technical-writing/sources/` (log path + sha256; URLs are already exact in that run's `sources/INDEX.md`):

1. `bstj62-6-1891-macdonald-wwb-rationale.txt` — N. H. MacDonald, BSTJ 62(6), 1983, Writer's Workbench rationale (Bell Labs primary).
2. `bstj62-6-1909-gingrich-wwb-field-study.txt` — P. S. Gingrich, BSTJ 62(6), 1983, WWB field study (Bell Labs primary).
3. `kincaid-1975-ucf.pdf` — Kincaid et al., Navy RBR 8-75, 1975 (readability formulas; population calibration).
4. `Williams-Farkas-MinimalismReconsidered.pdf` — Williams & Farkas, SIGCHI Bulletin 24(2), 1992 (critique of guided exploration).
5. `man-pages.7.html` — Linux man-pages(7), man7.org.
6. `mdoc.7.html` — OpenBSD mdoc(7).
7. `unix-1st-cat.1.html` — Unix First Edition cat(I), 1971, cat-v.org.
8. `wwb.1.html` — wwb(1), cat-v.org.

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`, then `bin/totext` on PDFs:

9. Carroll 1990, *The Nurnberg Funnel* (MIT Press), or a Carroll-authored chapter/paper that states the minimalist principles if the book itself is not legally obtainable. This is the named primary the old run did not read.
10. Carroll, Smith-Kerker, Ford & Mazur-Rimetz, "The Minimal Manual", *Human–Computer Interaction* 3(2), 1987–88, if an open copy exists (the old run had the abstract only).
11. An IBM primary: *Developing Quality Technical Information* (Hargis et al. / Carey et al.) or *The IBM Style Guide* (DeRespinis et al.), or the public IBM Style site if it states task orientation, completeness, and retrievability in IBM's own words. A publisher table of contents alone stays [S].
12. van der Meij & Carroll, principles of minimalist instruction (1995 *Technical Communication*, or the 1998 chapter), if an open copy exists.
13. A second Bell Labs writing-program primary only if it is the program itself (a Bell Labs writing guide or course text), not another WWB paper. The two BSTJ papers already satisfy "a Bell Labs primary".

Gap fillers only if 9–12 fail: one web search each for an alternative legal copy of the same document; log the query. Do not substitute a blog summary for a missing primary.

## Search plan

- After this file is written: copy the eight old files, hash them, then search. Tool for web search: Cursor WebSearch. Queries to log verbatim, aimed at open copies: Carroll 1990 *Nurnberg Funnel* PDF; "The Minimal Manual" Carroll 1987 PDF; IBM *Developing Quality Technical Information* or IBM Style task orientation; van der Meij Carroll minimalist principles PDF.
- Typed canonical URLs next (MIT Press, IBM docs style, author faculty pages, the URLs already in the old INDEX). On block or 404: `bin/fetch-url` fallbacks (browser UA, Wayback), then one alternative-copy search.
- Local discovery after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, and `~/.claude/CLAUDE.md`, for description-when, one-line reason, single home / source of truth, error recovery, task steps, readability/Flesch, and hook-output length. `jq` keys only of `~/.claude/settings.json`.

## Inclusion / exclusion

- Include: a Carroll primary that states minimalist principles (1990 book if obtained, otherwise the closest Carroll paper this run actually saves); the 1983 Bell Labs BSTJ papers; an IBM primary if obtained; Williams & Farkas 1992 as the published critique; man-page texts from 1971 and a current page as the convention that is still in force; Kincaid 1975 for the formula's own stated population; local config files as primary for "what the config does now".
- Exclude: Wikipedia, publisher blurbs, and blogs as [P]; a pirated book; agent-analogue claims presented as what Carroll, IBM, or Bell Labs wrote; re-deciding INTEGRATION rows 2.3, 2.5, 2.6, and 2.8.
- A practice "stayed solid" only if the same rule is in a saved pre-1995 primary and in a later saved primary or in a convention still stated by a current primary (man-pages(7) or a current IBM style page). If the later or the 1990 text was not obtained, say so and do not claim decades of stability for that rule.

## What the README must answer

Verdict up front: which practices are still in the primary texts, with confidence, and how many config rows are worth `adopt` (may be zero). Then `## Fit with the user's config`: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Practices aimed at other audiences go in one line under the table.
