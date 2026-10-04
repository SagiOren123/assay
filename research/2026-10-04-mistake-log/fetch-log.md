# Fetch log

Protocol written 2026-10-04T14:11:46+03:00 (file mtime; see PROTOCOL.md correction note). All times +03:00.

## Web fetches (`bin/fetch-url -o sources`, one shell loop; time = `date -Iseconds` printed before each call)

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T14:11:50+03:00 | https://code.claude.com/docs/en/hooks | fetch-url (direct) | saved `hooks.html` |
| 2 | 2026-10-04T14:11:50+03:00 | https://code.claude.com/docs/en/memory | fetch-url (direct) | saved `memory.html` |
| 3 | 2026-10-04T14:11:51+03:00 | https://code.claude.com/docs/en/settings | fetch-url (direct) | saved `settings.html` (rendered text has no `cleanupPeriodDays` row; the fact was taken from rows 1–2 instead) |
| 4 | 2026-10-04T14:11:51+03:00 | https://code.claude.com/docs/en/hooks-guide | fetch-url (direct) | saved `hooks-guide.html` |
| 5 | 2026-10-04T14:11:51+03:00 | https://sre.google/sre-book/postmortem-culture/ | fetch-url (direct) | saved `postmortem-culture.html` |
| 6 | 2026-10-04T14:11:51+03:00 | https://martinfowler.com/eaaDev/EventSourcing.html | fetch-url (direct) | saved `EventSourcing.html` |

No failures. `.txt` extracts made by `scripts/totext.py` at ~14:12.

## Web searches

None. All URLs were typed from known canonical locations (code.claude.com docs paths, sre.google book path, martinfowler.com eaaDev path). No WebSearch/WebFetch tool used.

## Local inputs read (path, mtime, sha256[:16]), recorded 2026-10-04T14:17+03:00

Copied into `sources/` (see INDEX): the hookify files, `skill-telemetry.sh`, `single-source-of-truth.md`, dotclaude `config/CLAUDE.md` (copied 14:13:51 and ~14:17).

