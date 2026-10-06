# Fetch log

Protocol written 2026-10-04T19:26:02+03:00. All times +03:00 from `date -Iseconds`. No web fetches or searches in this run (trial on local inputs).

## Pre-protocol reads (planning, before PROTOCOL.md; times not stamped per read)

- ~19:24 read `CLAUDE.md`, `README.md`, `research/CONTRACT.md`, format example `research/2026-10-04-state-machine-mindset/` (PROTOCOL, fetch-log, INDEX, README), harness example `research/2026-10-02-asd-ste100/run.py`, `bin/check-run`, `bin/run-index`, the py-rules SKILL.md, the TASKS.md item (rg), `rg` of the cognitive-apprenticeship README for fading / expertise reversal; `claude --version` = 2.1.289; `uvx ruff --version` = 0.16.10, `uvx mypy --version` = 2.4.0; `ls ~/.claude/skills` (py-rules is a symlink to the dotclaude path). Hashes below.

## Local inputs (sha256)

| Time | Path | sha256 |
|---|---|---|
| 2026-10-04T19:26:14+03:00 | `/home/sagi/gitClones/dotclaude/config/skills/python-engineering/py-rules/SKILL.md` | `b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553` |
| 2026-10-04T19:26:14+03:00 | `/home/sagi/gitClones/assay/research/CONTRACT.md` | `4d99836a2b48675e769b0a8a114f3a5210c01aab535d80ffb46858d0093fe30b` |
| 2026-10-04T19:26:14+03:00 | `/home/sagi/gitClones/assay/CLAUDE.md` | `f63eca885f9a17cd78da076822955ee1a3d395c56f43e36dfb04586c733994d9` |
| 2026-10-04T19:26:14+03:00 | `/home/sagi/gitClones/assay/research/2026-10-02-asd-ste100/run.py` | `e170130770fde7fe1862632869f40145962946f0d8452e6c0f3345c4d84b6338` |
| 2026-10-04T19:26:14+03:00 | `/home/sagi/gitClones/assay/bin/check-run` | `d9bd54955a5665364b6056a4f967f1b96d7841fb1409b4ae8882ae130f5c6fb3` |
| 2026-10-04T19:26:14+03:00 | `/home/sagi/gitClones/assay/research/2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/README.md` | `0e0454f4abdfdface241130dffdf109e39e4c55fa11dba79e2ccf80622f2a37c` |
| 2026-10-04T19:26:14+03:00 | `/home/sagi/gitClones/assay/research/2026-09-29-practicality-trial/cfg` | (directory; not hashed, read-only use as CLAUDE_CONFIG_DIR) |
| 2026-10-04T19:26:14+03:00 | `src/SKILL.md` (copy) | `b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553` |

## Harness runs

| Start | End | What | Calls | Errors | Cost (USD) |
|---|---|---|---|---|---|
| 2026-10-04T19:27:31+03:00 | 2026-10-04T19:27:58+03:00 | pilot: T6 x {full, none} x 1 (`scripts/run.py pilot`, outputs in `pilot/`, excluded) | 2 | 0 | 0.11 |
| 2026-10-04T19:28:23+03:00 | 2026-10-04T19:40:03+03:00 | main: 6 tasks x 9 arms x 3 repeats (`scripts/run.py main`, outputs in `out/`, stdout in `run-main.log`); resolved model claude-opus-5-5 for all 162 | 162 (calls.log total 164 incl. pilot) | 0 | 9.03 |

## Grading runs (local tools only, no model calls)

| Start | End | What | Result |
|---|---|---|---|
| 2026-10-04T19:40:17+03:00 | 2026-10-04T19:40:48+03:00 | `scripts/grade.py` (first) | rc 0; extraction miss on `out/T4.none.r1.md` found (README Deviations) |
| 2026-10-04T19:41:17+03:00 | 2026-10-04T19:41:46+03:00 | `scripts/grade.py` after extraction fix | rc 0; `summary.md`, `grades.jsonl` |
| (start not stamped; after the README draft) | 2026-10-04T19:44:04+03:00 | `scripts/grade.py` with mypy cache to /dev/null; also `grade.py pilot` | rc 0; `summary.md` byte-identical to previous |

Tool versions: ruff 0.16.10, mypy 2.4.0 (via `uvx`); default rule list saved in `scripts/ruff-0.16.10-default-rules.txt` (written 2026-10-04T19:28:20+03:00).
