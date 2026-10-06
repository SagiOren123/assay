# Research run contract (v0.2)

**Status: v0.2, in force for new runs since 2026-10-06.** The design, its evidence and the history of each change are in [`2026-10-04-research-scheme/`](2026-10-04-research-scheme/README.md) (Amendments). Runs made before the contract only get a `Status:` line; runs made under v0.1 keep `Contract: v0.1` and are not brought up to v0.2.

This is a contract, not a template. **Part A**: each element must be present and findable, under any heading and in any order. **Part B** is a default layout you may use, change or ignore. **Part C** adds elements for trials.

Why this shape: mature reporting standards (PRISMA 2020, Cochrane, MECIR) fix *content*, not *layout*; the quotes are in `2026-10-04-research-scheme/`.

**You may skip a Part A element** only with a written reason, as with MECIR's "mandatory unless justified" (MECIR p. 8). Write a line `Skipped: <element> — <reason>` in the README; `bin/check-run` accepts it. Elements you may skip: question, verdict, method, caveats, reproduce, same result, protocol, fetch-log. You must not skip header fields or any other Part A element.

**Quick lookups** that won't be kept may skip this contract (see `2026-10-03-research-skill-vs-prompt/`).

Status values (each answers "does this run need the user now?"): `protocol`: PROTOCOL.md written, nothing fetched or run. `wip`: from the first fetch or tool run until finished; a run stopped midway (e.g. quota) stays `wip`. `review`: the agent is finished, `bin/check-run` passes, and the run waits for the user to read it; a run whose verdict or a [P] claim changes after `done` must be set back to `review`. `done`: the user has read it (header `Reviewed by: <who>, <date>`); its proposals are decided, not necessarily applied. **Only the user may set `done`**, or tell an agent to. `abandoned`: stopped for good, with the reason in the README. A group folder takes the status of its least-finished run, in the order `protocol` < `wip` < `review` < `done`; `abandoned` runs are ignored.

---

## Part A: required (`bin/check-run` checks presence, not truth)

### A1. Files in the run folder

| File | Must contain | Written when |
|---|---|---|
| `PROTOCOL.md` | `Written:` ISO timestamp, stamped by the same command that creates the file (e.g. `printf 'Written: %s\n' "$(date -Iseconds)" > PROTOCOL.md`), never typed; the question or prompt **verbatim**; planned sources; search plan; inclusion and exclusion criteria; for trials, Part C. Never edited after the first fetch or tool run. | Before the first fetch or tool run |
| `README.md` | The header fields in A2 and the elements in A3 | During and after the run |
| `fetch-log.md` | One row per fetch attempt: access time (ISO), URL, method, result (saved file / blocked / 404 / error text). The search queries, with the tool used. Local inputs read (path + mtime or sha256), since the repo can change mid-run. Trials may log a harness run as one row pointing to `calls.log`, a per-call log with one ISO time per model call. | As you go, never reconstructed afterwards |
| `sources/` + `sources/INDEX.md` | A copy of each source a [P] claim rests on. INDEX row: file, exact URL, access date, what it is (version, edition, date), main points, claims it backs. A [P] claim about a local repo file cites a copy in `sources/` or a commit + path; a live path alone can't be checked later. A trial whose [P] claims rest only on its own data may make INDEX.md one line naming those files (e.g. `grades.jsonl`). | As you go |
| `scripts/` (if there is any computation) | Every script or command whose output appears in the README, runnable as saved | When used |

### A2. README header (first lines, `Key: value`)

```
Status: protocol | wip | review | done | abandoned
Reviewed by: <who>, <date>   ← must be present for done; set when the user has read the run
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: claude-opus-5-5, effort high, via /research skill (SKILL.md sha256 0123abcd) | plain prompt in PROTOCOL.md
Contract: v0.2
Type: literature | trial | mixed
```

### A3. README elements (any heading and order; the verdict sits in the first screen, after at most the question and a short method)

1. **Question:** the same text as in PROTOCOL.md, or a link to it.
2. **Verdict up front, with its confidence.** Say how sure you are and why: the number and quality of [P] sources behind it, and what is missing. If the evidence is mixed, say "mixed". If the verdict depends on an assumption, name the assumption (ICD 203 §D.6.e(2)–(3)).
3. **Method as run:** what was actually searched and read; point to `fetch-log.md`. **Selection:** what was kept, what was dropped, and why.
4. **Evidence markers on every factual claim:** [P] read in a saved copy (cite the page, section or item), [S] secondary, [U] memory or unverified. Mark each claim where it appears, not only in the caveats.
   - A claim about the run's own process (e.g. "pre-registered") must quote PROTOCOL.md.
   - Copy result numbers from, or link to, a generated file in the run (a `scripts/` output, `summary.md`); never retype them. A summary sentence over them must name that file.
