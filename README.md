# assay

A personal research workspace on programming and AI tooling. Each research run asks one question, checks the answer against primary sources, and records what held up. The name comes from assaying ore: testing how pure it is before trusting it.

## Where to start

- [`research/TASKS.md`](research/TASKS.md): what to do next, in priority order.
- [`research/RUNS.md`](research/RUNS.md): every run with its status (`wip`, `done` …), generated from the runs' READMEs.
- `research/YYYY-MM-DD-<slug>/README.md`: one note per run, with the question, method, verdict and caveats.
- [`programming_books/INDEX.md`](programming_books/INDEX.md): the local reference books and which tasks they feed.
- [`CLAUDE.md`](CLAUDE.md): the full folder layout and the conventions agents follow here.

## How a run is recorded

Every new run follows [`research/CONTRACT.md`](research/CONTRACT.md), which lists what must be recorded so the run can be checked and redone: a protocol written before any fetching, a fetch log, sources, a verdict with its confidence, Reproduce steps, and dated amendments. The layout is up to each run. `bin/check-run` checks that the required parts are present; the contract also requires a second agent to check the claims later (not yet done for any run). The contract is a trial (v0.1), to be reviewed after 3 runs.

## How claims are marked

Runs from 2026-10-03 on mark each claim with one of three markers (older runs predate them):

- **[P]** means checked against a primary source. A copy of the source is in the run's `sources/`, listed in `sources/INDEX.md`.
- **[S]** means taken from a secondary source.
- **[U]** means unverified, for example written from memory. These claims are listed again in each note's "Unverified / caveats" section.

Documents not yet obtained are listed in [`research/MISSING_SOURCES.md`](research/MISSING_SOURCES.md).

## What is not in git

Large or third-party files stay local and are listed in `.gitignore`:

- the arXiv PDFs in `arxiv-papers/pdfs/`;
- the books in `programming_books/`;
- the copies of sources in every run's `sources/` folder, at any depth (each folder's `INDEX.md` is kept). Some were bought or are licensed.

These have no separate backup. The indexes are kept in git, so you can see what is missing and fetch it again:

- `arxiv-papers/fetch.sh` fetches the *most recent* papers per category; it can't rebuild a lost `pdfs/` folder, and no list of the papers held is kept in git.
- `bin/fetch-url URL` re-downloads a source listed in a `sources/INDEX.md` (some older rows have no exact URL); `bin/totext` rebuilds its `.txt` extract.
- Bought documents and books have to be obtained again by hand.
