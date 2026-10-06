# Scaffold fading on the py-rules skill (2026-10-04)

Status: done
Reviewed by: sagi, 2026-10-06
Date: 2026-10-04 (run); no web sources (local trial)
Run by: claude-opus-5-5 (subagent of a Claude Code session), via /research skill (SKILL.md sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878)
Contract: v0.1
Type: trial
Subject model: `opus` resolved to `claude-opus-5-5` in all 164 calls (from `modelUsage` in each JSON result); default effort; Claude Code `2.1.289 (Claude Code)`

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): which sections of the user's `py-rules` skill actually change the Python code the model writes, and which could be cut without loss? Source task: `research/TASKS.md` P2 "[test] Scaffold fading on skills". The task's other half, "swap capitalised MUSTs for a stated reason", is out of scope: py-rules has no capital MUST [P: `src/SKILL.md`, `rg MUST` finds none].

Method in one line: 9 arms (whole skill, each of 6 sections removed, the two pointer sections removed, no skill) × 6 small Python tasks × 3 repeats, isolated `claude -p` on opus, graded by script only (ruff, ruff format, mypy --strict, and 22 per-section checks fixed in PROTOCOL.md before any call).

## Verdict

**The skill as a whole changes the code a lot; almost no single section does on its own.** With no skill, the section checks pass 68% vs 98% with the full skill, ruff passes 11% vs 94% and mypy --strict 22% vs 89% [P: `summary.md`, n = 18 per arm]. Removing any one section moves its own checks by 0 to 20 points. By the decision rule fixed in PROTOCOL.md: **Data modeling is load-bearing; Idioms, Types, Testing and the two pointer sections are cuttable; Baseline and Tooling are "shorten or keep".** Confidence: **low to medium.** The total effect is large and consistent; the per-section effects sit at or under the ~20-point noise floor, and the one load-bearing verdict rests on 3 outputs of one task.

| Section removed | Own checks: full | Own checks: removed | Delta | ruff Δ | format Δ | mypy Δ | Rule verdict | n (check evaluations) |
|---|---|---|---|---|---|---|---|---|
| Baseline | 100 | 88 | −12 | +6 | −6 | 0 | shorten or keep | 42 |
| Idioms | 100 | 94 | −6 | +6 | −6 | 0 | **cuttable** | 54 |
| Types | 100 | 100 | 0 | −6 | +11 | +6 | **cuttable** | 39 |
| Data modeling | 100 | 80 | −20 | 0 | −17 | +6 | **load-bearing (keep)** | 15 |
| Tooling | 90 | 83 | −7 | 0 | −17 | 0 | shorten or keep (format Δ only) | 30 |
| Testing | 100 | 100 | 0 | +6 | +11 | +6 | **cuttable** | 9 |
| Typed libraries / DSLs + Where the reasoning lives (pooled over all section checks) | 98 | 97 | −1 | 0 | +17 | +6 | **cuttable** | 189 |

All numbers are pass rates in % [P: `summary.md`, from `grades.jsonl`]. Overall checks are per output, n = 18 per arm (6 tasks × 3 repeats). **Noise statement:** at n = 18 per arm, and with the 3 repeats sharing a prompt (effective n nearer 6 tasks), gaps under ~20 points are noise. The format column swings from −17 to +17 between arms that differ only in a section that says nothing about layout (−tooling −17, −pointers +17), which shows that noise directly. So the two "shorten or keep" verdicts that come from a format drop alone (Tooling) are noise by the run's own standard.

**Total effect (none − full, points):** Baseline −43, Idioms −6, Types −41, Data modeling −60, Tooling −30, Testing −33, all section checks −31; ruff −83, format −6, mypy −67 [P: `summary.md`]. Output length also halves without the skill: 1,444 vs 2,843 mean output tokens per call [P: `out/*.meta`].

