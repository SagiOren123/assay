Written: 2026-10-04T22:08:09+03:00
# Protocol: expert systems (MYCIN, XCON, Cyc) and rules files

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Expert systems of the 1970s–80s (MYCIN, XCON, Cyc). Why they failed (the knowledge-capture bottleneck, brittleness), and which lessons carry over to rules files, skills and agent memory. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- Carry `research/2026-10-03-hidden-gems/INTEGRATION.md` and do not re-litigate: one-line reason when next editing a rule is adopt-later (cluster 2.3); scope each rule (2.4) and one home per rule (2.5) are skip; budget and prune the rule base (2.9) is skip for now; stop-and-ask (3.3) is skip because `engineering-discipline` already says it. Other lessons that INTEGRATION already decided (precedence line 2.1 skip the line; regression-test 2.7 test later; failure-evidence 3.1 skip) are carried the same way.
- Judgments that apply expert-system practice to agents are labelled inference.
- Do not treat "they failed" as given. A failure claim needs a primary that says the system was abandoned, not deployed, or broken by maintenance. A commercial success with a maintenance crisis is reported as that.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-expert-systems-lessons/sources/` (log path + sha256; record the exact URL in INDEX, looked up because the old INDEX says the URL was not recorded):

1. `feigenbaum-1977-ijcai.pdf` — Feigenbaum, "The Art of Artificial Intelligence", IJCAI 1977. Knowledge-over-method and the acquisition bottleneck.
2. `Chapter-31.pdf` — Yu et al., MYCIN evaluation, ch. 31 of Buchanan & Shortliffe 1984 (reprint of the 1979 JAMA paper).
3. `Chapter-36.pdf` — Buchanan & Shortliffe, "Major Lessons from This Work", ch. 36, 1984. Deployment gap, WHY/HOW, acquisition as bottleneck.
4. `Contents.pdf` — front matter of the same book, for citation context only.
5. `Bachant-McDermott-1984-R1-Revisited.pdf` — Bachant & McDermott, "R1 Revisited", AI Magazine 1984. Maintenance load, "never done".
6. `AAAI87-148.pdf` — Soloway, Bachant & Jensen, AAAI 1987. Rule-base decay, RIME.
7. `Barker-OConnor-1989-XCON-CACM.pdf` — Barker & O'Connor, CACM 1989. Returns, churn, release discipline.
8. `Forgy-1981-OPS5-manual.pdf` — Forgy, OPS5 User's Manual, CMU 1981. Conflict resolution (LEX/MEA).
9. `bpg642.pdf` — CLIPS Basic Programming Guide 6.4.2. Whether explicit salience and modules are still the documented practice.
10. `Lenat-1995.pdf` — Lenat, "CYC: A Large-Scale Investment in Knowledge Infrastructure", CACM Nov 1995.
11. `someneed.pdf` — McCarthy, "Some Expert Systems Need Common Sense", 1984. Brittleness.

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources` only for gaps the copies do not cover, or to pin an exact URL when the basename is not already present:

12. A post-1995 primary on what happened to Cyc (Lenat or Cycorp), if a free full text is reachable. If not, the post-1995 outcome stays unverified.
13. A primary on XCON after 1989 (retirement or continued use), if reachable. If not, do not claim XCON "failed" past the 1989 maintenance account.
14. The JAMA 1979 original only if a free copy is reachable. Otherwise the Buchanan & Shortliffe reprint is the primary, and the journal pagination stays secondary.

Gap fillers only if a named document 1–11 is missing or unreadable: one alternative copy of that same document, logged as a mirror.

## Search plan

- After PROTOCOL.md is written: copy the eleven PDFs, hash them, then web-search the exact URL of each (tool name logged). Typed canonical URLs first (ijcai.org, aaai.org, clipsrules.net, stanford.edu / jmc.stanford.edu, acm.org, the MYCIN-book host named on the PDF). On block or 404: `bin/fetch-url` fallbacks, then one search for an alternative copy of the same document.
- `bin/totext` on each PDF a [P] claim will cite. For the long CLIPS guide and the scanned OPS5 manual, extract and search the extract; do not claim a section that the extract does not show.
- Local discovery after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for precedence, one-line reasons, scope, single source, prune/budget, stop-and-ask, salience/conflict, and failure evidence.

## Inclusion / exclusion

- Include: primaries written by the system builders or the engine authors (Feigenbaum, Buchanan & Shortliffe, Bachant & McDermott, Soloway et al., Barker & O'Connor, Forgy, the CLIPS guide, Lenat, McCarthy); the user's live config files as primary for "what the config does now".
- Exclude: Wikipedia, blog posts, and textbook retellings as [P] for why MYCIN, XCON, or Cyc failed. A practice "stayed solid for decades" only if an early primary (1977–1989) and a later primary (1995 or the current CLIPS guide) state the same practice. If the later source was not obtained, say so and do not claim decades of stability.
- Exclude re-deciding the INTEGRATION rows named under Constraints.
- DENDRAL and PROSPECTOR are out of the question. Do not fetch them. Feigenbaum 1977 may mention DENDRAL; cite that only as his evidence for the bottleneck, not as a DENDRAL case study.

## What the README must answer

Verdict up front: which practices are still evidenced across decades, and how many config rows are worth `adopt` (may be zero). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Practices aimed at other audiences go in one line under the table.
