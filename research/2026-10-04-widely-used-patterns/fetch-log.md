# Fetch log

Run folder: `research/2026-10-04-widely-used-patterns/`. Times are local +03:00. Method is `bin/fetch-url` unless noted.

Protocol `Written:` 2026-10-04T21:14:14+03:00, before every row below.

`bin/fetch-url` tries an honest UA, then a browser UA, then the Wayback Machine's raw copy. A "saved" row can include earlier blocked attempts on the same URL.

## Fetches

| Access time | URL | Method | Result |
|---|---|---|---|
| 2026-10-04T21:14:44+03:00 | https://erlang.org/download/armstrong_thesis_2003.pdf | bin/fetch-url | saved: `sources/armstrong_thesis_2003.pdf` (direct) |
| 2026-10-04T21:14:56+03:00 | https://www.erlang.org/doc/system/design_principles.html | bin/fetch-url | saved: `sources/design_principles.html` (direct) |
| 2026-10-04T21:15:02+03:00 | https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf | bin/fetch-url | saved: `sources/sagas.pdf` (direct) |
| 2026-10-04T21:15:05+03:00 | https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf | bin/fetch-url | saved: `sources/candea.pdf` (direct). File is the HotOS IX proceedings; the paper starts at proceedings p. 67 |
| 2026-10-04T21:15:11+03:00 | https://se.inf.ethz.ch/~meyer/publications/computer/contract.pdf | bin/fetch-url | saved: `sources/contract.pdf` (direct) |
| 2026-10-04T21:16:49+03:00 | https://www.coljohnboyd.com/static/documents/1995-06-28__Boyd_John_R__The_Essence_of_Winning_and_Losing__PPT-PDF.pdf | bin/fetch-url | exit 69: direct blocked (text/html), browser UA blocked (text/html), Wayback blocked (text/html). Not saved |
| 2026-10-04T21:16:57+03:00 | https://www.coljohnboyd.com/static/documents/1987-05__Boyd_John_R__Organic_Design_for_Command_and_Control__PPT-PDF.pdf | bin/fetch-url | direct and browser UA blocked (text/html); Wayback saved `sources/1987-05__Boyd_John_R__Organic_Design_for_Command_and_Control__PPT-PDF.pdf` |
| 2026-10-04T21:17:05+03:00 | https://web.mit.edu/6.1800/www/readings/papers/ethernet.pdf | bin/fetch-url | saved: `sources/ethernet.pdf` (direct) |
| 2026-10-04T21:17:06+03:00 | https://www.rfc-editor.org/rfc/rfc2068.txt | bin/fetch-url | saved: `sources/rfc2068.txt` (direct) |
| 2026-10-04T21:17:15+03:00 | http://gotocon.com/dl/goto-chicago-2016/slides/MichaelT.Nygard_StabilityPatternsAndAntipatterns.pdf | bin/fetch-url | saved: `sources/MichaelT.Nygard_StabilityPatternsAndAntipatterns.pdf` (direct) |
| 2026-10-04T21:17:26+03:00 | https://martinfowler.com/bliki/CircuitBreaker.html | bin/fetch-url | saved: `sources/CircuitBreaker.html` (direct) |
| 2026-10-04T21:17:27+03:00 | https://www.reactive-streams.org/ | bin/fetch-url | saved: `sources/www.reactive-streams.org.html` (direct) |
| 2026-10-04T21:21:19+03:00 | https://dl.acm.org/doi/10.1145/38713.38742 | bin/fetch-url | direct HTTP 403, browser UA HTTP 403; Wayback saved `sources/38713.38742`, renamed in this run to `sources/sagas-acm.html` |

An unofficial full-text URL for *Release It!* appeared in a search result (`http://www.r-5.org/files/books/...`). It was not fetched and not read.

## Searches

Issued with the cursor WebSearch tool. The clock second of each query was not captured. Batch A ran in parallel with the 21:14:44 fetch. Batch B ran after those files were identified and before the 21:16:49 fetch. This table was written at 2026-10-04T21:23:24+03:00.

