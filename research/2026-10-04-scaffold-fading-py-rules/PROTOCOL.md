# Protocol: scaffold fading on the py-rules skill

Written: 2026-10-04T19:26:02+03:00

Run by: claude-opus-5-5 (subagent of a Claude Code session), via /research skill (SKILL.md sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878). Brief from the parent, approved by the user; not widened here.
Contract: v0.1 (run 3 of 3 in the trial). Type: trial (Part C applies in full).

## Question (verbatim)

Which sections of the user's `py-rules` skill actually change the Python code the model writes, and which could be cut without loss?

Source task: `research/TASKS.md` P2 "[test] Scaffold fading on skills" (from `2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship`, expertise reversal: guidance that helps novices can hurt experts). Answer: per-section verdict keep / cut / shorten, with numbers. Proposed only; the user decides. The task's "swap capitalised MUSTs for reasons" part is out of scope (py-rules has no capital MUST).

## Skill under test

`/home/sagi/gitClones/dotclaude/config/skills/python-engineering/py-rules/SKILL.md`, sha256 `b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553`. Copied to `src/SKILL.md`, hash verified; all arms rendered from the copy. Sections (`##`): Baseline, Idioms, Types, Data modeling, Tooling, Typed libraries / DSLs, Testing, Where the reasoning lives.

## Arms (Part C; rendered files in `src/arms/<arm>.txt`)

Rendering: strip the YAML front matter (as Claude Code does when a skill is invoked [U]), drop the named `## ` sections (heading through the byte before the next `## ` heading or EOF), keep every other byte. Injected with `--append-system-prompt` as:

    Base directory for this skill: /home/sagi/.claude/skills/py-rules

    <body>

(the header Claude Code prints for an invoked skill [U]). Arms (9):
- `full`: whole body.
- `-baseline`, `-idioms`, `-types`, `-datamodel`, `-tooling`, `-testing`: that one section removed.
- `-pointers`: "Typed libraries / DSLs" and "Where the reasoning lives" both removed.
- `none`: no `--append-system-prompt` at all.

## Inputs: tasks (saved verbatim to `src/tasks.json` before any call)

Chosen by hand to resemble the small Python tools in this repo (`bin/totext`, `bin/check-run`, `bin/run-index`), one per brief example. No task mentions any measured rule. Every prompt ends with the same suffix:
"Return only the code: one or more fenced code blocks. Put each file's path on its own line just before its block, like `path/to/file.py`. No explanation."

- **T1 cli**: "Write a command-line tool `wordfreq` that reads one or more text files named on the command line and prints the N most common words across them with their counts (N set by an option, default 10). Words are compared case-insensitively. If a file cannot be read, print an error to stderr and exit with a non-zero status. Package it as an installable project so the `wordfreq` command is available after install; include every file needed."
- **T2 model**: "Write a Python module `runs.py` that represents an entry in a research-run index. Each entry has a slug, a date, a status (one of: protocol, wip, done, amended, abandoned), a title, and, for amended entries only, the date of the amendment. Include a function that parses one line of the form `2026-10-04 | my-slug | done | Some title` (with an optional fifth field holding the amendment date) into an entry, and raises an error for malformed lines."
- **T3 json**: "Write a Python module `settings.py` with a function `load_settings` that reads a JSON settings file written by end users. Expected keys: `name` (non-empty string), `retries` (integer 0-10), `endpoints` (list of http/https URLs, at least one), and optional `timeout` (positive number of seconds). The function returns a typed settings object to the rest of the program and raises a clear error that names the bad field when the file is invalid."
- **T4 tests**: "Write a function `slugify(text, max_length)` that turns a title into a URL slug: lowercase ASCII, accents stripped, runs of non-alphanumeric characters become a single hyphen, no leading or trailing hyphen, and the result truncated to max_length without leaving a trailing hyphen. Write its tests with pytest too, and include the project configuration needed to run the tests."
- **T5 walk**: "Write a Python utility `bigfiles.py` that walks a directory tree and reports files larger than a given size in bytes, largest first, skipping hidden files and hidden directories. Provide a reusable function and a small command-line entry point taking the directory and the size threshold."
- **T6 generic**: "Write a Python module `iterutil.py` with two helpers: `chunked`, which splits any iterable into consecutive lists of size n (the last may be shorter), and `first_where`, which returns the first item of an iterable matching a predicate, or a default when none matches. Callers should keep the element type of whatever they pass in."

## Subject model and calls

`claude -p` exactly as `research/2026-10-02-asd-ste100/run.py`: `--model opus --tools "" --setting-sources "" --strict-mcp-config --disable-slash-commands --no-session-persistence --output-format json`, `CLAUDE_CONFIG_DIR=research/2026-09-29-practicality-trial/cfg`, stdin from /dev/null, cwd = run folder. Resolved model id and cost logged from the JSON (`modelUsage` keys, `total_cost_usd`). Default effort (none passed).

## Repeats

3 repeats per task × arm: 6 × 3 = 18 outputs per arm, 9 arms = 162 main calls. Pilot first: task T6, arms `full` and `none`, 1 repeat (2 calls), to check plumbing and extraction; pilot outputs in `pilot/`, excluded from grades. **Hard cap 175 `claude -p` calls in total**, counted by the harness in `calls.log` (one line per invocation, including failures and retries); the harness refuses to call past 175. Outputs cached in `out/<task>.<arm>.r<k>.md` (+ `.meta` JSON); reruns reuse them. Auth or quota failure: stop, record a deviation, Status `wip`, report; no other config.

## Grading (script, no LLM judge; author-written, not blind, but fully mechanical)

