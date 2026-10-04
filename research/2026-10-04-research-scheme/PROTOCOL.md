# Protocol: research scheme (template vs contract vs free form)

**Written:** 2026-10-04T12:39:09+03:00 (before any web fetching; local repo files were read first to frame the plan)
**Author:** Claude Opus 5.5 (model id claude-opus-5-5), subagent run, effort level as set by caller (low/"10" reasoning budget, not user-visible), invoked by the parent agent with a written brief (no /research skill invocation).
**Rule:** this file is not edited after creation. Plan changes go to README.md "Amendments".

## Question

Should every research note in `~/gitClones/assay/research/` share one structure (fixed template), a minimal required contract with a free body, or stay fully free form, so findings are cohesive, comparable, professional and reproducible, without forcing claims into slots or misleading? Deliverable: recommendation, a draft template/contract if one wins, and where it should live (global `~/.claude/skills/research/` vs this repo).

Hard requirement: whatever wins must make runs reproducible (question/prompt; date, model, effort, skill version; queries; URLs + access dates + failures; selection criteria; sources copies + INDEX; scripts; for trials: prompts/inputs, rubric, repeats).

## Planned sources (primary, in priority order)

1. PRISMA 2020 statement, Page et al., BMJ 2021;372:n71 (bmj.com or PMC) + checklist (prisma-statement.org).
2. PRISMA-S (Rethlefsen et al. 2021, Systematic Reviews 10:39), search reporting extension.
3. Cochrane Handbook ch. III (reporting) and/or MECIR standards (reporting/conduct).
4. Sollaci & Pereira 2004, "The IMRAD structure: a fifty-year survey", J Med Libr Assoc 92(3):364 (PMC).
5. Nygard 2011, "Documenting Architecture Decisions" (cognitect.com blog).
6. MADR template (adr.github.io/madr, GitHub repo).
7. ICD 203 Analytic Standards (dni.gov PDF).
8. OECD GLP Principles No. 1, ENV/MC/CHEM(98)17 (oecd.org; previous run failed to fetch it).
9. Optional: COS/OSF Registered Reports / preregistration docs; ACM Artifact Review and Badging (v1.1).

## Search plan

- Go direct to known canonical URLs first; if a URL fails, WebSearch "<title> pdf" restricted to the owning domain; then `bin/fetch-url` (honest UA → browser UA → Wayback).
- Every attempt is logged in `fetch-log.md` (URL, access date, result).

## Local evidence plan

- Count which top-level sections (Question, Method, Verdict, Comparison, Body, Top lessons, Unverified/caveats, Amendments, Reproduce, Sources) appear in each `research/*/README.md` (rg over headings), by batch (pre-10-03 vs 10-03).
- Read a sample (glp, legal-drafting, cybernetics, asd-ste100, graphify-vs-zg, research-skill-vs-prompt) for cases where the shared format helped or hurt (forced "Top lessons", verdict confidence vs markers).
- Script saved in run folder.

## Inclusion criteria

- Keep: the issuing body's own text (journal article, official handbook, agency PDF, author's original blog post, official template repo). Secondary summaries only to locate primaries, marked [S].
- Drop: blog commentary about the standards, unless no primary reachable (then [S] and noted).
- A claim is [P] only if read in a saved copy here; cite section/page/item number.

## Planned output

README.md (Question / Method / Verdict / comparison table / body / measured consistency / recommendation / where it lives + enforcement / Reproduce / Top lessons / Unverified / Amendments), TEMPLATE.md if a template or contract wins, fetch-log.md, sources/ + sources/INDEX.md, scripts/.