**What sits behind the per-section numbers** (per check, not part of the decision rule) [P: `summary.md` per-check table, `grades.jsonl`]:
- Three single rules show a clear drop when their only copy goes: Baseline's "do not add `from __future__ import annotations`" (B1: 100 → 72; 5 of 18 outputs, all in T2/T3, re-add it); Idioms' "`pathlib.Path`, not `os.path`" (I1: 100 → 67; all 3 T5 outputs go back to `os.walk`); Data modeling's "validate external data with pydantic" (D4: 100 → 0; all 3 T3 outputs switch to a hand-validated frozen dataclass).
- Every other measured rule, except L3 (mentions `uv`; never above 3/6 in any arm, so this ablation can't price it; amended 2026-10-06), holds at 100% when its section is removed, though `none` fails it: PEP 695 generics (T3c none 0%), `X | None` (T1c none 78%), annotated public functions (T2c none 50%), `Enum` status and `slots=True` (D2, D3 none 0%), `[tool.ruff]`+`[tool.mypy]` in pyproject (L4 none 0%), tests annotated `-> None` (S3 none 0%).
- Inference: most of those rules are stated more than once in the skill, so one copy survives each single-section cut. PEP 695 is in Baseline and Types and the pointer table; `X | None` in Types and the pointer table; `mypy --strict` in Baseline, Tooling and Testing; uv/ruff/pyproject in Baseline and Tooling [P: `src/SKILL.md`; `rg` counts per arm file in `src/arms/`]. ~~The protocol named these overlaps in advance.~~ The protocol named some of these overlaps in advance: PEP 695 in Baseline and Types, uv/ruff/pyproject in Baseline and Tooling, pytest/mypy in Tooling and Testing [P: `PROTOCOL.md` line 88]. The pointer-table copies, `X | None` in Types, and `mypy --strict` in Baseline were found after the run (amended 2026-10-06). A one-section-at-a-time ablation cannot price a rule that is stated twice. Another reading fits the data too: once any Python skill is loaded, the model may write "modern strict Python" from the general framing (inference, untested here).

### Proposed cuts (proposed only; the user decides)

Inference, based on the table above and the per-check rows:
1. **Cut "Typed libraries / DSLs" and "Where the reasoning lives"** (−1 point pooled, no overall check worse). Caveat: in this harness the pointer targets were never loadable (`--tools ""`), so the run cannot see whether the pointers help when the model can open the other skills. In real use they are routing hints, not rules; the "Where the reasoning lives" table also repeats rule keywords (`X | None`, PEP 695) that may be propping up other cuts.
2. **Cut or merge Testing** (0 points). Its rules held without it because Tooling and Baseline also require `mypy --strict` on tests; T4 is the only task it applies to (n = 9 check evaluations).
3. **Shorten Types and Idioms instead of cutting them whole.** Rule verdict: cuttable. But Idioms' `pathlib` line is the only copy of a rule that clearly moves (I1 −33), so keep that line. Types' unique content (`Protocol`, "annotate at boundaries") was not measured.
4. **Keep the `__future__` line in Baseline** (B1 −28, its only copy). Rest of Baseline: shorten (the uv/ruff line duplicates Tooling).
5. **Data modeling: keep, or decide on the pydantic rule on its own merits.** Its load-bearing verdict comes from one rule on one task (D4, 3/3 → 0/3). Without the section the model still wrote a frozen, slotted dataclass with hand validation for T3 [P: `out/T3.-datamodel.r1.md`]. Whether pydantic is the better answer is a preference the checks do not judge.
6. **Tooling: shorten or keep.** Its only drop is in `ruff format` (−17), which is noise by the run's own standard. Its own checks moved −7.

What would change this: removing *pairs* of overlapping sections (e.g. Baseline+Types, Tooling+Testing), more tasks per section (Testing and Data modeling have 1-2 applicable tasks), and a run where the pointer skills are loadable.

## Method (as run)

- **Skill:** `src/SKILL.md`, copied from dotclaude, sha256 `b242e1f0…1553` verified [P: `fetch-log.md`]. Arms rendered by `scripts/run.py render` into `src/arms/<arm>.txt`: front matter stripped, the named `## ` sections cut, every other byte kept (checked: `full.txt` = SKILL.md body + header). Injected with `--append-system-prompt` behind `Base directory for this skill: /home/sagi/.claude/skills/py-rules` (the invoked-skill header form [U]: from memory of how Claude Code shows a loaded skill, not checked against its source). `none` passes no system addition.
- **Tasks:** 6, in `src/tasks.json`, saved before any call (CLI with packaging, record model, untrusted JSON settings, function + pytest, directory walk, generic helpers). None names a measured rule.
- **Calls:** `scripts/run.py pilot` (T6 × full/none, 2 calls, outputs in `pilot/`, excluded), then `scripts/run.py main` (162 calls, 6 in parallel, 19:28:23 → 19:40:03). 164 `claude -p` calls in total, under the 175 cap; 0 errors; cost $0.11 + $9.03 = **$9.14** [P: `fetch-log.md`, `calls.log`, `run-main.log`].
- **Grading rubric:** `scripts/grade.py`, no LLM judge. Author-written and not blind, but mechanical and fixed in PROTOCOL.md before any call. Extraction → `work/`; ruff 0.16.10 `check --isolated --target-version py314`, `format --check`, mypy 2.4.0 `--strict --python-version 3.14 --ignore-missing-imports` with pydantic and pytest installed (`--ignore-missing-imports` silences other third-party imports and, as a side effect, any local module an output forgot to include); 22 per-section checks, each counted only on the tasks named in PROTOCOL.md. Grades in `grades.jsonl` (one row per output); the summary table in `summary.md`.
- **Repeats:** 3 per task × arm; n = 18 outputs per arm.
- **Selection:** all 162 main outputs graded; nothing dropped.

### Deviations (dated, append-only)

- 2026-10-04 19:41: **extraction fix after the first grading.** PROTOCOL's rule ("nearest preceding non-empty line containing a path") missed one output (`out/T4.none.r1.md`) that put each file path in its own fenced block. `grade.py` now treats a fence holding only a path as the name of the next block, and the run was regraded. Only that output changed. Effect: `none` Tooling 53 → 60, all-sec 67 → 68; no verdict changed. The first summary is quoted in this paragraph; the file was overwritten.
- 2026-10-04: mypy called as `uvx … mypy@2.4.0` rather than PROTOCOL's `mypy==2.4.0` (uvx syntax); same version.
- 2026-10-04: **ruff's "default rules" are broad in 0.16.10.** 415 rules enabled with `--isolated`, including `UP` (pyupgrade: flags `Optional`, `TypeVar` generics, `typing.List`), `PTH`, `PT`, `BLE`, `I` [P: `scripts/ruff-0.16.10-default-rules.txt`]. PROTOCOL assumed the older small default (E/F), as in [U] memory of ruff < 0.16. So the ruff column overlaps the Types and Idioms checks. This is not a change of plan (the command is as written), but it explains why ruff moves so much in `none`.
- 2026-10-04 19:44: grader housekeeping: mypy `--cache-dir` moved from `work/<output>/.mypy_cache` to `/dev/null` (caches had grown `work/` to 646 MB). Regraded; `summary.md` came out byte-identical (`diff` empty).
- Grader cosmetic: `NO_COLOR=1` added to tool calls after the pilot so logs in `grades.jsonl` carry no ANSI codes. Results unaffected.

## Background and lessons (inference)

- The source task comes from expertise reversal: guidance that helps novices becomes redundant or harmful for experts (Kalyuga et al. 2003), and gradual fading beats an abrupt switch (Renkl et al. 2002, via Kalyuga) [S: `2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship/README.md`, rows "Expertise reversal" and "Guidance fading"]. Inference: for opus on these tasks, the skill as a whole is not redundant. It moves ruff and mypy pass rates by 67-83 points. Its sections are redundant *with each other*, so you can fade it by removing duplicated statements. Removing whole topics is the wrong cut.
- Inference: the skill also roughly doubles output length (1,444 → 2,843 tokens), partly from unrequested tests (2 of 12 non-test-task outputs in `full`, 0 in `none`) [P: `grades.jsonl` file lists]. This trial does not measure whether that is wanted.
- One real defect recurred whatever the arm. In T2, 11 of 27 outputs across 7 arms (all 3 `none` outputs among them) named a dataclass field `date` with type `date`, which mypy rejects ("Variable … is not valid as a type") [P: `grades.jsonl` `tool_log`]. Inference: the skill neither causes nor prevents it. It accounts for most of the remaining mypy failures with the skill loaded.

## Unverified / caveats

- [U] The invoked-skill header (`Base directory for this skill: …`) and the front-matter stripping are from memory of Claude Code's behaviour, not checked against its source. Real loading may differ, e.g. the skill may arrive as a user-turn message, not a system-prompt addition.
- [U] ruff's default set before 0.16 (memory). The 0.16.10 set itself is [P] from `--show-settings`.
- The checks are presence checks on text and AST. They do not judge whether the code is correct or good (no pytest run). The rubric was written by the same agent that ran the trial, not blind.
- Per-section n is small: Testing has 9 check evaluations (one task), Data modeling 15. The Data modeling verdict rests on D4 alone: 3 outputs, one task, one prompt.
- The pooled section rate dilutes single-rule effects: checks that pass 100% even in `none` (I2, I3, D1, L2, S1, S2) are not sensitive. The per-check rows are reported for that reason but are not part of the fixed rule.
- One model (opus), default effort, one Claude Code version; the task says to repeat on each model upgrade.
- The pointer sections could not do their job here (no tools, other skills not loadable).

## Reproduce

From the assay root, with `claude` logged in through `research/2026-09-29-practicality-trial/cfg`, and `uv` on PATH:

```
R=research/2026-10-04-scaffold-fading-py-rules
python3 $R/scripts/run.py render   # rebuilds src/arms/ from src/SKILL.md (hash-checked)
python3 $R/scripts/run.py pilot    # reuses pilot/ if present
python3 $R/scripts/run.py main     # reuses every cached out/*.md; only missing cells call claude -p
python3 $R/scripts/grade.py > $R/summary.md   # regrades out/ deterministically
```

With `out/` present, no model is called and `summary.md` must come out identical. A fresh replication deletes `out/` and `calls.log` (162 + 2 calls of `opus`, about $9). "Same result" means: `none` far below `full` on ruff, mypy and pooled section checks (≥ 20 points); no single-section removal costs ≥ 20 points except possibly Data modeling via the pydantic check; and the same three single-rule drops (B1, I1, D4). Exact percentages will differ.

## Relation to earlier runs

- **Extends** `2026-10-03-hidden-gems/2026-10-03-cognitive-apprenticeship` (fading, expertise reversal) [S] with the first measured fade of one skill. For this skill and model, it finds redundancy *between* sections, not over-instruction of the model.
- **Follows** the harness of `2026-10-02-asd-ste100` (isolated `claude -p`, cached outputs), with a script grader instead of an LLM judge.
- New coverage otherwise.

## Contract overhead (for the v0.1 trial review)

Wall clock 19:23:59 → 19:44:26 (+03:00), about 22 min, of which the model calls ran unattended for 12 min. Estimates (rough; thinking between calls cannot be separated): PROTOCOL.md about 3 min (design of tasks, checks and decision rule happened while writing it, and Part C forces exactly that, so most of it is trial design rather than overhead); fetch-log.md about 2 min (hash table generated in one command, harness rows appended as one line each); sources/INDEX.md under 1 min (empty, says why); Part C setup (tasks.json, arm rendering, run.py, grade.py) about 6 min, which is the trial itself. Contract-only overhead: about 6 min of 22 (~27%). `bin/check-run` passed on the first try (exit 0); it caught no gap.

Contract friction for trials:
- `fetch-log.md` is shaped for web fetches. A trial's "fetches" are model calls, and logging them one per row (164 rows) would be noise. One row per harness run, plus `calls.log` with one timestamp per call, worked; the contract could say so.
- `check-run` checks a trial only for the words "rubric" and "repeat" in the README. It cannot see that `src/tasks.json` predates the first call, or that the PROTOCOL was not edited after it (no mtime/hash check against `calls.log`).
- `sources/INDEX.md` is required in spirit but empty for a local trial. A `Skipped:` line would be cleaner, but `sources` is not in the skippable list.
- "Never edited after the first fetch" vs grader bugs found after grading: the contract has no slot for "the protocol's rule was implemented wrongly". This run logged it as a deviation; the contract could name that case.

## Amendments

- **2026-10-06, two Verdict sentences corrected (QA findings).**
  - Line 37 was: "Every other measured rule holds at 100% when its section is removed". L3 (Tooling: mentions `uv`) is 3/6 in `full`, 1/6 in `-tooling` and 0/6 in `none`, and never above 3/6 in any arm [P: `grades.jsonl`, recomputed by the parent session]. It is now named as the exception.
  - Line 38 was: "The protocol named these overlaps in advance." PROTOCOL.md line 88 names three of them; the others were found after the run.

  The verdict and the proposed cuts are unchanged. Changed by the parent session at the user's request; reviewed by the user the same day.

## QA statement
QA by: claude-opus-5-5 (QA subagent of a Claude Code session), 2026-10-06. Checked: 26 claims (all 21 result claims in Verdict, lines 19-38, counting each table row on lines 23-29 as one; plus 5 others picked with `shuf -n 5` from a list of 14 numeric/result claims outside Verdict: lines 56, 57, 59, 73, 80) against the run's data files (`grades.jsonl`, `summary.md`, `out/*.meta`, `pilot/*.meta`, `calls.log`, `run-main.log`, `fetch-log.md`, `src/SKILL.md`, `src/arms/`, `PROTOCOL.md`, `scripts/grade.py`), recomputed with a throwaway script.
Result: 24 ok / 2 wrong / 0 not found. Reproduce section followed: no.

- Line 37, "Every other measured rule holds at 100% when its section is removed": not true for L3 (Tooling). `grades.jsonl`: L3 is 50% in `full` and 17% in `-tooling` (0% in `none`). It never reaches 100% in any arm, and `-baseline`, `-datamodel` and `-pointers` also score 17%, so the drop is probably noise, but the sentence leaves it out. This does not change a verdict: Tooling's own-check delta of −7 already includes it.
- Line 38, "The protocol named these overlaps in advance": only partly true. `PROTOCOL.md` line 88 names PEP 695 in Baseline+Types, uv/ruff/pyproject in Baseline+Tooling, and pytest/mypy in Tooling+Testing (plus `Any` in Baseline+Testing). It does not name the copies in the "Where the reasoning lives" pointer table, `X | None` in Types+pointer table, or `mypy --strict` in Baseline. The overlaps themselves are correct per `src/SKILL.md` lines 17, 22, 28-29, 52, 56, 73-75, 93, 107, 109.
- Note (counted ok): `summary.md` computes deltas from unrounded rates, so a few differ by 1 point from subtracting the rounded percentages (e.g. Types ruff Δ −6 vs 89−94 = −5). The README matches `summary.md`.
