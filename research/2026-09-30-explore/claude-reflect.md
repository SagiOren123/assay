# BayramAnnakov/claude-reflect

1.7k stars, MIT, v3.2.0, last push 2026-09-20. A Claude Code plugin in Python, about 5.6k lines of scripts and commands. Cloned to `repos/claude-reflect`.

- **What it is**: learns from your corrections in two stages.
  - **Capture**: a `UserPromptSubmit` hook (`scripts/capture_learning.py`) regex-matches corrections ("no, use X", "don't…"), praise, and `remember:` markers. It queues them per project. More hooks run at `SessionStart`, `PreCompact`, and `PostToolUse(Bash)` (a reminder after `git commit`).
  - **Apply**: `/reflect` (`commands/reflect.md`, 1.5k lines) filters the queue semantically with `claude -p` subprocesses, then asks you to approve each learning. Approved entries are written to `~/.claude/CLAUDE.md`, `~/.claude/rules/*.md`, `./CLAUDE.md`, `.claude/rules/`, `.claude/commands/`, and `AGENTS.md`.
  - **Extras**: `/reflect --scan-history` mines past `~/.claude/projects/*.jsonl`. `/reflect-skills` suggests commands for repeated requests.
- **Adds to / replaces**:
  - It would fill TOOLS.md §2, where no memory tool is chosen. `autoMemoryEnabled: false`, and `continuous-learning-v2`, `remember` and `knowledge-ops` are `installed: false`.
  - `/reflect-skills` overlaps `~/.claude/hooks/skill-telemetry.sh`, which measures real use. It also overlaps the hookify `conversation-analyzer` agent, which mines transcripts for behavior worth a hook.
- **Verdict**: **reference**. Its write targets are catalog-deployed copies:
  - `~/.claude/rules/*.md` comes from `custom/rules/` and `~/.claude/CLAUDE.md` from `custom/CLAUDE.md`. Both get overwritten on the next sync, which breaks `single-source-of-truth.md`.
  - `ssot-guard.sh` warns only on the rules. `CLAUDE.md` has no tracker row, so the guard misses it.
  - The capture hook also adds a Python process to every prompt, and memory is off on purpose.
- **Proposed changes** (proposals only):
  1. **TOOLS.md §2 note**: correct it (text below). The current sentence says it syncs "into `CLAUDE.md`" only. It also writes `~/.claude/rules/*.md` and skill files, and `ssot-guard` catches only part of that.
  2. **Idea to borrow, not install**: run a one-off manual pass that does what `--scan-history` does over your transcripts. Grep `~/.claude/projects/*.jsonl` user turns for `no,|don't|actually|remember:`. Turn recurring corrections into edits of `custom/rules/*.md` or `custom/CLAUDE.md`, the sources, then sync. This fits the existing §20 row "History recall (`rg` over transcripts)". It needs no new trial row.
  3. **Remove the clone** `repos/claude-reflect`; nothing will source from it.
- **Trial matchup**: n/a.
- **Sources**:
  - `repos/claude-reflect/hooks/hooks.json`
  - `repos/claude-reflect/scripts/capture_learning.py`
  - `repos/claude-reflect/commands/reflect.md` (target table, lines 23–72)
  - `repos/claude-reflect/scripts/lib/semantic_detector.py` (`claude -p` subprocess)
  - https://github.com/BayramAnnakov/claude-reflect
