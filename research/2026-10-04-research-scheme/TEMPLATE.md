# Research run contract (draft v0.1, 2026-10-04)

A contract, not a template. Part A is **required**: each item must be present and findable, under any heading or in any order. Part B is a **default layout** you may use, change or ignore. Part C adds items for trials.

Why this shape: PRISMA 2020 says its suggested locations are "not ... prescriptive; the guiding principle is to ensure the information is reported", and Cochrane says "Regardless of the headings used ... all information expected ... is still reported somewhere" (see `research/2026-10-04-research-scheme/`).

Status values: `protocol` (PROTOCOL.md written, nothing fetched) → `wip` → `done` → `amended` (verdict changed after `done`). `abandoned` is allowed with a reason.

---

## Part A: required (a lint can check every line)

### A1. Files in the run folder

| File | Must contain | Written when |
|---|---|---|
| `PROTOCOL.md` | `Written:` ISO timestamp (`date -Iseconds`); the question or prompt **verbatim**; planned sources; search plan; inclusion/exclusion criteria; for trials, Part C. Never edited after the first fetch. | Before the first fetch or tool run |
| `README.md` | The header fields in A2 and the elements in A3 | During and after the run |
| `fetch-log.md` | One row per fetch attempt: access time, URL, method, result (saved file / blocked / 404 / error text). Search queries with the tool used. Local inputs read (path + mtime or sha256), since the repo can change mid-run. | As you go, not reconstructed after |
| `sources/` + `sources/INDEX.md` | A copy of each source a [P] claim rests on. INDEX: file, exact URL, access date, what it is (version/edition/date), main points, claims it backs | As you go |
| `scripts/` (if any computation) | Every script or command whose output appears in the README, runnable as saved | When used |

A quick lookup that won't be kept needs none of this (see `research/2026-10-03-research-skill-vs-prompt/`).

### A2. README header (first lines, `Key: value`)

```
Status: wip | done | amended | abandoned
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: claude-opus-5-5, effort high, via /research skill (SKILL.md sha256 0123abcd) | plain prompt in PROTOCOL.md
Contract: v0.1
Type: literature | trial | mixed
```

### A3. README elements (any heading and order; the verdict sits in the first screen, after at most the question and a short method)

1. **Question:** the same text as in PROTOCOL.md, or a link to it.
2. **Verdict up front, with its confidence.** State how sure you are and why: the number and quality of [P] sources behind it, and what is missing. If the evidence is mixed, say "mixed". If the verdict depends on an assumption, name the assumption (ICD 203 §D.6.e(2)–(3)).
3. **Method as run:** what was actually searched and read. Point to `fetch-log.md`. **Selection:** what was kept, what was dropped, and why.
4. **Evidence markers on every factual claim:** [P] read in a saved copy (cite page, section or item), [S] secondary, [U] memory or unverified. This includes claims inside lessons, tables and the verdict. A claim from memory is [U] where it appears, not only in the caveats.
5. **Judgments are labelled as judgments.** Applying a finding to agents, or making a recommendation, is inference. Put it under a heading that says so ("Lessons (inference)", "Recommendation"), or prefix it with "Inference:". Name the [P]/[S] claim it rests on. No section has a quota: write as many lessons as the evidence supports, including zero.
6. **Unverified / caveats:** every [U], every failed fetch the verdict would have used, known weak spots.
7. **Reproduce:** the exact steps another agent follows to redo the run. Include the commands, scripts, model and effort level, and which outputs to compare. Also say what counts as "same result": the verdict and its key claims agree, not the wording. (ACM: "differences in the results should not change the main claims".)
8. **Deviations and amendments, dated and append-only:**
   - A **deviation** is a change of plan during the run (a source failed, the scope changed). Record what was planned, what was done and why.
   - An **amendment** is a change to the verdict or a [P] claim after `Status: done`. Record the date, what changed, why, and who changed it. Never silently edit the old text: strike it or quote it (OECD GLP 8.1.2, 9.1.4).
9. **Relation to earlier runs:** whether the verdict agrees with, changes or extends a sibling run, or is new coverage (ICD 203 §D.6.e(7)). One line is enough.

### A4. QA statement (added later by a different agent or session)

```
## QA statement
QA by: <model/session id>, <date>. Checked: <N> [P] claims (all in Verdict + random k others) against sources/.
Result: <n ok / n wrong / n not found>. Reproduce section followed: yes/no/partly, outcome: same verdict | different (see Amendments).
```

The author never writes this section (OECD GLP 2.2.1(f); 21 CFR 58.35).

---

## Part B: default layout (optional, for literature runs)

```
# <title> (YYYY-MM-DD)
<A2 header>
## Question
## Verdict            ← with confidence + what would change it
## Method             ← as run; selection; deviations
## Evidence           ← free structure: comparison table, per-source sections, whatever the topic needs
## Lessons (inference) ← optional, no quota, each names its basis
## Unverified / caveats
## Reproduce
## Amendments         ← empty until needed
```

---

## Part C: trials (A/B tests): add to PROTOCOL.md before running

- Arms: the exact prompts and config for each arm, saved as files in `src/`.
- Inputs: the items, saved in `src/`, and how they were chosen.
- Metrics and grading rubric, fixed in advance. Say who grades (which model, blind or not).
- Number of repeats per cell, and the decision rule ("adopt X if it beats Y on ... by more than ..."). Write this before you see any results.
- Raw outputs go in `out/` and grades in a machine-readable file. The harness script runs again unchanged.
- In the README: n per cell, and a noise statement ("n=1 per cell, inside judge noise").
