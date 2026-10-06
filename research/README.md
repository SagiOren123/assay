# Research Workspace

This directory contains the structured research runs, task queue, and run contracts for `assay`. Each research run investigates a specific question, tests claims against primary sources, and records verified findings.

## Core Files

- [`RUNS.md`](RUNS.md) — Master index of every research run with its topic, date, status, and reviewer. This file is rendered automatically by `bin/run-index` from run README headers; do not edit it by hand.
- [`TASKS.md`](TASKS.md) — Priority-ordered queue of research tasks, follow-up evaluations, audits, and backfill items.
- [`CONTRACT.md`](CONTRACT.md) — The research contract: what every run must contain and how it is checked.
- [`MISSING_SOURCES.md`](MISSING_SOURCES.md) — List of external papers, books, or standards identified during research but not yet acquired.

## Anatomy of a Research Run

Every new run lives in a dated folder `YYYY-MM-DD-<slug>/` and follows [`CONTRACT.md`](CONTRACT.md): the required files, README elements and Status values are defined there, not repeated here.

## Tooling

- `bin/check-run <run-dir>`: Lints a run folder against selected `CONTRACT.md` Part A items (see its Enforcement section).
- `bin/run-index`: Scans run READMEs and generates `RUNS.md`.
- `bin/totext <file...>`: Extracts clean plain text from PDF, HTML, or EPUB files for reliable searching and citation verification (`--ocr` for scans).
- `bin/fetch-url <url>`: Downloads external web pages or PDFs with fallback agents/Wayback machine into `sources/`.
