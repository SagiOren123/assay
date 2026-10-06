# Fetch log

Protocol written 2026-10-04T22:08:09+03:00. Log opened: 2026-10-04T22:08:13+03:00

Times from `date -Iseconds` in the same command as the action.

## Local copies (reuse of the 2026-10-03 run)

Copied 2026-10-04T22:08:13+03:00 from `research/2026-10-03-hidden-gems/2026-10-03-expert-systems-lessons/sources/`. The old INDEX recorded no exact URL.

| Time | Path | sha256 |
|---|---|---|
| 2026-10-04T22:08:13+03:00 | `feigenbaum-1977-ijcai.pdf` copied | `d892b1428183d69d08d8e7249aab7f893b71c53c67fcc12ddf49949ea10d8333` |
| 2026-10-04T22:08:13+03:00 | `Chapter-31.pdf` copied | `60e8621a3c67e61a6ca30199cb0799e9aaa3f10f64488da3c94b6777fc8b61b4` |
| 2026-10-04T22:08:13+03:00 | `Chapter-36.pdf` copied | `7a746380132aaff543a48ccdda964323c39f9343358d93e0518a4da9626722a7` |
| 2026-10-04T22:08:13+03:00 | `Contents.pdf` copied | `fd6ad10fa877a59cd2d7ff3514dc5167f58cfb2ab390365deef7abc544aaced7` |
| 2026-10-04T22:08:13+03:00 | `Bachant-McDermott-1984-R1-Revisited.pdf` copied | `ca0f9e5b30c4f5c702ef312dac1a577e00b6b18879f0c1a7030f7310e593a435` |
| 2026-10-04T22:08:13+03:00 | `AAAI87-148.pdf` copied | `5f4f54e7e25c458c53ba200719213437d53ba79f36a27b844546b451cfa2e445` |
| 2026-10-04T22:08:13+03:00 | `Barker-OConnor-1989-XCON-CACM.pdf` copied | `275ae5dc27c18028df033929956042a12251e4545673459b969494e4022723c7` |
| 2026-10-04T22:08:13+03:00 | `Forgy-1981-OPS5-manual.pdf` copied | `4c1a9101bee610f28efb21206764e4604cd249cf4e1207498fd7684774c1de09` |
| 2026-10-04T22:08:13+03:00 | `bpg642.pdf` copied | `09022f0ae8bc12b172dabef9d1726f797a3748923bf44dc31782ae6b040d274e` |
| 2026-10-04T22:08:13+03:00 | `Lenat-1995.pdf` copied | `0a10d7f5d2099e1e5ac213389538f753b48300f3c516633ce6f2dfee1d11ab1d` |
| 2026-10-04T22:08:13+03:00 | `someneed.pdf` copied | `e479f66d1b56f2c1ced32b34fc375c7b65130fa9dbc94e78e19138c228053ab4` |

`pdfinfo` on the eleven PDFs: 2026-10-04T22:08:24+03:00. Titles match the documents named in PROTOCOL.md. `Lenat-1995.pdf` Subject is `http://doi.acm.org/10.1145/219717.219745`. `bpg642.pdf` CreationDate Fri Jan 17 2025; the title page says 16 January 2025.

## Web searches (tool: WebSearch)

Individual call times were not captured with `date -Iseconds`. Logged together at 2026-10-04T22:11:04+03:00, after the calls had returned and before the Cyc fetch below.

