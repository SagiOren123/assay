Written: 2026-10-04T22:20:10+03:00
# Protocol: cybernetics, requisite variety, and the Viable System Model

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Cybernetics: Ashby's law of requisite variety (1956) and Beer's Viable System Model. Theory for how agent teams are organised and what a supervisor must handle. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- Carry, do not re-litigate: the cybernetics lessons that became the feedback loop (`/retro`, the SessionStart notice, the append-only ledger) are already adopted (`research/2026-10-03-hidden-gems/INTEGRATION.md`, "Already adopted from this batch"). Quote the live skill, hook, and ledger. Do not propose that loop again.
- Judgments that apply the theory to agents are labelled inference. Theory aimed at large organisations is one line under the config table, not a row.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-cybernetics/sources/` (log path + sha256; record the exact URL in INDEX):

1. Ashby, *An Introduction to Cybernetics* (1956), Principia Cybernetica electronic edition — `IntroCyb.pdf` and/or `IntroCyb.txt`. Old URL: `http://pespmc1.vub.ac.be/books/IntroCyb.pdf`.
2. Conant & Ashby, "Every Good Regulator of a System Must Be a Model of That System", *Int. J. Systems Sci.* 1(2):89–97, 1970 — `Conant_Ashby.pdf` if the file is still on disk. Old URL: `http://pespmc1.vub.ac.be/books/Conant_Ashby.pdf`.
3. Beer, "Cybernetics of National Development Evolved from Work in Chile", Zaheer lecture, 5 Dec 1974 — `beer-cybernetics-national-development_djvu.txt`. Old URL: `https://archive.org/details/CyberneticsOfNationalDevelopment-StaffordBeer`.

Fetch with `bin/fetch-url -o <run>/sources/` if missing or if the copy is extract-only:

4. Ashby 1956, the chapter that states the law of requisite variety, if the PDF is not in the old folder (same Principia URL, then an archive.org copy of the 1956 book).
5. A Beer primary that states the Viable System Model (Systems 1–5, recursion, autonomy), if the 1974 lecture does not. First try Beer's own paper "The Viable System Model: Its Provenance, Development, Methodology and Pathology" (*J. Operational Research Society*, 1984). If that is paywalled, one alternative of the same paper (author PDF or a publisher open copy). Do not substitute a textbook summary for [P].
6. Conant & Ashby 1970 only if the old PDF is missing and a copy of that paper is reachable. If not, the good-regulator claim stays out of [P].

Not planned: Wiener 1948 full text, *Design for a Brain*, von Foerster. Those were [U] in the 2026-10-03 run and are outside the question's two named works unless a fetched Beer or Ashby page quotes them.

## Search plan

- Confirm which old files exist (`fd` / `sha256sum`) before any network fetch.
- Typed canonical URLs first. On block, 404, or skip-because-present: `bin/fetch-url` fallbacks, then one web search per missing document for an alternative copy of the same work; log the query verbatim with the tool name.
- Extract new PDFs with `bin/totext`. Locate requisite variety and the VSM statements with `rg` on the extracts.
- Local config after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, and `~/.claude/CLAUDE.md`. `jq` keys only of `~/.claude/settings.json`. Read and quote `config/skills/retro/SKILL.md`, `config/hooks/feedback-surface.sh`, and the header of `feedback/LEDGER.md`.

## Inclusion / exclusion

- Include: Ashby's 1956 statement of requisite variety (saved copy); a Beer primary for the Viable System Model (the 1974 lecture for what it actually says, plus a VSM statement of Systems 1–5 if obtained); Conant & Ashby 1970 only with a saved copy; local config files as primary for "what the config does now".
- Exclude: Wikipedia, blogs, and textbook restatements as [P]; agent-analogue claims presented as Ashby's or Beer's results; proposing the feedback loop again; VSM five-system detail without a saved Beer page.
- A practice "stayed solid" only if the same claim is in a saved primary and is still the claim a later saved primary (Beer after Ashby, or Beer 1974 and a later Beer VSM paper) treats as standing. If the later paper was not obtained, say so and do not claim decades of restatement.

## What the README must answer

Verdict up front: which practices have stayed solid, the primary evidence, confidence, and how many config rows are worth `adopt` (may be zero, because the feedback loop is already adopted). Then `## Fit with the user's config`: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). One line under the table for theory aimed at large organisations.