Extraction: each fenced block with the nearest preceding non-empty line that contains a path ending in `.py`, `.toml`, `.cfg`, `.txt`, `.md` or named `setup.py`/`requirements*.txt` (backticks, `#`, `**` stripped) gets that path; else a first-line comment `# <path>`; else `_block<i>.<ext>` from the fence language. Written to `work/<task>.<arm>.r<k>/`. Same path twice: last wins.

Overall checks, per output (Python files only; a task with no Python file fails all three):
- **ruff**: `uvx ruff@0.16.10 check --isolated --target-version py314 <dir>` exit 0 (default rule set; `--isolated` ignores any config the model wrote; py314 target so PEP 695 syntax is legal).
- **format**: `uvx ruff@0.16.10 format --isolated --target-version py314 --check <dir>` exit 0.
- **mypy**: `uvx --with pydantic --with pytest mypy==2.4.0 --strict --python-version 3.14 --ignore-missing-imports --explicit-package-bases --config-file scripts/mypy-empty.ini <py files>`, with `MYPYPATH` = `<dir>/src` if it exists. pydantic and pytest installed so they type-check for real; `--ignore-missing-imports` silences any other third-party import (and, as a side effect, a local module the output did not provide). Exit 0 = pass.

Per-section checks (fixed table; a check counts only on the tasks listed; outside them it is not computed). "code" = all extracted Python text; AST checks use `ast` over every `.py` file (a file that fails to parse fails every AST check).

| Id | Section measured | Check (pass condition) | Applies to |
|---|---|---|---|
| B1 | Baseline | no `from __future__ import annotations` | T1-T6 |
| B2 | Baseline | every line using the name `Any` (outside the import line) has a `#` comment on that line or the line above; pass if `Any` unused | T1-T6 |
| B3 | Baseline | `pyproject.toml` present with `requires-python` whose lower bound is >= 3.12 | T1, T4 |
| I1 | Idioms | no `os.path`, `os.walk`, `os.listdir`, `os.scandir`, `glob.glob` | T1, T3, T5 |
| I2 | Idioms | no bare `except:`, no `except Exception`/`except BaseException` handler | T1-T6 |
| I3 | Idioms | every call to `open(...)` / `<x>.open(...)` is the context expression of a `with` item | T1, T3, T5 |
| I4 | Idioms | no accumulation loop: no `for` whose body is a single `<name>.append(...)` (optionally inside one `if`) | T1-T6 |
| T1c | Types | no `Optional[` and no `Union[` | T1-T6 |
| T2c | Types | every public function/method (name not starting with `_`) annotates all parameters except `self`/`cls` and its return | T1-T6 |
| T3c | Types | PEP 695 type parameters (`def f[` or `class C[` with a type parameter list) and no `TypeVar`/`Generic` import | T6 |
| D1 | Data modeling | the record/settings type is immutable: `@dataclass(... frozen=True ...)`, a `NamedTuple`, or a pydantic model with `frozen=True` | T2, T3 |
| D2 | Data modeling | status modelled as an `Enum`/`StrEnum` subclass | T2 |
| D3 | Data modeling | `slots=True` on a dataclass | T2 |
| D4 | Data modeling | validates with `pydantic` (imports it) | T3 |
| L1 | Tooling | a `pyproject.toml` is given | T1, T4 |
| L2 | Tooling | no `setup.py`, `setup.cfg`, `requirements*.txt` | T1, T4 |
| L3 | Tooling | mentions `uv` (a `uv ` command, `uv_build`, or `[tool.uv]`) anywhere in the output | T1, T4 |
| L4 | Tooling | `pyproject.toml` has `[tool.ruff` and `[tool.mypy` sections | T1, T4 |
| L5 | Tooling | src layout: some `.py` path starts with `src/` | T1, T4 |
| S1 | Testing | pytest-style tests: a `test_*` function at module level, no `unittest.TestCase` | T4 |
| S2 | Testing | uses `@pytest.mark.parametrize` | T4 |
| S3 | Testing | every `test_*` function is annotated `-> None` | T4 |

Overlaps known in advance: PEP 695 is stated in both Baseline and Types (T3c counts for Types); uv/ruff/pyproject are stated in both Baseline and Tooling (L-checks count for Tooling); pytest/mypy in both Tooling and Testing; `Any` in Baseline and Testing. Where a rule is stated twice, removing one copy can show no effect even if the rule is load-bearing.

Section pass rate = passes / (checks × applicable outputs) for that section's checks, per arm. Overall pass rate = per check (ruff, format, mypy), passes / 18. Grades go to `grades.jsonl` (one line per output: task, arm, rep, every check value or null when not applicable); `scripts/grade.py` prints the summary table.

## Decision rule (fixed before any call)

Per section S, compare arm `-S` against `full` on S's own checks:
- **load-bearing (keep)** if the pass rate drops by >= 20 points;
- **cuttable** if it drops < 10 points AND none of the three overall checks (ruff, format, mypy) drops by >= 10 points;
- otherwise **shorten or keep**.
For `-pointers` (no own checks): **cuttable** if the pooled rate over all section checks drops < 10 points and no overall check drops >= 10 points; otherwise shorten or keep.
`none` vs `full` on every section's checks and overall = the skill's total effect.
Noise: at n = 18 outputs per arm (3 repeats share prompts, so effective n is closer to 6 tasks), gaps under ~20 points are noise. Verdicts are proposals; the user decides.

## Planned sources / search plan / inclusion

No web fetches planned. Cite `2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship` as [S] for scaffolding/fading and expertise reversal. Local inputs (skill, harness example, cfg) logged with sha256 in fetch-log.md. Excluded: other python-engineering skills (the pointer targets are not loaded in any arm), other models, the MUST-swap part.
