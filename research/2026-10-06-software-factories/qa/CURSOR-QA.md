# QA task for Cursor: check one research run

You are the independent QA reviewer required by `research/CONTRACT.md` (section A4). You did not write this run. Your job:
1. check whether each selected claim marked **[P]** is really supported by the source it cites;
2. judge whether the verdict answers the question the run set out to answer.

Do not judge whether the conclusions are wise.

Repo root: `/home/sagi/gitClones/assay`. Run: `research/2026-10-06-software-factories/`. Read `research/CONTRACT.md` sections A3.4 and A4 first (2 minutes).

## Rules

- **Write only** the result file named below. Edit nothing else: not the README, not the sources, nothing.
- No web access: check only against files on disk. The only git command allowed is `git show <commit>:<path>` (read-only), and only for claims that cite a `<commit>:<path>`.
- **Every "ok" needs a verbatim quote** copied from the source file, plus its location. No quote → it is not "ok".
- Be strict. If a claim says more than the source says (a number, a scope, a certainty, "all 4 cases"), mark it **overstated**, not "ok".
- If you can't find the cited source or passage after a real search, mark **not found** and say where you looked. Don't guess.
- README line numbers below are for README sha256 `f5e44006b3086f10…` (`sha256sum README.md`). If the hash differs, stop and say so in the output file.

## Part 1: [P] claims

Each line number below is a line in the run's `README.md`. On each line, **check every [P] marker separately** (a line can hold several). Give each one an ID `<line>.<n>` (n = 1, 2, … in reading order).

- **Verdict lines (all of them):** 18, 21, 22, 23, 24, 25
- **Others:** 50, 65, 110, 129, 168, 185

Where to look:
- `sources/`: PDFs and HTML, most with a `.txt` extract beside them; search the `.txt`. Listed in `sources/INDEX.md`.
- **Stripe** claims cite `*.body.txt` line numbers ("pt 1" = `minions-stripes-one-shot-end-to-end-coding-agents.body.txt`, "pt 2" = the `-part-2.body.txt`).
- **Spotify** claims cite line numbers in the `.txt` extracts: "Honk 1–4" are the `spotifys-background-coding-agent-part-1` / `context-engineering-…-part-2` / `feedback-loops-…-part-3` / `background-coding-agents-dataset-migrations-honk-part-4` files; "Jun 2026" = `code-with-claude-coding-is-no-longer-the-constraint.txt`; "Sep 2026" = `ai-changed-how-spotify-builds-….txt`.
- **StrongDM** "home" = `factory.strongdm.ai.txt`, "blog" = `the-strongdm-software-factory-….txt`; also `principles.md`, `dtu.md`, `shift-work.md`, `llms.txt`.
- **Cusumano 1991** cites PDF pages; the printed page = PDF page − 2. The `.txt` extracts are separated into pages by form feeds.
- **Line 168**: its [P] cites `scripts/review-queue.out.txt`. The same row also quotes `af568be:research/TASKS.md`; check that quote as `168.2` with `git -C ~/gitClones/assay show af568be:research/TASKS.md` (also allowed, read-only).
- The **DORA PDF** text extract is laid out in columns: a quote may be split across columns or lines. Search for a distinctive 3–4 word piece, then read the area around it.

## Part 2: scope

Read the question in `PROTOCOL.md` ("Question" section) and the README `## Verdict`. Answer **yes**, **partly** or **no**: does the verdict answer the question as asked? The question has three parts: (a) new paradigm or reassembly, (b) what genuinely changes when the worker is an agent, (c) where the bottleneck moves. Say which parts are answered, and what is missing or answered instead.

## Output format (exactly this)

File: `research/2026-10-06-software-factories/qa/software-factories.md`

```
# QA: 2026-10-06-software-factories

QA by: <tool + model name>, <date and time>
README sha256: <first 16 hex>
Checked: <N> [P] claims on README lines <list>

| ID | Claim (short, ≤ 15 words) | Cited source | Verdict | Quote from source (verbatim) | Location |
|---|---|---|---|---|---|
| 18.1 | ... | sources/x.pdf p. 12 | ok | "exact words copied from the .txt" | sources/x.txt:1234 |

Totals: ok <n> · overstated <n> · wrong <n> · not found <n> · not checkable <n>

Scope: yes | partly | no — <(a)/(b)/(c): one line each>

Notes: <only problems worth a human look, one line each>

## Draft A4 statement
QA by: <tool + model name>, <date>. Checked: <N> [P] claims (all in Verdict + 6 others) against sources/.
Result: <n ok / n wrong / n not found> (overstated counted as wrong). Reproduce section followed: no (run outside a group folder; reproduction not required), outcome: —.
Scope: the verdict answers the PROTOCOL.md question as asked: <yes | partly | no> — <one line>.
```

- **Verdict values:** `ok`, `overstated`, `wrong`, `not found`, `not checkable`.
- **Location:** `file:line` in the file you searched (`rg -n` gives it).
- **Quote:** at most ~30 words, copied exactly, so a reviewer can find it with a text search.

When the file is written, stop. A reviewer (Opus) will spot-check your quotes against the files and re-read every row that is not "ok".

## For the reviewer (not for Cursor)

Selection: all [P] lines in `## Verdict` (18, 21–25), plus 5 [P] lines sampled with `random.Random(20261006)` from the rest of the README, excluding Deviations and amendments (50, 65, 110, 129, 185), plus line 168 (F9), added on purpose for the v0.2 field test: a [P] claim about local repo files cited as commit + path. Written 2026-10-06.

Review plan:
- `rg -F` each quote in its stated file.
- Read every row that is not "ok", plus 3 random "ok" rows.
- Paste the draft A4 statement into the README as `## QA statement` (after Relation to earlier runs), adding the reviewer's own check in one line.

Status handling: the run is already `done` (set by the user without A4). If any [P] claim is wrong or overstated, amend it (CONTRACT.md A3.9) and set Status back to `review`, as the contract requires for a [P] change after `done`.