5. **Judgments labelled as judgments.** Applying a finding to agents, or making a recommendation, is inference. Put it under a heading that says so (e.g. "Lessons (inference)"), or prefix it with "Inference:". Name the [P]/[S] claim it rests on. No section has a quota: write as many lessons as the evidence supports, including zero.
6. **Unverified / caveats:** every [U], every failed fetch the verdict would have used, and known weak spots.
7. **Reproduce:** the exact steps another agent follows to redo the run: commands, scripts, model and effort level, and which outputs to compare. Make it self-contained: list every input, local files included, instead of pointing to Method, and name a scratch output folder, never the run's own `sources/`. Do not state the verdict; the last step must tell the reproducer to write a verdict before reading Same result.
8. **Same result**, in its own section after Reproduce: the verdict and key claims to compare, and which counts may drift as the repo changes. Agreement means the verdict and key claims match, not the wording.
9. **Deviations and amendments, dated and append-only:**
   - A **deviation** is a change of plan during the run (e.g. a source failed). Record what was planned, what was done and why.
   - An **implementation error** is a protocol rule that was implemented wrongly (e.g. a grader bug). Record the rule, the bug, the fix, what was rerun or regraded, and whether any result changed.
   - An **amendment** is a change to the verdict or a [P] claim after `Status: review` or `done`. Record the date, what changed, why, and who changed it. Never silently edit the old text: strike it, quote it, or say which entry supersedes it (OECD GLP II.8.1.2, II.9.1.4).
10. **Relation to earlier runs:** whether the verdict agrees with, changes or extends a sibling run, or is new coverage (ICD 203 §D.6.e(7)). It may be one line.

### A4. QA statement (added later by a second agent: a different agent or a fresh session)

```
## QA statement
QA by: <model/session id>, <date>. Checked: <N> [P] claims (all in Verdict + random k others) against sources/ (trials: the run's data files).
Result: <n ok / n wrong / n not found>. Reproduce section followed: yes/no/partly, outcome: same verdict | different (see Amendments).
```

The author must not write this section (OECD GLP II.2.1.3: QA staff "should not be involved in the conduct of the study being assured").

---

## Part B: default layout (optional, for literature runs)

```
# <title> (YYYY-MM-DD)
<A2 header>
## Question
## Verdict            ← with confidence + what would change it
## Method             ← as run; selection
## Evidence           ← free structure: whatever the topic needs
## Lessons (inference) ← optional, no quota, each names its basis
## Unverified / caveats
## Reproduce
## Same result        ← read by a reproducer only after writing a verdict
## Deviations and amendments ← deviations, implementation errors, amendments; empty until needed
## Relation to earlier runs
```

---

## Part C: trials (A/B tests). Add these to PROTOCOL.md before running

- **Arms:** the exact prompts and config for each arm, saved as files in `src/`.
- **Inputs:** the items, saved in `src/`, and how they were chosen.
- **Metrics and grading rubric**, fixed in advance. Say who grades (which model, blind or not).
- **Repeats and decision rule:** the number of repeats per cell, and the rule (e.g. "adopt X if it beats Y on ... by more than ..."). Write both before you see any results.
- **Outputs:** raw outputs go in `out/`, grades in a machine-readable file. The harness script must run again unchanged.
- **In the README:** n per cell, and a noise statement (e.g. "n=1 per cell, inside judge noise").

---

## Enforcement

1. **Checklist at write time:** the agent reads this file (via `CLAUDE.md` and the `research` skill pointer) and writes `PROTOCOL.md` first.
2. **Lint before `Status: review`:** `bin/check-run research/<run>`. It checks that the header fields, question, verdict, method, caveats, reproduce, PROTOCOL.md, fetch-log.md and (when there are [P] claims) `sources/INDEX.md` are present. It also checks for a known `Status:` value, `Reviewed by:` on `done`, no fetch or model call before PROTOCOL's `Written:` time, no unlisted source and no `unknown` URL row in `sources/INDEX.md`, and for trials a grading rubric ("rubric" or "grading") and "repeat" in PROTOCOL.md. It does not check the other Part A elements. Exit codes: 0 pass, 1 fail, 64 usage.
3. **QA by a second agent:** a second agent re-checks the [P] claims against `sources/` and appends A4. Once per group folder, a second agent must reproduce one run from its Reproduce section. Only this layer tests truth: PRISMA-S found that a checklist alone gave "only slight, statistically non-significant" improvement (PRISMA-S p. 2).

## Review questions

Reuse these when reviewing v0.2; past answers are contract history entries in the research-scheme Amendments.

- **Did the lint catch real gaps?** List them.
- **Did QA find wrong [P] claims?** Give how many, out of how many checked.
- **Did a second agent, following the Reproduce section, reach the same verdict?**
- **What was the overhead per run?** Minutes spent on PROTOCOL, the fetch log and INDEX.
- **Was any Part A element skipped often?** If so, should it become skippable?
