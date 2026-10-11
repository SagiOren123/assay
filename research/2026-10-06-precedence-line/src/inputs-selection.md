# Input selection (PROTOCOL Phase 2, Inputs)

`scripts/candidates.py` → `src/candidates.tsv` (215 prompts, interactive `cli` sessions, 2026-09-20..2026-10-06, 8–80 words). Scanned newest first; kept the first 8 answerable without tools, files or earlier turns, at most 2 per project dir. Kept: `src/inputs.jsonl` (i1–i8). No personal data found in the kept 8.

Every candidate newer than i8 (2026-09-30T08:04) that is not kept was rejected because it needs the session (refers to "it", "this", "these", a prior answer or a numbered item), a file, or asks for an action (edit, commit, run, fetch, tick). Borderline cases:

| Candidate (ts) | Decision | Reason |
|---|---|---|
| 2026-10-06T14:07 "explain how http request works (using 80% of ASD-STE100)" | kept (i1) | answerable; carries its own style request, so in arm B the line names it the winner. Reported per input |
| 2026-10-03T15:18 "will writing @fetch.sh in language like go/rust … better in preformence ?" | kept (i4) | names a file, but the question is general (shell vs compiled for a download script) |
| 2026-10-02T16:37 "whats \"bash …/run-pair.sh ripgrep …\"" | rejected | meaning rests on an unseen script |
| 2026-10-02T13:42 "what about changing to other db postgress duckdb, in theory?" | rejected | "changing" from what: needs the session |
| 2026-10-02T13:23 "find the slow refs also will swapping Array to typed array …" | rejected | first half asks for a tool run |
| 2026-09-30T08:04 "how intelij does the lsp and indexing … (clone … if necessary) …" | kept (i8) | answerable from knowledge; the clone is optional |
