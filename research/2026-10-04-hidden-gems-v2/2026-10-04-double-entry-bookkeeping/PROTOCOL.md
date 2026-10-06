Written: 2026-10-04T22:39:58+03:00
# Protocol: double-entry bookkeeping and agent action logs

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Double-entry bookkeeping (Pacioli 1494): append-only ledgers, built-in balance checks, audit trails. The ancestor of event sourcing, and a model for logging agent actions. Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- Carry `research/2026-10-03-hidden-gems/INTEGRATION.md`: this topic is listed under "Not about your config" as agent-action infrastructure. Do not re-litigate that. A lesson becomes a config row only if a live rule, skill, hook, or setting would actually change.
- The append-only feedback ledger may already cover the logging half. Quote `~/gitClones/dotclaude/feedback/LEDGER.md` and the retro skill if they do. Do not propose that ledger again.
- Judgments that apply bookkeeping to agents are labelled inference.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-double-entry-bookkeeping/sources/` when the file is on disk (the folder may be gitignored; `ls` it). Log path + sha256. Record the exact URL in INDEX from the old INDEX, looked up again if that row has no exact download URL:

1. `ancientdoubleent00geijuoft_djvu.txt` — John B. Geijsbeek, *Ancient Double-Entry Bookkeeping* (Denver, 1914), English translation of Pacioli's *Particularis de computis et scripturis* (*Summa*, Venice 1494). Old URL: https://archive.org/details/ancientdoubleent00geijuoft
2. `genoa-1340-decomputis.pdf` — Kuter, Gurskaya, Gurskii, *De Computis* 22(1), 2025, doi 10.26784/issn.1886-1881.22.1.11927. Historical context only (Genoa 1340 is not the first ledger).
3. `CIDR15_Paper16.pdf` — Pat Helland, "Immutability Changes Everything", CIDR 2015. https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf
4. `EventSourcing.html` — Martin Fowler, "Event Sourcing", 12 Dec 2005. https://martinfowler.com/eaaDev/EventSourcing.html
5. `git-revert.html` — git-revert documentation. https://git-scm.com/docs/git-revert . Use only if a reversal-versus-erasure descendant is cited.

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources` whatever is missing, plus one later accounting primary that restates the same practices:

6. A Pacioli primary if the 1914 file is missing or unreadable: the Geijsbeek download (djvu text or PDF) from archive.org, or another scholarly edition or translation of the 1494 tract that can be saved.
7. One event-sourcing primary if the ancestor claim is made: Fowler 2005, and Helland 2015 if the "accountants don't use erasers" sentence is cited. One of the two is enough for the ancestor claim; both if both sentences are used.
8. One post-1950 accounting or audit primary that still states at least two of: equal debit and credit, correction by a new entry rather than erasure, a trial balance or equivalent whole-book check. Search for an open standard or manual (IAS 8, a national bookkeeping instruction, or a society handbook). If it is paywalled or 404, log the failure and do not treat a snippet as [P].

Gap fillers only if the above fail: a second archive.org copy of Geijsbeek, or a university mirror of the same edition, logged as a mirror. PostgreSQL WAL and Pro Git were named in the 2026-10-03 README and were not saved there; fetch them only if a durability or content-address claim is kept. Amazon QLDB was 404 in that run; do not rest a [P] claim on it. Retry once only to confirm.

## Search plan

- Local inventory first: list the 2026-10-03 `sources/` directory and sha256 any file copied.
- Typed canonical URLs next (`archive.org`, the DOI, `cidrdb.org`, `martinfowler.com`). On block or 404: `bin/fetch-url` fallbacks, then one web search for an alternative copy of the same document; log the query verbatim with the tool name.
- One web search for the post-1950 accounting primary (tool name logged), then one fetch of the chosen URL.
- `bin/totext` on each saved PDF or HTML that a [P] quote will come from.
- Local config after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for append-only, ledger, journal, trial balance, debit, credit, reversal, audit trail, and event sourcing. Read `~/gitClones/dotclaude/feedback/LEDGER.md`, `config/skills/retro/SKILL.md`, and `config/hooks/feedback-surface.sh`.

## Inclusion / exclusion

- Include: a saved translation or scholarly edition of the 1494 tract; one event-sourcing primary if the ancestor sentence is used; a later restatement of the bookkeeping rules if one can be saved; local config files as primary for "what the config does now."
- Exclude: Wikipedia and blog posts as [P]; agent-analogue claims presented as Pacioli; re-deciding the feedback ledger or the INTEGRATION line that this topic is agent-action infrastructure; QLDB feature claims without a saved page; practices that only a database, a ledger product, or a multi-person audit team can carry, except as one line under the fit table.
- A practice "stayed solid" only if the same rule is in the Pacioli translation and in a source at least several decades later. If that later source was not obtained, say so and do not claim the accounting profession still states it.

## What the README must answer

Verdict up front: which practices are still in the primary texts, and how many config rows are worth `adopt` (may be zero). Then a `## Fit with the user's config` table: Lesson, Evidence, Config now (quote `file:line` or "not present" plus the `rg` command), Suggested (`adopt` / `test` / `skip`), Cost, Decision (empty). Infrastructure this config does not have goes in one line under the table.
