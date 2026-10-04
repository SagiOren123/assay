# Research run contract (v0.1, trial)

**Status: trial, adopted 2026-10-04.** It applies to the next 3 research runs. Old runs only get a `Status:` line, with no other backfill. After those 3 runs, review it (see "Trial review" at the end) and keep, trim or drop it. The design and its evidence are in [`2026-10-04-research-scheme/`](2026-10-04-research-scheme/).

This is a contract, not a template. **Part A is required**: each item must be present and findable, under any heading and in any order. **Part B** is a default layout you may use, change or ignore. **Part C** adds items for trials.

Why this shape: mature reporting standards fix *content*, not *layout*.
- PRISMA 2020: the suggested location "should not be seen as prescriptive; the guiding principle is to ensure the information is reported".
- Cochrane: "Regardless of the headings used ... all information expected ... is still reported somewhere".
- MECIR and the PRISMA expanded checklist both use the same split: required elements vs optional ones.

**Skipping a required element** is allowed only with a written reason, as with MECIR's "mandatory unless justified". Write a line `Skipped: <element> — <reason>` in the README; `bin/check-run` accepts it. Elements that can be skipped: question, verdict, method, caveats, reproduce, protocol, fetch-log. Header fields cannot be skipped.

**Quick lookups** that won't be kept need none of this (see `2026-10-03-research-skill-vs-prompt/`).

Status values: `protocol` (PROTOCOL.md written, nothing fetched) → `wip` → `done` → `amended` (verdict changed after `done`). `abandoned` is allowed, with a reason.

---

## Part A: required (`bin/check-run` checks presence, not truth)

### A1. Files in the run folder

| File | Must contain | Written when |
|---|---|---|
| `PROTOCOL.md` | `Written:` ISO timestamp (`date -Iseconds`); the question or prompt **verbatim**; planned sources; search plan; inclusion and exclusion criteria; for trials, Part C. Never edited after the first fetch. | Before the first fetch or tool run |
| `README.md` | The header fields in A2 and the elements in A3 | During and after the run |
| `fetch-log.md` | One row per fetch attempt: access time (ISO), URL, method, result (saved file / blocked / 404 / error text). The search queries, with the tool used. Local inputs read (path + mtime or sha256), since the repo can change mid-run. | As you go, never reconstructed afterwards |
| `sources/` + `sources/INDEX.md` | A copy of each source a [P] claim rests on. INDEX row: file, exact URL, access date, what it is (version, edition, date), main points, claims it backs | As you go |
| `scripts/` (if there is any computation) | Every script or command whose output appears in the README, runnable as saved | When used |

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
2. **Verdict up front, with its confidence.** Say how sure you are and why: the number and quality of [P] sources behind it, and what is missing. If the evidence is mixed, say "mixed". If the verdict depends on an assumption, name the assumption (ICD 203 §D.6.e(2)–(3)).
3. **Method as run:** what was actually searched and read; point to `fetch-log.md`. **Selection:** what was kept, what was dropped, and why.
4. **Evidence markers on every factual claim:** [P] read in a saved copy (cite the page, section or item), [S] secondary, [U] memory or unverified. This includes claims inside lessons, tables and the verdict. A claim from memory is marked [U] where it appears, not only in the caveats.
5. **Judgments labelled as judgments.** Applying a finding to agents, or making a recommendation, is inference. Put it under a heading that says so ("Lessons (inference)", "Recommendation"), or prefix it with "Inference:". Name the [P]/[S] claim it rests on. No section has a quota: write as many lessons as the evidence supports, including zero.
6. **Unverified / caveats:** every [U], every failed fetch the verdict would have used, and known weak spots.
7. **Reproduce:** the exact steps another agent follows to redo the run: commands, scripts, model and effort level, and which outputs to compare. Also say what counts as "same result": the verdict and its key claims agree, not the wording (ACM: differences "should not change the main claims").
8. **Deviations and amendments, dated and append-only:**
   - A **deviation** is a change of plan during the run (a source failed, the scope changed). Record what was planned, what was done and why.
   - An **amendment** is a change to the verdict or a [P] claim after `Status: done`. Record the date, what changed, why, and who changed it. Never silently edit the old text: strike it, quote it, or say which entry supersedes it (OECD GLP II.8.1.2, II.9.1.4).
9. **Relation to earlier runs:** whether the verdict agrees with, changes or extends a sibling run, or is new coverage (ICD 203 §D.6.e(7)). One line is enough.

### A4. QA statement (added later by a different agent or session)

```
## QA statement
QA by: <model/session id>, <date>. Checked: <N> [P] claims (all in Verdict + random k others) against sources/.
Result: <n ok / n wrong / n not found>. Reproduce section followed: yes/no/partly, outcome: same verdict | different (see Amendments).
```

The author never writes this section (OECD GLP II.2.1.3: QA staff "should not be involved in the conduct of the study being assured").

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

## Part C: trials (A/B tests). Add these to PROTOCOL.md before running

- **Arms:** the exact prompts and config for each arm, saved as files in `src/`.
- **Inputs:** the items, saved in `src/`, and how they were chosen.
- **Metrics and grading rubric**, fixed in advance. Say who grades (which model, blind or not).
- **Repeats and decision rule:** the number of repeats per cell, and the rule ("adopt X if it beats Y on ... by more than ..."). Write both before you see any results.
- **Outputs:** raw outputs go in `out/`, grades in a machine-readable file. The harness script must run again unchanged.
- **In the README:** n per cell, and a noise statement ("n=1 per cell, inside judge noise").

---

## Enforcement

1. **Checklist at write time:** the agent reads this file (via `CLAUDE.md` and the `research` skill pointer) and writes `PROTOCOL.md` first.
2. **Lint before `Status: done`:** `bin/check-run research/<run>`. It checks presence only. Exit codes: 0 pass, 1 fail, 64 usage.
3. **QA by a second agent:** a fresh session re-checks the [P] claims against `sources/` and appends A4. Once per batch, one run is actually reproduced from its Reproduce section. Only this layer tests truth: PRISMA-S found that a checklist alone gave "only slight, statistically non-significant" improvement.

## Trial review (after 3 runs under v0.1)

Record the answers as an amendment in `2026-10-04-research-scheme/`, then set this file's status to adopted, revised or dropped:

- **Did the lint catch real gaps?** List them.
- **Did QA find wrong [P] claims?** Give how many, out of how many checked.
- **Did a second agent, following the Reproduce section, reach the same verdict?**
- **What was the overhead per run?** Minutes spent on PROTOCOL, the fetch log and INDEX.
- **Was any required element skipped often?** If so, should it become optional?
