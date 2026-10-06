Written: 2026-10-04T22:20:09+03:00
# Protocol: old-school knowledge management and the config

Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1. Type: mixed (literature + check of local config). Not an A/B trial; Part C does not apply.

## Question (verbatim)

Old-school knowledge management. Zettelkasten, Bush's Memex (1945), Engelbart's 1962 report and IBM's knowledge-transfer practices. Agent memory and the user's Obsidian vault (`save-session` writes to `~/gitClones/codex/`). Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

## Constraints

- Write only inside this run folder. Do not edit the parent README, TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, the Obsidian vault, dotclaude, or `~/.claude`. No git commands. Use `rg` and `fd`.
- Config check is read-only. `~/.claude/settings.json` via `jq` for keys only; never copy values that look like secrets.
- Carry from `research/2026-10-03-hidden-gems/INTEGRATION.md`: knowledge-management lessons 6–7 were already adopted as the feedback loop (`/retro`, SessionStart notice, append-only ledger). Do not re-litigate that loop. Lessons 1–5 are about the Obsidian vault and were left for a separate review. Vault-only practices that would not change rules, skills, hooks, or settings go in one line under the fit table, not as rows. The vault may be read only, and only if a lesson is about it.
- If `feedback/LEDGER.md` exists, read it hashed and do not copy secrets.
- Judgments that apply these practices to agents are labelled inference.

## Planned sources

Reuse by copy from `research/2026-10-03-hidden-gems/2026-10-03-knowledge-management/sources/` when the file is on disk (log path + sha256; record the exact URL in INDEX; the old INDEX's "unknown" cells must be replaced or the file dropped):

1. Luhmann, "Communicating with Slip Boxes" (English trans. of the 1981 essay), if the old HTML is present; else fetch https://luhmann.surge.sh/communicating-with-slip-boxes
2. Bush, "As We May Think", *The Atlantic*, July 1945, if the old HTML is present; else fetch the Atlantic URL (Wayback if the live page blocks).
3. Engelbart, "Augmenting Human Intellect: A Conceptual Framework" (SRI, 1962; AUGMENT 3906), if the old HTML is present; else fetch https://dougengelbart.org/pubs/augment-3906.html
4. Bielefeld Luhmann-Archiv project folder, only if the old PDF is present and a exact URL can be stated; otherwise do not invent a URL.
5. Wenger-Trayner "Introduction to communities of practice" and GAO-02-195 and the Storey & Barnett abstract, only if present on disk. They are context from the old run. They are not the question's named primaries. Use them as [S] or drop them if they do not change a claim about the named sources.

Fetch with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources` if missing:

6. Bush 1945, full article text.
7. Engelbart 1962, the institute HTML or a PDF of the same report.
8. Luhmann 1981 essay (English translation, and the German original if an open copy is reachable).
9. An IBM first-party or IBM Systems Journal primary on knowledge transfer or communities of practice (Lesser & Storck 2001, *IBM Systems Journal* 40(4), or an IBM publication that states the practice). If paywalled, log the block and do not treat a snippet as [P].

Gap fillers only if the above fail: a named mirror of the same document (Wayback, Internet Archive), logged as a mirror of that edition.

## Search plan

- Typed canonical URLs first (Atlantic, dougengelbart.org, luhmann.surge.sh, IBM / IEEE for the Systems Journal paper). On block or 404: `bin/fetch-url` fallbacks, then one web search per missing document for an alternative copy of the same text; log the query verbatim with the tool name.
- One web search for IBM's own statement of its knowledge-transfer or community-of-practice practice, query recorded verbatim.
- Local discovery after the sources are in: `rg` over `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md` (especially `save-session` and `retro`), `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json`, for the feedback loop already adopted (retro, SessionStart, ledger) and for any other practice that would change those files. Vault reads, if any, are read-only and hashed.

## Inclusion / exclusion

- Include: Luhmann's own account of the slip box; Bush 1945; Engelbart 1962; at least one IBM primary on knowledge transfer if obtainable. Local config files are primary for "what the config does now".
- A practice "stayed solid" only if the same rule is in at least two of those primaries, or in one early primary and restated by the same author or the institution that keeps the work, with the dates shown. If a later or IBM primary was not obtained, say so and do not claim that source.
- Exclude: Wikipedia and blogs as [P]; agent-analogue claims presented as what Bush, Luhmann, Engelbart, or IBM wrote; re-deciding the feedback loop (lessons 6–7); turning vault-only lessons 1–5 into config rows.
- The English Luhmann file is [P] for the words on that page and [S] for fidelity to the 1981 German print unless the German is also saved.

## What the README must answer

Verdict up front, with confidence: which practices stayed solid, the primary evidence, and how many config rows are worth `adopt` (may be zero). Then `## Fit with the user's config`:

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |

Config now quotes `file:line` or says not-present plus the `rg` command. Suggested is adopt, test, or skip. Decision stays empty. Vault-only practices sit in one line under the table.
