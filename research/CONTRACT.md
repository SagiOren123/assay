# Research run contract (v0.2)

**Contract v0.2: adopted 2026-10-11; in force for new runs since 2026-10-06.** The design, its evidence and the contract history are in [`2026-10-04-research-scheme/`](2026-10-04-research-scheme/README.md) (its "Amendments and deviations" section). A run made before the contract must have a `Status:` line; a run made under v0.1 may keep `Contract: v0.1`.

This is a contract, not a template. **Part A**: each element must be present and findable, under any heading and in any order, except two placements: the verdict sits in the first screen (A3.2) and Same result comes after Reproduce (A3.8). **Part B** is a default layout you may use, change or ignore. **Part C** adds elements for trials.

Why this shape: mature reporting standards fix *content*, not *layout*; the sources and quotes are in `2026-10-04-research-scheme/`.

**You may skip a Part A element** only with a written reason. Write a line `Skipped: <element> — <reason>` in the README; `bin/check-run` accepts it. Elements you may skip: question, verdict, method, caveats, reproduce, same result, protocol, fetch-log; skipping `protocol` or `fetch-log` means that file may be absent. You must not skip header fields or any other Part A element.

**Quick lookups** that won't be kept may skip this contract (see `2026-10-03-research-skill-vs-prompt/`).

The **author** is the agent that does the run. A **tool run** is a fetch, search, local-file read or computation that produces evidence; reading the task, this contract and local files to plan the run is not one.

Status values (each answers "does this run need the user now?"): `protocol`: PROTOCOL.md written, no tool run yet. `wip`: from the first tool run until finished; keep a run stopped midway (e.g. quota) at `wip`. `review`: the author is finished, `bin/check-run` passes, and the run waits for the user to read it; a run whose verdict or a [P] claim changes after `done` must be set back to `review`. `done`: the user has read it and its recommendations (A3.5) are decided, not necessarily applied; the header `Reviewed by: <who>, <YYYY-MM-DD>` may be the only record of that. The A4 QA statement must be present before `done`. **Only the user may set `done`**, or tell an agent to. `abandoned`: stopped for good; write the reason in the README. A **group folder** holds two or more runs; set its README `Status:` to the status of its least-finished run, in the order `protocol` < `wip` < `review` < `done`, ignoring `abandoned` runs; if every run is `abandoned`, the group is `abandoned`.

---

## Part A: required (`bin/check-run` checks presence, not truth)

### A1. Files in the run folder

| File | Must contain | Written when |
|---|---|---|
| `PROTOCOL.md` | `Written:` ISO timestamp, stamped by the same command that creates the file (e.g. `printf 'Written: %s\n' "$(date -Iseconds)" > PROTOCOL.md`), never typed; the question or prompt **verbatim**; planned sources; search plan; inclusion and exclusion criteria; for trials, Part C. | Before the first tool run; never edited after it |
| `README.md` | The header fields in A2 and the elements in A3 | During and after the run |
| `fetch-log.md` | One row per fetch attempt: access time (ISO 8601 with offset, as `date -Iseconds` prints), URL, method, result (saved file / blocked / 404 / error text). The search queries, with the tool used. Local inputs read: path and sha256, or mtime as `stat -c %y` prints it, since the repo can change mid-run. Trials may log one harness execution as one row pointing to `calls.log` in the run folder, a per-call log with one ISO time per model call. You may log fetches with `bin/fetch-url --log <run>/fetches.md` (one row per attempt, plus a `skip` row for a file already saved); `fetch-log.md` may then point to `fetches.md` instead of repeating its rows. Never edit `fetches.md` by hand. | As you go, never reconstructed afterwards |
| `sources/` + `sources/INDEX.md` | A copy of each source a [P] claim rests on. INDEX row: file, exact URL, access date, what it is (version, edition, date), main points, claims it backs. A [P] claim about a local repo file cites a copy in `sources/` or a commit + path (its INDEX row then has `<commit>:<path>` in the URL cell); a live path alone can't be checked later. A trial whose [P] claims rest only on its own data may make INDEX.md one line naming those files (e.g. `grades.jsonl`). | As you go |
| `scripts/` (if there is any computation) | Every script or command whose output appears in the README, runnable as saved | When used |

