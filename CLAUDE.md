# assay

Standalone research workspace on programming + AI tooling. Git repo; commit only when the user says. Work and commit on master: no branches or worktrees. Large files stay out of git (see `README.md`, "What is not in git"). Notes don't link outside it; frozen records (copied `sources/`, trial `src/`/`out/`/`prompts/`) are left as they were, broken links included.

## Layout

- `research/YYYY-MM-DD-<slug>/` — one folder per research run. **New runs follow `research/CONTRACT.md`**: `PROTOCOL.md` before any fetch, `fetch-log.md`, `sources/` + `sources/INDEX.md`, and a README with a `Status:` header. Run `bin/check-run research/<run>` before setting `Status: review`; only the user sets `done` (with a `Reviewed by:` line). A batch of related runs may sit under one parent folder with an index README (e.g. `research/2026-10-03-hidden-gems/`). `research/RUNS.md` lists every run and its status. It is a render: never hand-edit it; after changing a `Status:` line, run `bin/run-index > research/RUNS.md`. **Review queue limit:** don't start a new run while more than 5 rows of `research/RUNS.md` are `review` (`rg -c '\| review \|' research/RUNS.md`); clear the queue first (QA, then the user's review). Amending a run already in `review` is not a new run. Why: review capacity is the bottleneck (`2026-10-06-software-factories`, F9).
- `research/TASKS.md` — single queue of follow-ups from all runs (tests, research, setup); each item names its run. `research/MISSING_SOURCES.md` — documents not yet obtained. Quick lookups: plain prompt ("primary sources, cite inline"). Answers worth keeping: global `/research`, note lands here. Why: `research/2026-10-03-research-skill-vs-prompt/`.
- `stars/` — source of truth for GitHub data (see the skills below). `MY_STARRED_REPOS.md` and `TOP_REPOS.md` at the repo root are renders of it: never hand-edit.
- `arxiv-papers/` — PDFs by arXiv category; `fetch.sh` pulls more.
- `bin/totext FILE...` — text extract (PDF, HTML, EPUB; `--ocr` for scans) written as a `.txt` next to each source, for grepping; cite the original. `--help` for usage.
- `bin/check-run RUN_DIR` — contract lint (presence, not truth); `bin/run-index` — prints `research/RUNS.md`.
- `bin/fetch-url` — download a source a run couldn't fetch (honest UA → browser UA → Wayback raw); save into the run's `sources/`. `--help` for usage.
- `programming_books/` — reference books (PDF/EPUB); `INDEX.md` lists each with what it is and which task it feeds.

## Skills (project-local, `.claude/skills/`)

- `/update-stars` — sync `stars/starred.tsv` with live GitHub stars, re-render `MY_STARRED_REPOS.md`.
- `/top-repos` — ≥10k-star repo list, discovery queue, review verdicts (`skip|reference|trial`).
- `/contract-review` — audit `research/CONTRACT.md` (wording, one voice, one reading, matches `bin/check-run`, no noise); run it after any contract change.