| Path | mtime | sha256[:16] |
|---|---|---|
| `research/CONTRACT.md` | 2026-10-04 13:50:07 | 4d99836a2b48675e |
| `CLAUDE.md` (assay) | 2026-10-04 13:57:34 | 4881cd454e9149ac |
| `README.md` (assay) | 2026-10-04 13:51:35 | b7905d559e25a466 |
| `research/TASKS.md` | 2026-10-04 14:14:38 (changed mid-run by someone else; read at ~14:11 and again at ~14:17) | 3f7bc4abba860569 |
| `research/RUNS.md` | 2026-10-04 14:06:04 | 30a33649369532d8 |
| `bin/check-run` | 2026-10-04 13:49:35 | d9bd54955a566536 |
| `bin/fetch-url` | 2026-10-04 04:38:19 | 87aa45baed842e15 |
| `research/2026-10-03-proven-legacy-standards/README.md` | 2026-10-04 14:03:49 | 1eca3d20bc6b35c1 |
| `research/2026-10-03-proven-legacy-standards/sources/IG-12-012.pdf` (read with `pdftotext -layout`) | 2026-10-04 05:16:40 | cde9af9c166990c0 |
| `research/2026-10-03-hidden-gems/2026-10-03-cybernetics/README.md` | 2026-10-04 14:03:49 | 917779c51c5e33fa |
| `research/2026-10-03-hidden-gems/2026-10-03-automation-human-factors/README.md` | 2026-10-04 14:03:49 | 4a0a7599ae4e3e83 |
| `research/2026-10-03-hidden-gems/2026-10-03-glp-lab-notebooks/README.md` | 2026-10-04 14:03:49 | 797318885d30ceb9 |
| `research/2026-10-03-hidden-gems/2026-10-03-double-entry-bookkeeping/README.md` | 2026-10-04 14:03:49 | e87ba30a27ff84ae |
| `research/2026-10-03-hidden-gems/2026-10-03-knowledge-management/README.md` | 2026-10-04 14:03:49 | a1d3f8eca25394e6 |
| `research/2026-09-29-context-decay/README.md` | 2026-10-04 13:57:17 | 82f368ae33efd05b |
| `research/2026-07-06-agent-orchestration/self-improvement.md` | 2026-07-06 12:07:14 | 8bff6809314e13f6 |
| `programming_books/Refactoring Improving the Design of Existing Code.epub` (Fowler et al., 1st ed., 1999, ISBN 9780133065268 per OPF; unzipped to /tmp, ch02.html read, tmp deleted; not copied) | 2026-07-15 11:36:46 | 1bbec4f65bbe3b08 (full: 1bbec4f65bbe3b0803c5ae1efea6b24e990afd07d05157115185c4efa633bad0) |
| `/home/sagi/gitClones/dotclaude/config/CLAUDE.md` (= `~/.claude/CLAUDE.md` via symlink) | 2026-10-02 10:56:48 | bdf44cceaef6dce9 |
| `/home/sagi/gitClones/dotclaude/config/rules/single-source-of-truth.md` | 2026-08-26 17:16:02 | e9418fa2a1dc9449 |
| `/home/sagi/gitClones/dotclaude/config/hooks/skill-telemetry.sh` | 2026-09-29 13:29:34 | da1c6e1a6febe7dd |
| `/home/sagi/gitClones/dotclaude/README.md` | 2026-10-03 14:11:24 | e4ad0b98af85bfeb |
| `/home/sagi/gitClones/dotclaude/config/index.md` | 2026-10-03 14:37:39 | 31c87fedba8a4a11 |
| `~/.claude/settings.json` (only the keys printed by `scripts/settings_extract.py`) | 2026-10-03 20:04:29 | 0c6e2a01184f1b5c |
| `~/.claude/plugins/installed_plugins.json` (hookify entry: version d182ca456ca0) | 2026-10-03 20:04:29 | 3264cb8629d50b5f |
| hookify `d182ca456ca0/agents/conversation-analyzer.md` | 2026-10-03 10:13:57 | 96267342d2d07887 |
| hookify `commands/hookify.md` | 2026-10-03 10:13:57 | 7560e58edc6cbb89 |
| hookify `core/config_loader.py` | 2026-10-03 10:13:57 | 9f1d083cc4388332 |
| hookify `core/rule_engine.py` | 2026-10-03 10:13:57 | 6c70424f7eafdea4 |
| hookify `hooks/hooks.json` | 2026-10-03 10:13:57 | d60651c94a42751d |
| hookify `hooks/posttooluse.py` | 2026-10-03 10:13:57 | 52f3b71247cc376f |
| hookify `examples/require-tests-stop.local.md`, `examples/dangerous-rm.local.md` | 2026-10-03 10:13:57 | f5d950883a4c20f1, fad5e3e0d5dc1f60 |
| `~/.claude/logs/skill-usage.jsonl` (row count and ts range only) | — | not hashed (live log) |
| `~/.claude/projects/*/*.jsonl` (247 files) + `*/*/subagents/*.jsonl` (128) | live | file-list sha256[:16] 0f49259e049a39df (printed by the script) |

## Local discovery commands (no web)

- `fd -t d -i hookify ~/.claude/plugins` → 3 dirs (cache with 5 versions, data dir empty, marketplace copy).
- `fd -H -g 'hookify.*.local.md' /home/sagi` excluding plugin cache → 0 rule files.
- `~/.claude/projects/*/memory` → 52 dirs, 3 non-empty.
- Transcript mining: `scripts/mine_transcripts.py --until 2026-10-04 --top 15` run at 14:14:59 (first version), re-run after normaliser fixes at ~14:16; final output `scripts/mine_transcripts.out.md`. `scripts/rg_switch.py` at ~14:17.
