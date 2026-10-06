# QA task for Cursor: check [P] claims in 3 research runs

You are the independent QA reviewer required by `research/CONTRACT.md` (section A4). You did not write these runs. Your only job: check whether each selected claim marked **[P]** is really supported by the source it cites. Do not judge whether the conclusions are wise.

Repo root: `/home/sagi/gitClones/assay`. Read `research/CONTRACT.md` sections A3.4 and A4 first (2 minutes).

## Rules

- **Write only** the three result files named below, in `research/2026-10-04-research-scheme/qa/`. Edit nothing else: not the READMEs, not the sources, nothing.
- No git commands. No web access: check only against files on disk.
- **Every "ok" needs a verbatim quote** copied from the source file, plus its location. No quote → it is not "ok".
- Be strict. If a claim says more than the source says (a number, a scope, a certainty), mark it **overstated**, not "ok".
- If you can't find the cited source or the passage after a real search, mark **not found** and say where you looked. Don't guess.

## What to check

Each line number below is a line in that run's `README.md`. On each line, **check every [P] marker separately** (a line can hold several). Give each one an ID `<line>.<n>` (n = 1, 2, … in reading order).

### Run A: `research/2026-10-04-mistake-log/`
- Lines: 17, 18, 19, 22, 34, 39, 43, 50, 115
- Sources: `sources/` (PDF/HTML/EPUB, most with a `.txt` extract beside them: search the `.txt`), listed in `sources/INDEX.md`. Some [P] claims cite script outputs in `scripts/*.out*` or a local file path given in the claim; check those files instead.
- Output: `qa/mistake-log.md`

### Run B: `research/2026-10-04-state-machine-mindset/`
- Lines: 21, 22, 23, 24, 25, 26, 27, 28, 30, 51, 52, 53, 61, 63
- Sources: `sources/` with `.txt` extracts, listed in `sources/INDEX.md`; `scripts/state-inventory.out.txt`. Some claims cite another run's `sources/` (e.g. `../2026-10-03-hidden-gems/2026-10-03-agent-communication/sources/`) or a local book in `programming_books/` (search its `.txt` if one exists; otherwise mark "not checkable: no text extract" and move on).
- Output: `qa/state-machine-mindset.md`

### Run C: `research/2026-10-04-scaffold-fading-py-rules/` (an A/B trial, no web sources)
- Lines: 12, 18, 30, 32, 34, 37, 46, 53, 55, 64, 77
- Its [P] claims cite its own files: `src/` (skill copy, tasks, arms), `out/` (raw outputs), `grades.jsonl`, `summary.md`, `calls.log`, `fetch-log.md`. For a number, recompute it from `grades.jsonl` if you can (say how) or find it in `summary.md`.
- Output: `qa/scaffold-fading-py-rules.md`

## Output format (one file per run, exactly this)

```
# QA: <run folder>

QA by: <tool + model name>, <date and time>
Checked: <N> [P] claims on README lines <list>

| ID | Claim (short, ≤ 15 words) | Cited source | Verdict | Quote from source (verbatim) | Location |
|---|---|---|---|---|---|
| 17.1 | ... | sources/x.pdf p. 20 | ok | "exact words copied from the .txt" | sources/x.txt:1234 |
| 17.2 | ... | ... | overstated | "what the source actually says" | sources/y.txt:88 |
| 18.1 | ... | ... | not found | — | searched sources/y.txt for "…", "…" |

Totals: ok <n> · overstated <n> · wrong <n> · not found <n> · not checkable <n>

Notes: <only problems worth a human look, one line each>
```

- **Verdict values:** `ok`, `overstated`, `wrong`, `not found`, `not checkable`.
- **Location:** `file:line` in the file you searched (for a `.txt` extract, its line number; `rg -n` gives it). For `grades.jsonl` recounts, write the command or method instead.
- **Quote:** at most ~30 words, copied exactly, so a reviewer can find it with a text search.

When all three files are written, stop. A reviewer (Opus) will spot-check your quotes against the files and re-read every non-"ok" row.

## For the reviewer (not for Cursor)

Selection: all lines with [P] in each run's `## Verdict` section, plus 5 other [P] lines sampled with `random.Random(20261004)` in run order A, B, C (2026-10-04). Review plan: `rg -F` each quote in its stated file; read every non-"ok" row and 3 random "ok" rows per run; then write each run's A4 QA statement.