| Batch | Tool | Query | Result used |
|---|---|---|---|
| A | cursor WebSearch | `John Boyd "The Essence of Winning and Losing" OODA loop PDF` | Archive URL for the 1995 brief (fetch failed) and the Organic Design URL (fetch saved) |
| A | cursor WebSearch | `Michael Nygard circuit breaker Release It stability pattern author article` | GOTO Chicago 2016 slides URL; Fowler bliki URL. Full-book URL on r-5.org ignored |
| A | cursor WebSearch | `exponential backoff original paper Metcalfe Jacobson primary source` | MIT course copy of the Ethernet report, fetched |
| B | cursor WebSearch | `backpressure origin reactive streams specification primary source flow control` | https://www.reactive-streams.org/ fetched |
| B | cursor WebSearch | `RFC idempotent methods HTTP first defined RFC 1945 OR RFC 2068` | RFC 2068 fetched as the HTTP/1.1 text that adds §9.1.2 |
| B | cursor WebSearch | `site:coljohnboyd.com Organic Design for Command and Control Boyd PDF OODA` | Same Organic Design URL already fetched |

## Local inputs

| Access time | Path | mtime or sha256 | Why |
|---|---|---|---|
| 2026-10-04T21:19:30+03:00 (placed in the gap between the 21:17:27 and 21:21:19 fetches; the keystroke time was not captured) | `programming_books/Refactoring Improving the Design of Existing Code.epub` | sha256 `1bbec4f65bbe3b0803c5ae1efea6b24e990afd07d05157115185c4efa633bad0`; mtime 2026-07-15 11:36:46 +0300 | Rule of three, ch. 2. Book not copied. Passage read from `OEBPS/html/ch02.html` inside the epub |
| 2026-10-04T21:21:21+03:00 | `research/2026-10-04-mistake-log/sources/EventSourcing.html` | sha256 `ff817ecc7b176c9456b8381687437e93f38bb8be6c6c3b4e4403b664818f8a02`; mtime 2026-10-04 14:11:52 +0300 | Reused. Copied into this run's `sources/` with `cp -a` (same hash) |
| 2026-10-04T21:21:21+03:00 | `research/2026-10-04-mistake-log/sources/postmortem-culture.html` | sha256 `885916e3c46dfb2cf3a506435f9df60ca1bf3e491e521725705f7202ac12eb49`; mtime 2026-10-04 14:11:51 +0300 | Reused. Copied into this run's `sources/` with `cp -a` (same hash) |

Text extracts (`pdftotext -layout`) written beside the PDFs during the run are the `*.txt` files in `sources/` other than `rfc2068.txt`. They are extracts, not separate sources.

Planned local books not opened: Meyer, *Object-Oriented Software Construction* (2nd ed.); Kleppmann, *Designing Data-Intensive Applications*; Newman, *Building Microservices*. See README deviations.

## Added after Status: done (user-supplied files, 2026-10-04)

The run was already `done`. These rows were appended when the user supplied the two files the caveats said were missing. *Release It!* was not copied into the repo (commercial book; the filename says PDFDrive). Boyd's briefing was copied into `sources/`.

| Access time | Path | mtime or sha256 | Why |
|---|---|---|---|
| 2026-10-04T21:53:29+03:00 | `/home/sagi/Downloads/john_boyd_-_the_essence_of_winning_and_losing.pdf` | sha256 `71a8d21cae7a2265901605f4038d2591cc4fb54f4c1f723241b449d208ba9ad4`; mtime 2026-10-04 21:42:42 +0300; 6 pages | User-supplied. pdfinfo: title "The Essence of Winning & Losing", author John R. Boyd. Copied at 2026-10-04T21:55:42+03:00 to `sources/essence-of-winning-and-losing.pdf` (same hash) |
| 2026-10-04T21:53:29+03:00 | `/home/sagi/Downloads/Release It!_ Design and Deploy Production-Ready Software ( PDFDrive ).pdf` | sha256 `02f377af78896cc71d242fe306c526ebe399606010f71fd4b5dcf65256d4269b`; mtime 2026-10-04 21:40:45 +0300; 366 pages | User-supplied. pdfinfo: title "Release It!", author Michael T. Nygard, creator Pragmatic Bookshelf, created 2018-02-19. Text extract used for ch. 5 only, left in `/tmp`, not saved in the repo |

Config files read for [CONFIG.md](CONFIG.md), 2026-10-04T21:54+03:00 (minute not captured per file): `dotclaude/config/rules/delegation.md`, `failure-evidence.md`, `engineering-discipline.md`, `CLAUDE.md`; `skills/retro/SKILL.md`; `hooks/feedback-surface.sh`; `plugins/prompt/skills/pre-mortem/SKILL.md`; `skills/cli-engineering/shell-cli-authoring/lib/retry.sh`. A search of `dotclaude/config` for retry, backoff, idempoten, circuit, supervisor, swallow, postmortem, backpressure.
