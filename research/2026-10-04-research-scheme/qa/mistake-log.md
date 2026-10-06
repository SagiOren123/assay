# QA: 2026-10-04-mistake-log

QA by: Cursor (Grok 4.7), 2026-10-04 20:44 IDT
Checked: 17 [P] citations on README lines 17, 18, 19, 22, 34, 39, 43, 50, 115

A bracket that names two sources with `; P:` is two rows.

| ID | Claim (short, ≤ 15 words) | Cited source | Verdict | Quote from source (verbatim) | Location |
|---|---|---|---|---|---|
| 17.1 | Transcripts are an append-only log of every tool event | `scripts/mine_transcripts.out.md` | overstated | "tool calls: 8362; tool results with is_error: 339 (4.1%)" | scripts/mine_transcripts.out.md:9 |
| 17.2 | Mining is free at run time; history from 2026-08-26 | `scripts/mine_transcripts.out.md` | overstated | "dates: 2026-08-26 .. 2026-10-04" | scripts/mine_transcripts.out.md:7 |
| 17.3 | LLIS failure mode is noticing plus a low-priority side task | IG-12-012 PDF p. 20 | overstated | "lessons learned reporting is a low priority, time-consuming process." | IG-12-012.pdf p. 20 (`pdftotext -layout -f 20 -l 20`) |
| 18.1 | Rule of three is in Fowler 1999 chapter 2 | Fowler, *Refactoring* (1999), ch. 2 | ok | "The third time you do something similar, you refactor." | programming_books/Refactoring Improving the Design of Existing Code.epub, OEBPS/html/ch02.html, "The Rule of Three" |
| 19.1 | Bottleneck is review, not capture | SRE ch. 15 | overstated | "An unreviewed postmortem might as well never have existed." | sources/postmortem-culture.txt:93 |
| 19.2 | Bottleneck is review, not capture | IG-12-012 PDF p. 5 | overstated | "managers rarely consult or contribute to LLIS" | IG-12-012.pdf p. 5 (`pdftotext -layout -f 5 -l 5`) |
| 19.3 | rg share of grep+rg went from 0.00 to 0.99 | `scripts/rg_switch.out.txt` | ok | "rg_share=0.99" | scripts/rg_switch.out.txt:2 (line 1 is rg_share=0.00) |
| 22.1 | Primary support is strong; the threshold is a weak heuristic | Claude Code docs, NASA OIG, SRE, Fowler | overstated | "Here's a guideline Don Roberts gave me" | same epub, ch02.html, "The Rule of Three" |
| 34.1 | cleanupPeriodDays is already 365 | `scripts/settings_extract.out.json` | ok | "cleanupPeriodDays": 365 | scripts/settings_extract.out.json:2 |
| 34.2 | cleanupPeriodDays default is 30 | hooks doc, retention sweep | ok | "deletes session files after 30 days by default" | sources/hooks.txt:943 |
| 34.3 | The log is the source; views are rebuilt from it | Fowler, Event Sourcing (2005) | ok | "rebuild it by re-running the events from the event log" | sources/EventSourcing.txt:104 |
| 39.1 | CLAUDE.md is context; blocking needs a PreToolUse hook | memory doc | ok | "Claude treats CLAUDE.md files as context, not enforced configuration" | sources/memory.txt:33 |
| 43.1 | PostToolUseFailure input has tool_name, tool_input, and error | hooks doc | ok | "receive the same tool_name and tool_input fields as PostToolUse, along with error" | sources/hooks.txt:1066 |
| 43.2 | Async hooks do not block | hooks doc | ok | "runs in the background without blocking" | sources/hooks.txt:213 |
| 50.1 | pdftotext was called ad hoc in 23 subagent sessions | subagent shape table | overstated | "`pdftotext`" (same row: 110 calls, 23 distinct sessions) | scripts/mine_transcripts.out.md:175 |
| 115.1 | 12 of 28 never used LLIS; only 6 found it useful | IG-12-012 PDF p. 20 | ok | "Twelve of the project managers we surveyed said they did not use LLIS" | IG-12-012.pdf p. 20 (`pdftotext -layout -f 20 -l 20`) |
| 115.2 | An unreviewed postmortem counts as nonexistent | SRE ch. 15 | ok | "An unreviewed postmortem might as well never have existed." | sources/postmortem-culture.txt:93 |

Totals: ok 10 · overstated 7 · wrong 0 · not found 0 · not checkable 0

Notes: 17.1–17.2: the miner output counts those events and starts at 2026-08-26; it does not say append-only, every event, or zero run-time cost. 17.3: p. 20 has "low priority, time-consuming", not "depends on noticing". 19.2: p. 5 says managers rarely consult and rarely contribute, not that review is the bottleneck rather than capture. 22.1: Fowler calls the rule of three "a guideline"; nothing cited rates the support strong or weak. 39.1 hook sentence is sources/memory.txt:11 ("use a PreToolUse hook instead"). 50.1: 23 distinct subagent sessions is on that row; "ad hoc" is not. 115.1 same page also says "only 6 describing LLIS as useful"; "of 28" is 12 plus the 16 who had used it, on that page. IG-12-012 and the Fowler epub have no `.txt` extract; quotes are from `pdftotext` and the epub chapter.
