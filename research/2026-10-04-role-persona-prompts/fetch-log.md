# Fetch log

Protocol written 2026-10-04T21:21:57+03:00. All times +03:00, from `date -Iseconds` printed in the same command as each fetch.

## Pre-protocol reads (planning, before PROTOCOL.md)

Read before 21:21:57, times not stamped per file: `research/CONTRACT.md`, `research/TASKS.md` (the P3 item), `bin/fetch-url`, `bin/check-run`, `research/2026-10-04-state-machine-mindset/{PROTOCOL,README,fetch-log,sources/INDEX}.md` (format only), and `/home/sagi/.claude/skills/research/SKILL.md` (sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878, same hash as `~/gitClones/dotclaude/config/skills/research/SKILL.md`). No web fetch before the protocol.

## Web fetches

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T21:22:28+03:00 | https://arxiv.org/pdf/2311.10054 | fetch-url | saved `2311.10054` |
| 2 | 2026-10-04T21:22:29+03:00 | https://arxiv.org/pdf/2308.07702 | fetch-url | saved `2308.07702` |
| 3 | 2026-10-04T21:22:30+03:00 | https://arxiv.org/pdf/2305.14688 | fetch-url | saved `2305.14688` |
| 4 | 2026-10-04T21:22:32+03:00 | https://arxiv.org/pdf/2305.14930 | fetch-url | saved `2305.14930` |
| 5 | 2026-10-04T21:22:38+03:00 | https://arxiv.org/pdf/2402.10811 | fetch-url | saved `2402.10811` |
| 6 | 2026-10-04T21:22:39+03:00 | https://arxiv.org/pdf/2304.05335 | fetch-url | saved `2304.05335` |
| 7 | 2026-10-04T21:22:40+03:00 | https://arxiv.org/pdf/2305.15717 | fetch-url | saved `2305.15717` |
| 8 | 2026-10-04T21:22:46+03:00 | https://arxiv.org/pdf/2201.11903 | fetch-url | saved `2201.11903` |
| 9 | 2026-10-04T21:22:46+03:00 | https://arxiv.org/pdf/2305.02301 | fetch-url | saved `2305.02301` |
| 10 | 2026-10-04T21:22:48+03:00 | https://arxiv.org/pdf/2305.04091 | fetch-url | saved `2305.04091` |
| 11 | 2026-10-04T21:22:55+03:00 | https://arxiv.org/pdf/2312.09390 | fetch-url | saved `2312.09390` |
| 12 | 2026-10-04T21:22:57+03:00 | https://arxiv.org/pdf/2406.06608 | fetch-url | saved `2406.06608` |

## Web searches (tool: cursor WebSearch)

Logged at 2026-10-04T21:26:44+03:00. The two calls were issued after fetch row 12 (21:22:57) and had returned before this line; the exact call second was not stamped (deviation).

| Time logged | Query (verbatim) | Useful hits |
|---|---|---|
| 2026-10-04T21:26:44+03:00 | weaker model execute plan written by stronger LLM chain-of-thought transfer inference no fine-tune | arXiv:2506.11578 (COPE); arXiv:2608.12307 (strong-to-weak harness); arXiv:2512.20647 (Reasoning Relay); an ICLR 2026 PDF on latent guidance (training, not prompt handoff) |
| 2026-10-04T21:26:44+03:00 | Zheng Pei Jurgens "When a Helpful Assistant Is Not Really Helpful" role prompt follow-up expert persona accuracy | arXiv HTML of 2311.10054v3; ACL anthology 2024.findings-emnlp.888; a blog (not used as [P]) claiming v1 and v3 disagree |

## Web fetches after search

| 13 | 2026-10-04T21:26:44+03:00 | https://arxiv.org/pdf/2311.10054v1 | fetch-url | saved `2311.10054v1.pdf` |
| 14 | 2026-10-04T21:26:50+03:00 | https://arxiv.org/pdf/2506.11578 | fetch-url | saved `2506.11578.pdf` |
| 15 | 2026-10-04T21:26:51+03:00 | https://arxiv.org/pdf/2512.20647 | fetch-url | saved `2512.20647.pdf` |
| 16 | 2026-10-04T21:26:56+03:00 | https://arxiv.org/pdf/2608.12307 | fetch-url | saved `2608.12307.pdf` |

Files from rows 1–12 were saved without a .pdf suffix (arxiv id as the filename) and renamed to `.pdf` at 2026-10-04T21:23:54+03:00 so `bin/totext` would accept them. Contents unchanged. `bin/totext` on those twelve PDFs finished 2026-10-04T21:23:56+03:00. `bin/totext` on the four PDFs from rows 13–16 ran just after 21:26:57 (second not stamped separately). The `.txt` files are extracts; cite the PDF.

## Local inputs

`rg` at 2026-10-04T21:22:28+03:00: `rg -n -i 'you are'` over `~/gitClones/dotclaude/config`, then `rg -n -i -e 'act as' -e 'your role' -e 'persona'` on the same tree. Hashes below were taken at 2026-10-04T21:28:24+03:00 (sha256 prefix, 16 hex).

| Path | mtime | sha256 prefix |
|---|---|---|
| `/home/sagi/gitClones/dotclaude/config/rules/delegation.md` | 2026-10-04 18:34:00 +0300 | fe9a0fecc4ed1c37 |
| `/home/sagi/gitClones/dotclaude/config/skills/if-i-could-start-over/SKILL.md` | 2026-08-31 18:53:25 +0300 | 1f3c72fd7527d9fc |
| `/home/sagi/gitClones/dotclaude/config/skills/decision-review/SKILL.md` | 2026-10-03 11:55:54 +0300 | 212a2ac8a7c992ef |
| `/home/sagi/gitClones/dotclaude/config/rules/engineering-discipline.md` | 2026-10-04 18:34:00 +0300 | 76b32fe512368b1f |
| `/home/sagi/gitClones/dotclaude/config/agents/minimalist.md` | 2026-08-31 17:34:07 +0300 | d696049f0f36e0c2 |
| `/home/sagi/gitClones/dotclaude/config/agents/sniff-detective.md` | 2026-10-03 11:55:48 +0300 | b8571a73982b956a |
| `research/2026-10-04-scaffold-fading-py-rules/README.md` | (read 21:28; hash at 21:28:24) | 9f947ba53a4b83a6 |

Not fetched, seen only as a search hit and not used: an ICLR 2026 PDF on latent guidance (training-time, outside the prompt-handoff question) and a blog restating Zheng.