| Query | Useful hits |
|---|---|
| `Feigenbaum "The Art of Artificial Intelligence" IJCAI 1977 PDF site:ijcai.org` | https://www.ijcai.org/Proceedings/77-2/Papers/092.pdf |
| `Buchanan Shortliffe Chapter-31 Evaluation of MYCIN's Advice PDF people.dbmi` | https://www.shortliffe.net/Buchanan-Shortliffe-1984/Chapter-31.pdf ; also `people.dbmi.columbia.edu/shortliffe/.../Chapter-31.pdf` |
| `Bachant McDermott "R1 Revisited: Four Years in the Trenches" PDF site:aaai.org` | https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/download/445/381/0 |
| `AAAI87-148 Soloway Assessing the Maintainability of XCON-in-RIME PDF` | https://cdn.aaai.org/AAAI/1987/AAAI87-148.pdf |
| `CLIPS Basic Programming Guide 6.4.2 bpg642.pdf clipsrules.net` | https://clipsrules.net/documentation/v642/bpg642.pdf |
| `McCarthy "Some Expert Systems Need Common Sense" someneed.pdf jmc.stanford.edu` | http://www-formal.stanford.edu/jmc/someneed.pdf |
| `shortliffe Buchanan-Shortliffe-1984 Chapter-36.pdf Major Lessons` | https://www.shortliffe.net/Buchanan-Shortliffe-1984/Chapter-36.pdf ; Contents at `.../Contents.pdf` |
| `Forgy OPS5 User's Manual CMU-CS-81-135 PDF site:dtic.mil OR site:cmu.edu` | https://apps.dtic.mil/sti/tr/pdf/ADA106558.pdf |
| `Barker O'Connor "Expert systems for configuration at Digital" 1989 PDF filetype:pdf` | https://dl.acm.org/doi/10.1145/62065.62067 (landing page). No free PDF saved. |
| `Lenat "CYC: A Large-Scale Investment in Knowledge Infrastructure" 1995 PDF filetype:pdf` | DOI https://doi.org/10.1145/219717.219745 (same DOI as the PDF Subject). A SciSpace PDF URL was not fetched. |
| `XCON configuration Digital "retired" OR "no longer" OR "shut down" Bachant OR McDermott 1990s` | Blog and encyclopedia pages. No builder PDF. Not used as [P]. |
| `Lenat Cyc 2019 OR 2016 OR "How Cyc" primary PDF Cycorp knowledge base size` | Wikipedia excluded. Led to the 2005 Cycorp paper below. |
| `"The Cyc Knowledge Base" 2005 AAAI symposium Witbrock OR Lenat PDF site:aaai.org OR iral.cs.umbc.edu` | https://cdn.aaai.org/Symposia/Spring/2005/SS-05-03/SS05-03-015.pdf |
| `Bachant "XCON" 1991 OR 1992 OR 1993 OR 1994 RIME maintainability PDF` | Returned the 1987 paper again. No later free full text. |

## Web fetches

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T22:11:04+03:00 | https://cdn.aaai.org/Symposia/Spring/2005/SS-05-03/SS05-03-015.pdf | fetch-url | saved `sources/SS05-03-015.pdf` sha256 `13fe7ccf23235755ef16b6facc4794499fd03c652eaed2c66e70cb4cf542a9f8`. 7 pp. |
| 2 | 2026-10-04T22:11:40+03:00 | https://dl.acm.org/doi/pdf/10.1145/62065.62067 | fetch-url | rc=69. Direct and browser UA: HTTP 403. Wayback: curl timeout 20002 ms. Nothing saved. The 2026-10-03 Barker PDF was kept. |
| 3 | 2026-10-04T22:12:10+03:00 | https://jamanetwork.com/journals/jama/article-abstract/366426 | fetch-url | rc=69. Direct and browser UA: HTTP 403. Wayback: curl timeout 20002 ms. Nothing saved. Chapter 31 is the reprint. |

The eleven copied PDFs were not re-downloaded. `fetch-url` skips an existing basename, and a re-fetch was not needed for reading. URL-to-bytes was not hash-checked.

## Text extracts

| Time | Command | Result |
|---|---|---|
| 2026-10-04T22:08:41+03:00 → 2026-10-04T22:08:42+03:00 | `bin/totext` on the eleven copied PDFs | wrote the matching `.txt` files. All had a text layer; `--ocr` was not required. |
| 2026-10-04T22:11:13+03:00 | `bin/totext` on `SS05-03-015.pdf` | wrote `SS05-03-015.txt` |

## Local inputs (read-only)

Hashed 2026-10-04T22:11:20+03:00 unless noted.