### A2. README header (within the first 15 lines, `Key: value`)

```
Status: protocol | wip | review | done | abandoned
Reviewed by: <who>, <YYYY-MM-DD>   ← for done (see Status values)
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: claude-opus-5-5, effort high, via /research skill (SKILL.md sha256 0123abcd) | plain prompt in PROTOCOL.md
Contract: v0.2
Type: literature | trial | mixed
```

`trial`: the run compares two or more arms (Part C applies). `mixed`: literature plus measurement, with no arms.

### A3. README elements

1. **Question:** the same text as in PROTOCOL.md, or a link to it.
2. **Verdict up front, with its confidence.** Place it in the first screen, after at most the question and a short method. Say how sure you are and why: the number and quality of [P] sources behind it, and what is missing. If the evidence is mixed, say "mixed". If the verdict depends on an assumption, name the assumption.
3. **Method as run:** what was actually searched and read; point to `fetch-log.md`. **Selection:** what was kept, what was dropped, and why.
4. **Evidence markers on every factual claim:** [P] a primary source read in a copy saved in this run's `sources/` or, for a local repo file, at a commit + path (A1); cite the page, section or item; [S] a secondary source read in a saved copy or another run's file (cite its path); [U] anything not read in a saved copy. Mark each claim where it appears, not only in the caveats.
   - A claim that the protocol committed to something in advance (e.g. "pre-registered") must quote PROTOCOL.md; other facts about how the run went must point to `fetch-log.md`.
   - Take result numbers from a generated file in the run (e.g. a `scripts/` output): paste them or link to the file, and never type them from memory. A sentence that states or sums up those numbers must name that file.
5. **Inference labelled as inference.** Applying a finding to agents, or making a recommendation, is inference. Put it under a heading that says so (e.g. "Lessons (inference)"), or prefix it with "Inference:". Name the [P]/[S] claim it rests on. No section has a quota: write as many lessons as the evidence supports, including zero.
6. **Unverified / caveats:** every [U], every failed fetch the verdict would have used, and known weak spots.
7. **Reproduce:** the exact steps another agent follows to redo the run: commands, scripts, model and effort level, and which outputs to compare. Make it self-contained: list every input, local files included, instead of pointing to Method, and name a scratch output folder, never the run's own `sources/`. It must not state the verdict; its last step must tell the reproducer to write a verdict before reading Same result.
8. **Same result**, in its own section after Reproduce: the verdict and key claims to compare, and which counts may drift as the repo changes. Agreement means the verdict and key claims match, not the wording.
9. **Deviations and amendments, dated and append-only:**
   - A **deviation** is a change of plan during the run (e.g. a source failed). Record what was planned, what was done and why.
   - An **implementation error** is a fix that changes how a protocol rule is applied (e.g. a grader bug). Record the rule, the bug, the fix, what was rerun or regraded, and whether any result changed.
   - An **amendment** is a change to the verdict or a [P] claim after `Status: review` or `done`. Record the date, what changed, why, and who changed it. Never silently edit the old text: strike it, quote it, or say which entry supersedes it.
10. **Relation to earlier runs:** whether the verdict agrees with, changes or extends an earlier run, or is new coverage. It may be one line.

### A4. QA statement (added later by a second agent: a different agent or a fresh session)

```
## QA statement
QA by: <model/session id>, <date>. Checked: <N> [P] claims (all in Verdict + at least 5 random others) against sources/ (trials: the run's data files).
Result: <n ok / n wrong / n not found>. Reproduce section followed: yes | partly | no, outcome: same result | different (A3.8; see Deviations and amendments).
Reproduce inputs and outputs (check even if Reproduce was not followed): local inputs logged with path and sha256 or mtime (A1, fetch-log.md), and a scratch output folder named with no step writing into the run's `sources/` (A3.7): yes | no — <for no, which input or step>.
Scope: the verdict answers the PROTOCOL.md question as asked: yes | partly | no — <for partly or no, one line: what is missing or answered instead>.
```

