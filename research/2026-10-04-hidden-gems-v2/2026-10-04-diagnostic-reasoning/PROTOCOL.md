Written: 2026-10-04T22:19:27+03:00
# Protocol: clinical diagnostic reasoning for debugging


Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Clinical diagnostic reasoning: differential diagnosis, Bayesian updating, and the cognitive-bias research by Croskerry. A method for debugging and finding root causes. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- `INTEGRATION.md` row 3.4 (a differential before a root-cause claim) was applied 2026-10-04 as one line in `~/gitClones/dotclaude/config/rules/engineering-discipline.md` §1. Carry that decision. Do not re-litigate it. Quote the live line.
- Judgments that apply clinical practice to agents are labelled inference.
- Primary papers, not blogs. [P] only from a saved copy.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-diagnostic-reasoning/sources/` (log path + sha256; exact URL in INDEX from the old INDEX, which already has URLs):

1. `PMC1122649-elstein2002.html` — Elstein & Schwartz, BMJ 2002, full text (hypothetico-deductive method, pattern recognition, Bayes, anchoring).
2. `PMC1495095-mcgee2002.html` — McGee, J Gen Intern Med 2002, full text (likelihood-ratio bedside rule).
3. `nap-21794-ch2-summary.html` and `NBK338596-nasem2015-summary.html` — NASEM 2015 summary.
4. PubMed abstracts already saved: Croskerry 2003 (`pubmed-12915363`), Croskerry 2009 (`pubmed-19638766`), Graber 2005 (`pubmed-16009864`), Ely 2011 (`pubmed-21248608`), Mamede 2010 (`pubmed-20841533`), Norman 2017 (`pubmed-27782919`), Graber 2012 (`pubmed-22543420`), Shojania 2003, Singh 2014, Newman-Toker 2019 and 2024, plus the Elstein and McGee PubMed records.

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources` so the claims that the old run left on abstracts can rest on full text where an open copy exists:

5. Croskerry 2003, Acad Med 78(8):775–780, PMID 12915363, full text (the CDR list and the debiasing proposal). PMC, publisher, or an author PDF.
6. Croskerry, "Cognitive forcing strategies in clinical decisionmaking", Ann Emerg Med 2003, PMID 12514691, if an open copy exists. The old run marked the term [U].
7. Graber, Franklin & Gordon 2005, Arch Intern Med, PMID 16009864, full text (premature closure as the most common cognitive factor).
8. Norman et al. 2017, Acad Med, PMID 27782919, full text (bias-awareness training vs knowledge).
9. Ely, Graber & Croskerry 2011, Acad Med, PMID 21248608, full text (the three checklists; "not rigorously evaluated").
10. Mamede et al. 2010, JAMA, PMID 20841533, full text (availability bias and reflection), if open.
11. A Bayesian or differential-diagnosis primary that is older than the 2002 reviews, if reachable without a blog: Ledley & Lusted, Science 1959, "Reasoning foundations of medical diagnosis", or Kassirer, "Diagnostic reasoning", Ann Intern Med 1989. If neither is reachable, Elstein & Schwartz 2002 and McGee 2002 (already full text) are the Bayesian and differential sources.

Gap fillers only if the above fail: one open PDF of the same paper, logged as a mirror. Do not substitute a blog.

## Search plan

- Typed canonical URLs first (PMC, PubMed, NAP, DOI landing pages). On block or 404: `bin/fetch-url` fallbacks, then one web search per missing paper for an open copy of the same document; log the query verbatim with the tool name.
- Extract new PDFs and HTML with `/home/sagi/gitClones/assay/bin/totext`.
- Local discovery after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for differential, root cause, premature closure, likelihood, base rate, checklist, debias, can't-miss, and reflection.

## Inclusion / exclusion

- Include: full text of Croskerry where obtained; Elstein & Schwartz 2002 and McGee 2002 as the differential and Bayesian primaries already in hand; Graber 2005, Norman 2017, and Ely 2011 as the evidence on what reduces error; local config files as primary for "what the config does now".
- An abstract is included only when the full text was not obtained, and claims from it stay limited to what the abstract says.
- Exclude: Wikipedia and blogs as [P]; agent-analogue claims presented as clinical findings; re-deciding INTEGRATION.md row 3.4.
- A practice "stayed solid for decades" only if a primary from the 1970s–1990s and a post-2000 primary state the same rule. If the earlier primary was not obtained, say so and do not claim decades of stability from the later review alone.

## What the README must answer

Verdict up front: which practices have primary evidence and have stayed in use, and how many config rows are worth `adopt` (may be zero, because row 3.4 was applied on 2026-10-04). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Practices aimed at other audiences go in one line under the table.
