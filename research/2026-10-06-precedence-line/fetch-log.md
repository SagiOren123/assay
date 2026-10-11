# Fetch log

No web fetches planned. Local inputs read, with sha256 or commit.

| Time | Input | Method | Result |
|---|---|---|---|
| 2026-10-06T19:11:02+03:00 | dotclaude `config/` (41 files listed by `git ls-tree -r 2681625 config`) | listed; swept with `rg` (row below); only candidate files read in full; live tree diffed vs commit | `2681625`; `git diff --stat 2681625 -- config` empty |
| 2026-10-06T19:11:02+03:00 | `~/.claude/settings.json` (`outputStyle`, `enabledPlugins`) | jq | mtime 2026-10-06 17:05:17.198837343 +0300 |
| 2026-10-06T19:11:02+03:00 | `~/gitClones/assay/CLAUDE.md` | read | sha256 c02d6a0f3ad840f2148f3ef7a3d384695baa3bf8236cfe27562c2052af207168 |
| 2026-10-06T19:11:02+03:00 | `~/gitClones/codegraph-scip/AGENTS.md` (+ CLAUDE.md) | read l.232–287 and `rg commit` | sha256 23b4ae458ac06908d9be29c302eb79f4fb317f951b1f9ef252d98cb8c9ce4673; repo HEAD 162c1ac4 |
| 2026-10-06T19:11:02+03:00 | `~/gitClones/dotclaude/CLAUDE.md` | read | dotclaude `2681625` |
| 2026-10-06T19:11:02+03:00 | search: `rg -n -i` on summary/wrap-up/concise/terse/verbose/explain, ask/stop and ask/confirm, subagent/delegate, commit, always/never/must over the files above | rg | 612 lines; filtered by hand to ~70 (reply/ask/delegate/commit) |
| 2026-10-06T19:11:02+03:00 | learning-output-style plugin (marketplace copy, not a git repo) | cp to `sources/` | session-start.sh sha256 2b2ef02f…; hooks.json sha256 2f572554… |
| 2026-10-06T19:13:43+03:00 | `~/.claude/projects/*/*.jsonl` (user transcripts) | `scripts/candidates.py` | 215 candidates → `src/candidates.tsv`; selection `src/inputs-selection.md` |
| 2026-10-06T19:13:43+03:00 | harness: smoke, 48 replies, 48 judge calls | `scripts/harness.py` | one ISO row per call in `calls.log` |