The author must not write this section.

**Basis for Part A:** skipping with a reason, MECIR p. 8 ("mandatory unless justified"); verdict confidence and assumptions, ICD 203 §D.6.e(2)–(3); inference labelled as inference, ICD 203 §D.6.e(3); relation to earlier runs, ICD 203 §D.6.e(7); dated, non-silent amendments, OECD GLP II.8.1.2 and II.9.1.4; QA by someone outside the run, OECD GLP II.2.1.3.

---

## Part B: default layout (optional, for literature runs)

```
# <title> (YYYY-MM-DD)
<A2 header>
## Question
## Verdict            ← with its confidence (A3.2)
## Method             ← as run; selection
## Evidence           ← free structure: whatever the topic needs
## Lessons (inference) ← optional, no quota, each names its basis
## Unverified / caveats
## Reproduce
## Same result        ← A3.8
## Deviations and amendments ← empty until needed
## Relation to earlier runs
```

---

## Part C: trials. Add these to PROTOCOL.md before running

- **Arms:** the exact prompts and config for each arm, saved as files in `src/`.
- **Inputs:** the items, saved in `src/`, and how they were chosen.
- **Metrics and grading rubric**, fixed in advance. Say who grades (which model, blind or not).
- **Repeats and decision rule:** the number of repeats per cell, and the rule (e.g. "adopt X if it beats Y on ... by more than ..."). Write both before you see any results.
- **Outputs:** raw outputs go in `out/`, grades in a machine-readable file. The final harness script must run again unchanged; log each fix to it in A3.9 (an implementation error if it changes how a protocol rule is applied, else a deviation).
- **In the README:** the actual n per cell (the planned repeats are in PROTOCOL.md), and a noise statement (e.g. "n=1 per cell, inside judge noise").

---

## Enforcement

1. **Checklist at write time:** the author reads this file (via `CLAUDE.md` and the `research` skill pointer) and writes `PROTOCOL.md` first.
2. **Lint before `Status: review`:** `bin/check-run research/<run>`. It checks that the header fields, question, verdict, method, caveats, reproduce, PROTOCOL.md, fetch-log.md and (when there are [P] claims) `sources/INDEX.md` are present. Header fields count only as plain `Key: value` lines; a bold field fails. It also checks for a known `Status:` value, `Reviewed by:` on `done`, a `Written:` ISO timestamp in PROTOCOL.md and no ISO-8601-with-offset time in `fetch-log.md`, `fetches.md` or `calls.log` before PROTOCOL's `Written:` time, no unlisted source and no cell reading `unknown` in `sources/INDEX.md`, and for trials a grading rubric ("rubric" or "grading") and "repeat" in PROTOCOL.md. Given a group folder, it checks only the group's `Status:`: it must be the status of its least-finished run, as defined in Status values. It does not check the other Part A elements. Exit codes: 0 pass, 1 fail, 64 usage.
3. **QA by a second agent:** a second agent re-checks the [P] claims against `sources/` and appends A4. In each group folder, before the group is set to `done`, a second agent must reproduce one run (any run) from its Reproduce section; a run outside a group folder may skip the reproduction. Only this layer tests truth (PRISMA-S p. 2: a checklist alone gave "only slight" improvement).

## Review questions

Reuse these when reviewing the next contract version; past answers, v0.2's included, are in the contract history ("Amendments and deviations" in `2026-10-04-research-scheme/README.md`).

- **Did the lint catch real gaps?** List them.
- **Did QA find wrong [P] claims?** Give how many, out of how many checked.
- **Did a second agent, following the Reproduce section, reach the same result (A3.8)?**
- **What was the overhead per run?** Minutes spent on PROTOCOL, the fetch log and INDEX.
- **Was any Part A element skipped often?** If so, should it become skippable?
