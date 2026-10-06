# QA: 2026-10-04-scaffold-fading-py-rules

QA by: Cursor (Grok 4.7), 2026-10-04 20:44 IDT
Checked: 12 [P] citations on README lines 12, 18, 30, 32, 34, 37, 46, 53, 55, 64, 77

| ID | Claim (short, ≤ 15 words) | Cited source | Verdict | Quote from source (verbatim) | Location |
|---|---|---|---|---|---|
| 12.1 | py-rules contains no capital MUST | `src/SKILL.md` | ok | "## Baseline" | `rg -n MUST src/SKILL.md` → no hits; src/SKILL.md:14 |
| 18.1 | No skill: checks 68% vs 98%, ruff 11% vs 94%, mypy 22% vs 89% | `summary.md`; n = 18 | ok | "68 (128/189)" | summary.md:12 (same row: ruff 11 (2/18), mypy 22 (4/18); full row :4 is 98, 94, 89); grades.jsonl has 18 rows per arm |
| 30.1 | The verdict table's numbers are pass rates from the summary | `summary.md`, `grades.jsonl` | ok | "Pass rate per arm (%)" | summary.md:1; decision rows match summary.md:17–23 |
| 32.1 | none minus full: sections −43/−6/−41/−60/−30/−33/−31; ruff −83; mypy −67 | `summary.md` | ok | "all-sec -31" | summary.md:25 |
| 32.2 | Mean output tokens 1,444 without the skill vs 2,843 with it | `out/*.meta` | ok | "output_tokens" | mean of usage.output_tokens: 18 none metas 1444.1, 18 full metas 2843.2 |
| 34.1 | Only B1, I1, and D4 drop; every other rule stays at 100% | per-check table, `grades.jsonl` | wrong | "L3" | summary.md:46 (tooling-removed cell 17; full 50); grades.jsonl: 1/6 on arm -tooling |
| 37.1 | PEP 695, union-with-None, mypy --strict, and uv/ruff sit in the named sections | `src/SKILL.md`; `src/arms/` | ok | "PEP 695 generics" | src/SKILL.md:17 (also :56 and :107) |
| 46.1 | T3 without data modeling is a frozen slotted dataclass, validated by hand | `out/T3.-datamodel.r1.md` | ok | "@dataclass(frozen=True, slots=True)" | out/T3.-datamodel.r1.md:31 |
| 53.1 | Skill copy sha256 starts b242e1f0 and ends 1553 | `fetch-log.md` | ok | "b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553" | fetch-log.md:20 |
| 55.1 | 164 calls, 0 errors, $9.14, 6-wide, under a 175 cap | fetch-log, calls.log, run-main.log | overstated | "162 (calls.log total 164 incl. pilot)" | fetch-log.md:27 |
| 64.1 | Isolated ruff 0.16.10 enables 415 rules, including UP, PTH, PT, BLE, I | `scripts/ruff-0.16.10-default-rules.txt` | wrong | "blind-except (BLE001)," | scripts/ruff-0.16.10-default-rules.txt:25; 413 `(CODE)` entries, file is 415 lines |
| 77.1 | The 0.16.10 rule list comes from --show-settings | `--show-settings` | not found | — | searched the rules file, fetch-log.md, PROTOCOL.md, and grade.py for "show-settings" |

Totals: ok 8 · overstated 1 · wrong 2 · not found 1 · not checkable 0

Notes: 18.1 and 32.1 match grades.jsonl fractions rounded the way summary.md rounds (difference of counts, then percent). 34.1: B1 100→72 (5 of 18, all T2/T3), I1 100→67 (all 3 T5 outputs contain os.walk), and D4 100→0 (all 3 T3) do match; L3 does not stay at 100% (full 3/6, tooling removed 1/6). The "every other rule" sentence is README line 36, introduced by the line-34 marker. 37.1: arm files drop one PEP 695 hit when baseline, types, or pointers are cut (3→2); `X | None` is src/SKILL.md:52 and, escaped, :107; `mypy --strict` is :22, :74, :93. The pointer table also names uv, ruff, and pyproject.toml (src/SKILL.md:109), which the sentence does not list. 55.1: fetch-log has 2 pilot calls, $0.11, 0 errors, main 162, $9.03, 19:28:23→19:40:03; calls.log has 164 lines; run-main.log says "cells ok 162/162; cost $9.03". "6 in parallel" and "175 cap" are not in those three files (they are scripts/run.py:123 and :25). 64.1: UP, PTH, PT, BLE, and I are in the file (413 codes, not 415). 77.1: fetch-log.md:37 says the list was saved, not that the command was `--show-settings`.
