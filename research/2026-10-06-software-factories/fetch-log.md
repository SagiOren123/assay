# Fetch log

Protocol written 2026-10-06T13:39:31+03:00. Times from `date -Iseconds` in the same command as each fetch.

## Pre-protocol reads (planning, before PROTOCOL.md)

- research/CONTRACT.md, research/TASKS.md (P3 item), CLAUDE.md, research/2026-10-03-hidden-gems/INTEGRATION.md (format), research/2026-10-04-state-machine-mindset/{README,PROTOCOL,fetch-log,sources/INDEX}.md (format), bin/fetch-url --help header, sha256 of ~/.claude/skills/research/SKILL.md (5e4071be...). Planning only, not evidence.

## Web fetches

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-06T13:39:40+03:00 | http://homepages.cs.ncl.ac.uk/brian.randell/NATO/nato1968.PDF | fetch-url | rc=0 saved `nato1968.PDF` |
| 2 | 2026-10-06T13:39:47+03:00 | https://learn.microsoft.com/en-us/previous-versions/dotnet/articles/ms954591(v=msdn.10) | fetch-url | rc=69 404 at direct, browser-ua, wayback |
| 3 | 2026-10-06T13:40:06+03:00 | https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents | fetch-url | rc=0 saved `minions-stripes-one-shot-end-to-end-coding-agents.html` |
| 4 | 2026-10-06T13:41:08+03:00 | https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2 | fetch-url | rc=0   [direct] https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/minions-stripes-one-shot-end-to-end-coding-agents-part-2.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories |
| 5 | 2026-10-06T13:41:51+03:00 | https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1 | fetch-url | rc=0   [direct] https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/spotifys-background-coding-agent-part-1.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/spotify |
| 6 | 2026-10-06T13:42:02+03:00 | https://engineering.atspotify.com/2026/4/background-coding-agents-dataset-migrations-honk-part-4 | fetch-url | rc=0   [direct] https://engineering.atspotify.com/2026/4/background-coding-agents-dataset-migrations-honk-part-4 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/background-coding-agents-dataset-migrations-honk-part-4.html /home/sagi/gitClones/assay/research/2026-10-06-sof |
| 7 | 2026-10-06T13:42:07+03:00 | https://engineering.atspotify.com/2026/6/code-with-claude-coding-is-no-longer-the-constraint | fetch-url | rc=0   [direct] https://engineering.atspotify.com/2026/6/code-with-claude-coding-is-no-longer-the-constraint Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/code-with-claude-coding-is-no-longer-the-constraint.html /home/sagi/gitClones/assay/research/2026-10-06-software-fa |
| 8 | 2026-10-06T13:42:16+03:00 | https://www.strongdm.com/blog/the-strongdm-software-factory-building-software-with-ai | fetch-url | rc=0   [direct] https://www.strongdm.com/blog/the-strongdm-software-factory-building-software-with-ai Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/the-strongdm-software-factory-building-software-with-ai.html /home/sagi/gitClones/assay/research/2026-10-06-software-facto |
| 9 | 2026-10-06T13:42:25+03:00 | https://factory.strongdm.ai/ | fetch-url | rc=0   [direct] https://factory.strongdm.ai/ Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/factory.strongdm.ai.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/factory.strongdm.ai.html |
| 10 | 2026-10-06T13:42:34+03:00 | https://factory.strongdm.ai/llms.txt | fetch-url | rc=0   [direct] https://factory.strongdm.ai/llms.txt Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/llms.txt /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/llms.txt |
| 11 | 2026-10-06T13:42:43+03:00 | https://dspace.mit.edu/handle/1721.1/17131 | fetch-url | rc=0   [direct] https://dspace.mit.edu/handle/1721.1/17131 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/17131.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/17131.html |
| 12 | 2026-10-06T13:42:52+03:00 | https://dspace.mit.edu/handle/1721.1/48066 | fetch-url | rc=0   [direct] https://dspace.mit.edu/handle/1721.1/48066 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/48066.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/48066.html |
| 13 | 2026-10-06T13:43:01+03:00 | https://dspace.mit.edu/handle/1721.1/49143 | fetch-url | rc=0   [direct] https://dspace.mit.edu/handle/1721.1/49143 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/49143.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/49143.html |
| 14 | 2026-10-06T13:43:02+03:00 | https://dl.acm.org/doi/pdf/10.1145/949344.949348 | fetch-url | rc=69 FAILED: https://dl.acm.org/doi/pdf/10.1145/949344.949348 -- [direct] curl: (22) The requested URL returned error: 403; [browser-ua] curl: (22) The requested URL returned error: 403; [wayback] curl: (28) Connection timed out after 20000 milliseconds 1 of 1 URL(s) failed:   https://dl.acm.org/doi/pdf/ |
| 15 | 2026-10-06T13:43:30+03:00 | https://apps.dtic.mil/sti/trecms/pdf/AD1147162.pdf | fetch-url | rc=69 FAILED: https://apps.dtic.mil/sti/trecms/pdf/AD1147162.pdf -- [direct] curl: (22) The requested URL returned error: 403; [browser-ua] blocked (text/html); [wayback] curl: (22) The requested URL returned error: 403 1 of 1 URL(s) failed:   https://apps.dtic.mil/sti/trecms/pdf/AD1147162.pdf -- [direct] |
(row 12: `48066.html` deleted 2026-10-06 after reading its title: customer-satisfaction paper, off-topic, not used.)
| 16 | 2026-10-06T13:44:05+03:00 | https://dspace.mit.edu/bitstreams/e63da64e-8b35-48f0-9c4c-cc0c7753482c/download | fetch-url | rc=69 FAILED: https://dspace.mit.edu/bitstreams/e63da64e-8b35-48f0-9c4c-cc0c7753482c/download -- [direct] curl: (22) The requested URL returned error: 405; [browser-ua] curl: (22) The requested URL returned error: 405; [wayback] curl: (22) The requested URL returned error: 404 1 of 1 URL(s) failed:   http |
| 17 | 2026-10-06T13:44:48+03:00 | https://dspace.mit.edu/server/api/core/bitstreams/e63da64e-8b35-48f0-9c4c-cc0c7753482c/content | curl -L browser UA (DSpace REST content endpoint; /bitstreams/…/download gave 405) | rc=0 saved `cusumano-1991-software-factory-encyclopedia-JP-WP-91-10.pdf` |
| 18 | 2026-10-06T13:44:54+03:00 | https://dspace.mit.edu/server/api/core/bitstreams/5f51b07a-3871-4c41-acce-9f9a8086bd6f/content | curl -L browser UA (DSpace REST content endpoint; /bitstreams/…/download gave 405) | rc=0 saved `cusumano-1987-software-factory-reconsidered.pdf` |
| 19 | 2026-10-06T13:45:12+03:00 | https://engineering.atspotify.com/2025/11/context-engineering-background-coding-agents-part-2 | fetch-url | rc=0   [direct] https://engineering.atspotify.com/2025/11/context-engineering-background-coding-agents-part-2 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/context-engineering-background-coding-agents-part-2.html /home/sagi/gitClones/assay/research/2026-10-06-software-f |
| 20 | 2026-10-06T13:45:18+03:00 | https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3 | fetch-url | rc=0   [direct] https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3 Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/feedback-loops-background-coding-agents-part-3.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/s |
| 21 | 2026-10-06T13:45:26+03:00 | https://factory.strongdm.ai/index.md | fetch-url | rc=0   [direct] https://factory.strongdm.ai/index.md Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/index.md /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/index.md |
| 22 | 2026-10-06T13:45:36+03:00 | https://factory.strongdm.ai/principles.md | fetch-url | rc=0   [direct] https://factory.strongdm.ai/principles.md Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/principles.md /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/principles.md |
| 23 | 2026-10-06T13:45:44+03:00 | https://factory.strongdm.ai/techniques/dtu.md | fetch-url | rc=0   [direct] https://factory.strongdm.ai/techniques/dtu.md Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/dtu.md /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/dtu.md |
| 24 | 2026-10-06T13:45:53+03:00 | https://factory.strongdm.ai/techniques/shift-work.md | fetch-url | rc=0   [direct] https://factory.strongdm.ai/techniques/shift-work.md Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/shift-work.md /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/shift-work.md |
| 25 | 2026-10-06T13:45:54+03:00 | https://softwarefactories.com/TheBook.html | fetch-url | rc=0   [direct] https://softwarefactories.com/TheBook.html Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/TheBook.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/TheBook.html |
(row 21: `index.md` renamed to `strongdm-factory-index.md` to avoid confusion with `INDEX.md`.) (row 17 slot: the second Cusumano fetch-url call never ran because the shell chain stopped at row 16's failure; both Cusumano PDFs came via the REST rows instead.)
| 26 | 2026-10-06T13:46:52+03:00 | https://engineering.atspotify.com/2026/9/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity | fetch-url | rc=0   [direct] https://engineering.atspotify.com/2026/9/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-highe |
(row 21: `strongdm-factory-index.md` deleted after reading: markdown twin of row 9's page, not cited.)
| 27 | 2026-10-06T13:47:18+03:00 | https://dora.dev/research/2025/dora-report/ | fetch-url | rc=0   [direct] https://dora.dev/research/2025/dora-report/ Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/dora-report.html /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/dora-report.html |
| 28 | 2026-10-06T13:48:32+03:00 | https://www.softwarefactories.com/ScreenShots/MS-WP-04.pdf | fetch-url | rc=0   [direct] https://www.softwarefactories.com/ScreenShots/MS-WP-04.pdf Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/MS-WP-04.pdf /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/MS-WP-04.pdf |
| 29 | 2026-10-06T13:48:39+03:00 | https://msdn2.microsoft.com/en-us/library/aa480032.aspx | fetch-url | rc=0   [direct] https://msdn2.microsoft.com/en-us/library/aa480032.aspx Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/aa480032.aspx /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/aa480032.aspx |
| 30 | 2026-10-06T13:48:46+03:00 | https://apps.dtic.mil/sti/pdfs/ADA399205.pdf | fetch-url | rc=0   [wayback] https://web.archive.org/web/2id_/https://apps.dtic.mil/sti/pdfs/ADA399205.pdf Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/ADA399205.pdf /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/ADA399205.pdf |
| 31 | 2026-10-06T13:49:16+03:00 | https://www.sei.cmu.edu/our-work/software-product-lines/ | fetch-url | rc=69 FAILED: https://www.sei.cmu.edu/our-work/software-product-lines/ -- [direct] curl: (22) The requested URL returned error: 404; [browser-ua] curl: (22) The requested URL returned error: 404; [wayback] curl: (22) The requested URL returned error: 404 1 of 1 URL(s) failed:   https://www.sei.cmu.edu/our |
(row 29: saved as `aa480032.aspx` (HTML; redirected to learn.microsoft.com), renamed `aa480032.html`.)

## Web searches (tool: WebSearch, mode standard), run between rows 4 and 5 and between rows 27 and 28

- `engineering.atspotify.com Honk background coding agent part 1`
- `StrongDM software factory blog scenarios holdout digital twin`
- `Cusumano software factory working paper dspace.mit.edu Japan`
- `Microsoft Research "AI Software Factory" data systems 2026  -> no primary source found (results: Microsoft Reactor event page, erp.today news, job ads, MSR systems pages; none titled AI Software Factory for Data Systems)`
- `factory.strongdm.ai software factory StrongDM AI`
- `Greenfield Short "Software Factories: Assembling Applications with Patterns, Models, Frameworks and Tools" OOPSLA 2003 pdf  -> no open copy of the OOPSLA 2003 companion paper; ACM DL 403 (row 14)`
- `SEI "Framework for Software Product Line Practice" Clements Northrop core assets`
- `Bemer 1969 "Position papers for panel discussion" "economics of program production" software factory  -> no primary copy of Bemer 1968/1969; Bemer working paper text found inside the NATO report instead (row 1)`
- `sei.cmu.edu software product lines "core assets" "production plan" Northrop technical report pdf`
- `Jack Greenfield "software factory" schema "product line" MSDN article 2004 learn.microsoft.com`
Search times not stamped individually (WebSearch has no shell clock); all ran after PROTOCOL Written: and before 2026-10-06T13:51:19+03:00.

## Local inputs read (read-only)

Read at 2026-10-06T13:51:19+03:00. dotclaude HEAD `26816254d2ead84baa99f34dccab285b8482bcd7`, working tree clean (`git status --short` empty), so dotclaude files are cited as `<commit>:<path>`. assay HEAD `af568be45a95ccfb150a1bedf563e0b51d2fe924`.

| Path | sha256 (first 16) |
|---|---|
| `/home/sagi/gitClones/dotclaude/config/CLAUDE.md` | bdf44cceaef6dce9 |
| `/home/sagi/gitClones/dotclaude/config/rules/delegation.md` | 92306b15b1a478fd |
| `/home/sagi/gitClones/dotclaude/config/rules/engineering-discipline.md` | e4257e9363182db9 |
| `/home/sagi/gitClones/dotclaude/config/rules/failure-evidence.md` | 49669d26ba132fc2 |
| `/home/sagi/gitClones/dotclaude/config/rules/git-workflow.md` | f7636ab04b17950e |
| `/home/sagi/gitClones/dotclaude/config/rules/information-report.md` | ccb90c87f85bd1df |
| `/home/sagi/gitClones/dotclaude/config/rules/single-source-of-truth.md` | e9418fa2a1dc9449 |
| `/home/sagi/gitClones/dotclaude/config/skills/retro/SKILL.md` | dd2bcfa9a13259dc |
| `/home/sagi/gitClones/dotclaude/config/skills/verify/SKILL.md` | 6cd36805efb8bf6b |
| `/home/sagi/gitClones/dotclaude/config/skills/research/SKILL.md` | 5e4071be2e028419 |
| `/home/sagi/gitClones/dotclaude/config/skills/implement/SKILL.md` | 6d3fd9e83b8f36e5 |
| `/home/sagi/gitClones/dotclaude/config/hooks/feedback-surface.sh` | b1088d6f2a59d849 |
| `/home/sagi/gitClones/dotclaude/config/hooks/skill-telemetry.sh` | da1c6e1a6febe7dd |
| `/home/sagi/gitClones/dotclaude/config/agents/minimalist.md` | d696049f0f36e0c2 |
| `/home/sagi/gitClones/dotclaude/config/agents/sniff-detective.md` | b8571a73982b956a |
| `/home/sagi/gitClones/dotclaude/feedback/LEDGER.md` | 9421ed452aaf8ab7 |
| `/home/sagi/.claude/settings.json` | a6dd0e9050c5926d |
| `/home/sagi/gitClones/assay/research/CONTRACT.md` | 553c20a9bbdb283d |
| `/home/sagi/gitClones/assay/bin/check-run` | 46eb0f66459db03c |
| `/home/sagi/gitClones/assay/research/2026-07-06-agent-orchestration/README.md` | faf335ad72092c26 |
| `/home/sagi/gitClones/assay/research/2026-07-06-agent-orchestration/self-improvement.md` | 8bff6809314e13f6 |
| `/home/sagi/gitClones/assay/research/2026-10-03-hidden-gems/2026-10-03-automation-human-factors/README.md` | 30f7367a49e749b1 |
| `/home/sagi/gitClones/assay/research/2026-10-03-hidden-gems/2026-10-03-queueing-littles-law/README.md` | d638293e18766a8d |
| `/home/sagi/gitClones/assay/research/2026-10-03-hidden-gems/2026-10-03-expert-systems-lessons/README.md` | 92ee2c68178955ba |
| `/home/sagi/gitClones/assay/research/2026-10-04-state-machine-mindset/README.md` | b2b46f425b590dd1 |

`~/.claude/settings.json`: only the `hooks` keys and command names were read.
- `patterns & practices "Web Service Software Factory" Guidance Automation Toolkit guidance package msdn` (WebSearch standard, after row 31)

## Web fetches (continued)

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 32 | 2026-10-06T13:51:36+03:00 | https://learn.microsoft.com/en-us/previous-versions/bb190387(v=msdn.10) | fetch-url | rc=0   [direct] https://learn.microsoft.com/en-us/previous-versions/bb190387(v=msdn.10) Saved: /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/bb190387(v=msdn.10) /home/sagi/gitClones/assay/research/2026-10-06-software-factories/sources/bb190387(v=msdn.10) |
(row 32: saved as `bb190387(v=msdn.10)`, renamed `pnp-software-factories-bb190387.html`.)
- 2026-10-06T13:55:11+03:00 read `research/2026-10-06-software-factories/inputs/chatgpt-chat.md` (ChatGPT chat, user-supplied input, used as checklist only): sha256 `12acc2d99eddc9427807db9eda4b167dbcf2e9bf7be7519695e0f259b9723b0f`, mtime `2026-10-06 13:39:27.767563399 +0300`. Opened only after README history (§1–2) and cases (§3) were drafted.
(Correction at 2026-10-06T13:56:56+03:00: the earlier note about a 'row 17 slot' is wrong. The second Cusumano fetch-url call never ran, but no row number was skipped: rows 17–18 are the two DSpace REST downloads.)

## Local inputs supplied by user (2026-10-06, amendment 1)

Copied at 2026-10-06T14:27:37+03:00 from `/home/sagi/Downloads/` into `sources/` (untrusted; only copied and run through `bin/totext`).

| Original path | Copied as | sha256 | Note |
|---|---|---|---|
| `/home/sagi/Downloads/greenfield.pdf` | `greenfield-short-2003-oopsla-companion.pdf` | `39043c4d3e1977711b3a098ffb637c42720532b59ec271f132ccd302ed84996a` | supplied by user; pages: 13 |
| `/home/sagi/Downloads/2609.36323v1.pdf` | `pavlenko-2026-ai-software-factory-data-systems-2609.36323v1.pdf` | `d0f01cc4e0d6dd95836d710c52315ef6e84e7178c4738eec77745021aed9b45e` | supplied by user; pages: 6 |
| `/home/sagi/Downloads/Software_engineering_in_1968.pdf` | `randell-software-engineering-in-1968.pdf` | `0741cc86e0dee027945325429afdb72054e113348de3f19fb9c0df3bc56d45d3` | supplied by user; pages: 10 |

Amendment 2: copied at 2026-10-06T14:34:04+03:00 from `/home/sagi/Downloads/` (untrusted; only copied and run through `bin/totext`).

| Original path | Copied as | sha256 | Note |
|---|---|---|---|
| `/home/sagi/Downloads/2012_019_001_495381.pdf` | `sei-framework-spl-practice-v5-2012.pdf` | `b507cabea2cd525d97ba95e1c81f4a42ce1a8ac503bfff9127a962de63ea98ab` | supplied by user; pages: 258 |
| `/home/sagi/Downloads/2025_state_of_ai_assisted_software_development.pdf` | `dora-2025-state-of-ai-assisted-software-development.pdf` | `b403c537496ba97e6cf3fff14d5b172f69fd483b173450bd4b7186c7d56f53f8` | supplied by user; pages: 142 |
