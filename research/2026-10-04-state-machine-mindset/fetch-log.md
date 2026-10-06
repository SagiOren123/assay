# Fetch log

Protocol written 2026-10-04T16:34:45+03:00. All times +03:00, from `date -Iseconds` printed in the same command as each fetch.

## Pre-protocol reads (planning, before PROTOCOL.md)

- 16:34:14 read `CLAUDE.md`, `README.md`, `research/CONTRACT.md`, run 1 files (`research/2026-10-04-mistake-log/`); `rg` of `research/TASKS.md` for the task item; `ls` of sibling runs' `sources/` and `programming_books/`. Hashes in "Local inputs" below.

## Web fetches

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T16:35:02+03:00 | https://www.wisdom.weizmann.ac.il/~harel/SCANNED.PAPERS/Statecharts.pdf | fetch-url | FAILED rc=69: "blocked (text/html)" at direct, browser-UA and Wayback (HTML page served instead of PDF) |
| 2 | 2026-10-04T16:35:29+03:00 | https://www.cs.cmu.edu/~aldrich/papers/classic/tse12-typestate.pdf | fetch-url | saved `tse12-typestate.pdf` |
| 3 | 2026-10-04T16:35:43+03:00 | https://lamport.azurewebsites.net/tla/tla.html | fetch-url | FAILED rc=69: "blocked (text/html)" at direct, browser-UA and Wayback |
| 4 | 2026-10-04T16:35:47+03:00 | https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf | fetch-url | saved `formal-methods-amazon.pdf` |
| 5 | 2026-10-04T16:36:09+03:00 | http://www.fipa.org/specs/fipa00026/SC00026H.pdf | fetch-url | FAILED rc=69: HTTP 403 at direct, browser-UA and Wayback |
| 6 | 2026-10-04T16:36:29+03:00 | https://www.itu.int/rec/T-REC-Z.100 | fetch-url | saved `T-REC-Z.100` |
| 7 | 2026-10-04T16:36:29+03:00 | https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle | fetch-url | saved `lifecycle.html` |
| 8 | 2026-10-04T16:36:30+03:00 | https://stately.ai/docs/state-machines-and-statecharts | fetch-url | saved `state-machines-and-statecharts.html` |
| 9 | 2026-10-04T16:36:30+03:00 | https://docs.langchain.com/oss/python/langgraph/graph-api | fetch-url | saved `graph-api.html` |
| 10 | 2026-10-04T16:36:45+03:00 | https://www.sciencedirect.com/science/article/pii/0167642387900359/pdf | fetch-url | FAILED rc=69: curl: (22) The requested URL returned error: 403 (direct, browser-UA, Wayback all blocked) |
| 11 | 2026-10-04T16:36:48+03:00 | https://www.inf.ed.ac.uk/teaching/courses/seoc/2005_2006/resources/statecharts.pdf | fetch-url | FAILED rc=69: curl: (22) The requested URL returned error: 410 (direct, browser-UA, Wayback all blocked) |
| 12 | 2026-10-04T16:36:55+03:00 | https://lamport.azurewebsites.net/tla/book-02-08-08.pdf | fetch-url | saved `book-02-08-08.pdf` |
| 13 | 2026-10-04T16:36:59+03:00 | https://lamport.azurewebsites.net/tla/high-level-view.html | fetch-url | FAILED rc=69: Fetching https://lamport.azurewebsites.net/tla/high-level-view.html (direct, browser-UA, Wayback all blocked) |
| 14 | 2026-10-04T16:37:15+03:00 | http://www.fipa.org/specs/fipa00026/SC00026H.html | fetch-url | FAILED rc=69: curl: (22) The requested URL returned error: 403 (direct, browser-UA, Wayback all blocked) |
| 15 | 2026-10-04T16:37:18+03:00 | http://www.fipa.org/specs/fipa00026/ | fetch-url | FAILED rc=69: curl: (22) The requested URL returned error: 403 (direct, browser-UA, Wayback all blocked) |
(Error text in rows 1, 3, 5 re-worded at 2026-10-04T16:37:45+03:00 from the fetch-url stdout above; the script's first summary was uninformative.)

## Web searches (tool: WebSearch, mode standard)

| Time | Query (verbatim) | Useful hits |
|---|---|---|
| 16:37 (between rows 15 and 16) | `Harel 1987 "Statecharts: a visual formalism for complex systems" pdf` | inf.ed.ac.uk 2006_2007 course copy (row 16) |
| 16:37 (between rows 15 and 16) | `FIPA Request Interaction Protocol Specification SC00026H pdf` | https://www.fipa.org/specs/fipa00026/SC00026H.html (https), udel.edu FIPA-ips.pdf |

## Web fetches after search

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 16 | 2026-10-04T16:37:59+03:00 | https://www.inf.ed.ac.uk/teaching/courses/seoc/2006_2007/resources/statecharts.pdf | fetch-url | saved `statecharts.pdf` (direct blocked; saved from the Wayback raw copy) |
| 17 | 2026-10-04T16:38:15+03:00 | https://www.fipa.org/specs/fipa00026/SC00026H.html | fetch-url | FAILED rc=69: curl: (28) Connection timed out after 20005 milliseconds |
| 18 | 2026-10-04T16:38:36+03:00 | https://www.eecis.udel.edu/~decker/courses/886f04/pubs/FIPA-ips.pdf | fetch-url | saved `FIPA-ips.pdf` |
(Row 6 file renamed to `T-REC-Z.100.html` at 2026-10-04T16:38:48+03:00 so totext treats it as HTML.)
(`tse12-typestate.pdf` has no text layer; `bin/totext --ocr` run at 2026-10-04T16:39:36+03:00.)

## Local inputs read (path, mtime, sha256[:16]), hashed at 2026-10-04T16:39:50+03:00

| Path | mtime | sha256[:16] |
|---|---|---|
| `CLAUDE.md` | 2026-10-04 16:02:15 | f63eca885f9a17cd |
| `README.md` | 2026-10-04 15:45:58 | 850f662bc055ac64 |
| `research/CONTRACT.md` | 2026-10-04 13:50:07 | 4d99836a2b48675e |
| `research/TASKS.md` | 2026-10-04 16:28:57 | 6fb4e8dc880e7b79 |
| `research/RUNS.md` | 2026-10-04 16:26:49 | ede83892ee18052f |
| `bin/check-run` | 2026-10-04 13:49:35 | d9bd54955a566536 |
| `bin/run-index` | 2026-10-04 14:05:59 | 0090036ec4d979fc |
| `bin/fetch-url` | 2026-10-04 04:38:19 | 87aa45baed842e15 |
| `bin/totext` | 2026-10-04 15:09:35 | b40fef9ced6e3bdf |
| `research/2026-10-04-mistake-log/README.md` | 2026-10-04 14:48:55 | 5b7580108d2a30b4 |
| `research/2026-10-04-mistake-log/PROTOCOL.md` | 2026-10-04 14:12:06 | 9fa211758236ca1b |
| `research/2026-10-04-mistake-log/fetch-log.md` | 2026-10-04 14:17:54 | f80a42de65f690f7 |
| `research/2026-10-04-mistake-log/sources/INDEX.md` | 2026-10-04 14:18:29 | f002aa84b9e58530 |
| `/home/sagi/gitClones/dotclaude/config/index.md` | 2026-10-04 14:47:55 | 3d1f7ca88f7b57d8 |
| `/home/sagi/gitClones/dotclaude/config/CLAUDE.md` | 2026-10-02 10:56:48 | bdf44cceaef6dce9 |
| `/home/sagi/gitClones/dotclaude/config/rules/engineering-discipline.md` | 2026-10-03 11:48:46 | 241bd9a00f5f67e8 |
| `/home/sagi/gitClones/dotclaude/config/rules/failure-evidence.md` | 2026-09-29 19:39:55 | 61da54335ace0d40 |
| `/home/sagi/gitClones/dotclaude/config/rules/git-workflow.md` | 2026-07-16 20:15:11 | f7636ab04b17950e |
| `/home/sagi/gitClones/dotclaude/config/rules/information-report.md` | 2026-09-08 00:04:44 | 54484ea2d18dee5b |
| `/home/sagi/gitClones/dotclaude/config/rules/single-source-of-truth.md` | 2026-08-26 17:16:02 | e9418fa2a1dc9449 |
| `/home/sagi/gitClones/dotclaude/config/skills/research/SKILL.md` | 2026-10-04 13:51:44 | 5e4071be2e028419 |
| `/home/sagi/gitClones/dotclaude/config/skills/retro/SKILL.md` | 2026-10-04 14:47:10 | a3bf6fb6c7829e57 |
| `/home/sagi/gitClones/dotclaude/config/skills/to-tickets/SKILL.md` | 2026-08-26 16:11:03 | 5c9fba69845c2519 |
| `/home/sagi/gitClones/dotclaude/config/skills/wayfinder/SKILL.md` | 2026-08-26 16:11:03 | fee6e1d0c50f0e73 |
| `/home/sagi/gitClones/dotclaude/config/skills/implement/SKILL.md` | 2026-07-09 07:29:04 | 6d3fd9e83b8f36e5 |
| `/home/sagi/gitClones/dotclaude/config/skills/handoff/SKILL.md` | 2026-08-26 16:11:03 | 7c62de979fdc7ac3 |
| `/home/sagi/gitClones/dotclaude/config/skills/decision-review/SKILL.md` | 2026-10-03 11:55:54 | 212a2ac8a7c992ef |
| `/home/sagi/gitClones/dotclaude/config/skills/retro/scripts/feedback-mine` | 2026-10-04 14:46:45 | 0127cc944e49eeed |
| `/home/sagi/gitClones/dotclaude/config/hooks/feedback-surface.sh` | 2026-10-04 14:47:43 | b1088d6f2a59d849 |
| `/home/sagi/gitClones/dotclaude/config/hooks/skill-telemetry.sh` | 2026-09-29 13:29:34 | da1c6e1a6febe7dd |
| `/home/sagi/gitClones/dotclaude/feedback/LEDGER.md` | 2026-10-04 14:46:57 | 1bd4b797739f4d69 |
| `/home/sagi/.claude/settings.json` | 2026-10-04 14:48:17 | ff70d2da934f313e |
| `~/.claude/logs/skill-usage.jsonl` (skill-name counts only) | live | not hashed (live log) |

Also: `rg` over `dotclaude/config/skills/*/SKILL.md`, `rules/`, `agents/` for state vocabulary (status/state/blocked/open/done/transition), run shortly before the hash time of this table (time not stamped). `scripts/state-inventory.sh` run at 2026-10-04T16:39:50+03:00, output `scripts/state-inventory.out.txt`. `~/.claude/settings.json`: only the `hooks` event/matcher keys read.
| 19 | 2026-10-04T16:40:38+03:00 | https://www.itu.int/rec/T-REC-Z.100-202106-I/en | fetch-url | saved `en.html`, renamed `T-REC-Z.100-202106.html` (ITU landing page for Z.100 (06/21); the Recommendation PDF itself is behind a download link, not fetched) |

## Local inputs read later (hashed at 2026-10-04T16:41:27+03:00)

| Path | mtime | sha256[:16] |
|---|---|---|
| `research/2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/a2a-spec-v1.0.html` | 2026-10-04 06:27:37 | 0e6a4625fb6a4958 |
| `research/2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/a2a-spec-v1.0.txt` | 2026-10-04 06:33:15 | f6c477ed7b08c276 |
| `research/2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/INDEX.md` | 2026-10-04 13:50:52 | 965a43584e0e0041 |
| `research/2026-10-03-hidden-gems/2026-10-03-telecom-reliability/README.md` | 2026-10-04 16:26:49 | e2cccc20b92aa808 |
| `research/2026-10-03-hidden-gems/2026-10-03-agent-communication/README.md` | 2026-10-04 16:26:49 | 4259d7036219e8c1 |
| `research/2026-10-03-hidden-gems/2026-10-03-formal-methods-revival/README.md` | 2026-10-04 16:26:49 | e0946f51a1cea419 |
| `research/2026-10-03-hidden-gems/2026-10-03-cybernetics/README.md` | 2026-10-04 16:26:49 | 917779c51c5e33fa |
| `research/2026-10-04-research-scheme/README.md` | 2026-10-04 13:51:24 | 33224a81b74926b8 |
| `programming_books/The Pragmatic Programmer Your Journey to Mastery, 20th Anniversary Edition by Andrew Hunt David Hurst Thomas.pdf` | 2026-07-15 11:36:46 | 7a540d76a37f29d5 |
| `programming_books/INDEX.md` | 2026-10-04 12:10:56 | c9bc0c853f49e10e |

- Pragmatic Programmer: `pdftotext -layout` to /tmp, Topic 29 (PDF pp. 239-246) read, tmp deleted; not copied (licensed). Full sha256 7a540d76a37f29d57446ea34795e5dd759d9763c6f3f573c25df347045a07055.
- A2A v1.0 spec: read from the agent-communication run's `sources/` (its INDEX: https://a2a-protocol.org/latest/specification/, accessed 2026-10-04 by that run); not re-fetched, not copied.
- Not fetched this run: Booch OOAD and Head First Design Patterns (planned as optional; Pragmatic Programmer covered the FSM-in-practice point). LangGraph/XState were fetched as gap fillers (rows 8-9).
- 2026-10-04T16:42:38+03:00: `~/.claude/settings.json` `.hooks` read again for hook command names only (UserPromptSubmit: `codegraph prompt-hook`; PostToolUse[Skill]; SessionStart[startup]).