| Path | sha256 | Why |
|---|---|---|
| `~/gitClones/dotclaude/config/rules/delegation.md` | `fe9a0fecc4ed1c3717f8bd1343618ee69b9e2410ffc27d8fadd1a2c70103a248` | brief slots; one existing Why line |
| `~/gitClones/dotclaude/config/rules/engineering-discipline.md` | `76b32fe512368b1fe7269c3889ff390bcc3448af7d450971d02a656380e27d13` | stop-and-ask |
| `~/gitClones/dotclaude/config/rules/failure-evidence.md` | `61da54335ace0d4002e9ccc1fd703524bce2e83a3d860f1e82e7ab49de5f6d83` | failure report |
| `~/gitClones/dotclaude/config/rules/git-workflow.md` | `f7636ab04b17950eacaae3c796b8462a5db82ec6260f84d386fb0b190627073b` | reason absent |
| `~/gitClones/dotclaude/config/rules/information-report.md` | `54484ea2d18dee5baeb87fae6a5ca7acee40c94b2adae7b4eb91b45723844e58` | scope line |
| `~/gitClones/dotclaude/config/rules/single-source-of-truth.md` | `e9418fa2a1dc94490c69327a6bf9771ed46d6008e32d3e73b058073966a83fb7` | one home |
| `~/gitClones/dotclaude/config/skills/writing-amazing-skills/SKILL.md` | `ec6035e7e9b6a52527c4ab9cc8992ff29021bf752873223111e9544f867953c6` | rules from transcripts |
| `~/gitClones/dotclaude/config/skills/retro/SKILL.md` | `a3bf6fb6c7829e577c2cf796f7519c396ea98c8ade18188326443a1189d9a8db` | prefer script or hook |
| `~/gitClones/dotclaude/config/skills/python-engineering/py-rules/SKILL.md` | `b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553` | scope and local override (hashed 2026-10-04T22:11:40+03:00) |
| `~/gitClones/dotclaude/config/hooks/skill-telemetry.sh` | `da1c6e1a6febe7dd1586db048fe1e3fb46fc14af8fbc775df5dd54a85652ef04` | logs skill use |
| `~/gitClones/dotclaude/config/hooks/feedback-surface.sh` | `b1088d6f2a59d849a115d7a8136d9c5a90279dcb04c5aa1a74059807cbd6548e` | hook present; not a rule-base eval |
| `~/.claude/CLAUDE.md` | `bdf44cceaef6dce955e76202676f9a3dc3d965e54c094ab584d4b820046a9aea` | global instructions |
| `~/.claude/settings.json` | `ff70d2da934f313ee0320a138353c3abdfb83c56499eaa476e2aea663da12318` | keys only (`jq keys`, `has("sandbox")`); values not copied |
| `research/2026-10-03-hidden-gems/INTEGRATION.md` | `6e5f96db63a741e4ca5058e0a951775481d32968062e761df1dd8e32d45cedfb` | decisions to carry |

Searches (tool: `rg`), same window:

- `rg -n -i 'why|because' ~/gitClones/dotclaude/config/rules` — hits only in `engineering-discipline.md:45` (prose), `delegation.md:10` (a Why line), `single-source-of-truth.md:8` ("say why in one line"). None in `git-workflow.md`, `information-report.md`, `failure-evidence.md`.
- `rg -n -i 'precedence|overrides?|\bwins\b|take(s)? priority|conflict' ~/gitClones/dotclaude/config/rules ~/.claude/CLAUDE.md` — no hits.
- `rg -n 'Scope:|defaults, not overrides' ~/gitClones/dotclaude/config/skills/{python-engineering/py-rules,ts-engineering/ts-rules,cli-engineering/shell-rules}/SKILL.md` — each file, line 8, says the skill's defaults yield to the project's config, its CLAUDE.md, or the user. `py-rules` and `ts-rules` line 10 state a language scope.
- `rg -n -i 'rule|skill|precedence|expert' ~/.claude/CLAUDE.md` — hits only at lines 31–32, the graphify skill path. No precedence line and no expert-system wording.
- `jq -r 'keys[]' ~/.claude/settings.json` — keys listed in the README. `has("sandbox")` is false. No secret values copied.
- `wc -l ~/gitClones/dotclaude/config/rules/*.md` — six files, 149 lines.
- `ls ~/gitClones/dotclaude/config/hooks` — `feedback-surface.sh`, `skill-telemetry.sh`.
- `ls ~/gitClones/dotclaude/config/skills` — 32 top-level directories. Language rules live under `python-engineering/`, `cli-engineering/`, `ts-engineering/`.
