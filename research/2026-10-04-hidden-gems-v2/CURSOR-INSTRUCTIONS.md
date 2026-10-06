# Instructions for Cursor: re-research the hidden-gems topics

You are redoing 19 research runs from `research/2026-10-03-hidden-gems/`, one at a time, under this repo's research contract. The old runs stay untouched; you write new ones in **this folder** (`research/2026-10-04-hidden-gems-v2/`).

Repo root: `/home/sagi/gitClones/assay`. Before the first run, read in full: `CLAUDE.md`, `README.md`, `research/CONTRACT.md`. Use `research/2026-10-04-state-machine-mindset/` as the worked example of a finished run (PROTOCOL.md, fetch-log.md, sources/INDEX.md, README.md).

## Why redo them

The old runs predate the contract: no protocol before fetching, no fetch log, some sources without exact URLs, no QA. Worse, each ended with 9–13 "Top lessons" that were never checked against the user's actual setup. The user wants to know **which of these practices to bring into their Claude Code config**, not a list of analogies. `research/2026-10-03-hidden-gems/INTEGRATION.md` did that check once, by hand, for 23 lessons; read it, because its format is what each new run must end with.

## One run = one topic

Do **one topic per Cursor session**, in the order below, and stop after each run so the user can look at it. Don't batch several topics into one session.

For topic `<slug>` create `research/2026-10-04-hidden-gems-v2/<YYYY-MM-DD>-<slug>/` (date = the day you run it) and follow the contract:

1. **`PROTOCOL.md` first**, in one shell command that stamps the time: `printf 'Written: %s\n' "$(date -Iseconds)"` as part of creating the file. Never type the time by hand; never edit the file after the first fetch. It holds: the question (verbatim, below), planned sources, search plan, inclusion/exclusion criteria.
2. **`fetch-log.md`** as you go, times from `date -Iseconds`: every URL tried (method, result), every search query, every local file read (path + sha256).
3. **`sources/` + `sources/INDEX.md`**: fetch with `bin/fetch-url -o <run>/sources/ URL` (see `bin/fetch-url --help`); extract text with `bin/totext` (`--ocr` for scans). **Reuse the old run's saved sources** where they hold the primary document: copy from `research/2026-10-03-hidden-gems/2026-10-03-<slug>/sources/`, log the copy (path + sha256), and record the exact URL in INDEX (look it up if the old INDEX lacks one).
4. **`README.md`** with the contract header (A2) and elements (A3). Use:
   - `Run by: Cursor (<model name>), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`
   - `Contract: v0.1`
   - `Type: mixed` (literature + check of local config files)
   - Evidence markers on every claim: **[P]** only if you read it in a saved copy (cite page/section, or `file:line` of the `.txt` extract), **[S]** secondary, **[U]** memory/unverified. Applying a practice to agents is **inference**: label it.
5. **Config check (the part that matters).** End the README with a section `## Fit with the user's config`, a table in the format of `INTEGRATION.md`:

   | # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
   |---|---|---|---|---|---|---|

   - **Config now** must be checked against the live files and **quote them** (`file:line` + a few words), or say "not present" with the search you ran (`rg` command). Files: `~/gitClones/dotclaude/config/rules/*.md`, `~/gitClones/dotclaude/config/skills/*/SKILL.md`, `~/gitClones/dotclaude/config/hooks/`, `~/.claude/CLAUDE.md`, and `~/.claude/settings.json` (read with `jq` for keys only; **never copy values that look like secrets**).
   - **Suggested:** `adopt` / `test` / `skip`, with one line why. If `INTEGRATION.md` already has a decision for the same lesson, carry it over and say so; don't re-litigate it.
   - **Decision:** leave empty. The user fills it in.
   - Keep the table to the lessons that could change the config. Practices that only apply to other audiences (protocol designers, teams, large orgs) go in one line under the table, not as rows.
6. **Verdict up front** with confidence: in one or two sentences, what this practice teaches and how many rows are worth adopting (can be zero).
7. **Reproduce**, **Relation to earlier runs** (always link the old run `../../2026-10-03-hidden-gems/2026-10-03-<slug>/` and say what changed), empty **Amendments**. No QA statement (a different agent writes it later).
8. Run `bin/check-run research/2026-10-04-hidden-gems-v2/<run>` until it prints `ok`, then set `Status: review` (never `done`: only the user sets that after reading the run).

**Write only inside your run folder.** Don't edit TASKS.md, RUNS.md, CLAUDE.md, the contract, the old runs, dotclaude or `~/.claude`. No git commands. Use `rg`, not grep; `fd`, not find.

**When you finish a run, report:** `Result: done | partial | blocked`, the verdict, the number of `adopt` rows, sources you couldn't get, and `check-run` output.

## The topics, in order

The question for every run (verbatim in its PROTOCOL.md):

> **<Topic text below>.** Which practices from this field have stayed solid for decades, what is the primary evidence for them, and which of them fit the user's Claude Code config (rules, skills, hooks, settings) as it is today?

Origin: topics #2–#20 of the user's list (2026-10-03). Order: most relevant to the config first (from `INTEGRATION.md`). Batch 3 is optional; ask the user before starting it.

### Batch 1: likely to change the config

| # | Slug | Topic text |
|---|---|---|
| 1 | `completed-staff-work` | Military doctrine on delegation and staff work. Completed staff work (1942), the military decision-making process and wargaming. A model for how a subagent should hand back a finished product. |
| 2 | `agent-communication` | Grice's maxims (1975) and speech-act theory: the rules of cooperative conversation, plus KQML/FIPA-ACL, the agent message languages built on them in the 1990s. |
| 3 | `classic-multi-agent` | Blackboard architecture (Hearsay-II, 1970s) and other multi-agent coordination from classic AI. Includes contract-net (1980) and BDI agents, the closest ancestors of today's orchestrator and subagent setups. |
| 4 | `legal-drafting` | Legal drafting. How contracts and statutes achieve precision (defined terms, rules of construction). Relevant because prompts and specs are also documents meant to be read without ambiguity. |
| 5 | `expert-systems-lessons` | Expert systems of the 1970s–80s (MYCIN, XCON, Cyc). Why they failed (the knowledge-capture bottleneck, brittleness), and which lessons carry over to rules files, skills and agent memory. |
| 6 | `automation-human-factors` | Human factors of automation. Bainbridge's Ironies of Automation (1983), automation complacency, mode confusion and Sheridan's levels of automation. Human-in-the-loop design for AI agents. |
| 7 | `capability-security` | Capability-based security (KeyKOS 1980s, object-capabilities, the E language): "authority comes from what you were handed". A model for agent permissions and sandboxing. |

### Batch 2: possibly relevant

| # | Slug | Topic text |
|---|---|---|
| 8 | `diagnostic-reasoning` | Clinical diagnostic reasoning: differential diagnosis, Bayesian updating, and the cognitive-bias research by Croskerry. A method for debugging and finding root causes. |
| 9 | `cognitive-apprenticeship` | Cognitive apprenticeship (Collins, Brown & Newman 1989): modelling, coaching, then gradually withdrawing help. How skills and examples should teach an agent. (Note: `research/2026-10-04-scaffold-fading-py-rules/` already tested fading on one skill.) |
| 10 | `pre-web-technical-writing` | The craft of technical writing before the web. IBM's style guides, Bell Labs' writing programs and minimalism in manuals (Carroll, 1990). Aimed at docs and prompts. |
| 11 | `knowledge-management` | Old-school knowledge management. Zettelkasten, Bush's Memex (1945), Engelbart's 1962 report and IBM's knowledge-transfer practices. Agent memory and the user's Obsidian vault (`save-session` writes to `~/gitClones/codex/`). |
| 12 | `controlled-vocabularies` | Library science and controlled vocabularies. Thesauri (ISO 25964), faceted classification and the Dewey/LCSH subject systems. Tagging, retrieval and naming in agent memory, RAG, and the Obsidian vault. |
| 13 | `cybernetics` | Cybernetics: Ashby's law of requisite variety (1956) and Beer's Viable System Model. Theory for how agent teams are organised and what a supervisor must handle. |
| 14 | `glp-lab-notebooks` | Good Laboratory Practice (FDA 1978) and lab notebooks: rules for records you can reproduce and audit. (Already adopted as `research/CONTRACT.md`; check the contract against GLP rather than proposing it again.) |

### Batch 3: optional (mostly not about the config; ask first)

| # | Slug | Topic text |
|---|---|---|
| 15 | `formal-methods-revival` | Old formal-methods tools that became cheap again. Model checking (SPIN, Alloy), property-based testing (QuickCheck, 1999) and Hoare-style contracts. LLMs now write the specs. |
| 16 | `telecom-reliability` | Telecom reliability engineering. Bell Labs' five nines, SS7 signalling, ITU-T SDL state machines and protocol conformance testing. Protocols between agents, such as MCP. |
| 17 | `double-entry-bookkeeping` | Double-entry bookkeeping (Pacioli 1494): append-only ledgers, built-in balance checks, audit trails. The ancestor of event sourcing, and a model for logging agent actions. |
| 18 | `estimation-project-failure` | Software estimation and project failure. COCOMO, Standish CHAOS and why projects fail, checked against agent-driven development. |
| 19 | `queueing-littles-law` | Queueing theory and Little's law: throughput and the cost of work in progress in parallel agent setups. |

## After each batch

Update this folder's `README.md` index table (run, status, verdict in one line, number of `adopt` rows). That index is the only file outside a run folder you may edit.
