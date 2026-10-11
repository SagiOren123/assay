# Research scheme: one template, a minimal contract, or free form? (2026-10-04)

Status: done
Reviewed by: sagi, 2026-10-06
Date: 2026-10-04 (run); all sources accessed 2026-10-04
Run by: claude-opus-5-5 (Opus 5.5), low reasoning effort (set by the caller), as a background subagent given a written brief by the parent session. The global `/research` skill was not invoked. The brief's text is restated in `PROTOCOL.md`; the parent's verbatim prompt is not saved here (see Caveats).
Contract: v0.1 draft (this run's own `TEMPLATE.md`, used on itself)
Type: mixed (literature + measurement of existing runs)

**Markers:** [P] read in a saved copy in `sources/` (section, item or page cited) · [S] secondary · [U] memory, unverified.

## Question

Should every research note in this workspace share one structure (a fixed template), a minimal required contract with a free body, or stay fully free form? The goal is findings that are cohesive, comparable, professional and **reproducible**, without forcing claims into slots or misleading. Deliverables: a recommendation, a draft contract or template, and where it should live. The protocol, timestamped before any fetch, is in [`PROTOCOL.md`](PROTOCOL.md).

## Method

- **Protocol** written 2026-10-04T12:39:09+03:00, before the first fetch at 12:39:18 (`fetch-log.md` row 1).
- **Sources.** 15 fetch attempts with `bin/fetch-url` through [`scripts/fetch.sh`](scripts/fetch.sh), which logs each attempt. 11 files saved, 4 failed: BMJ, ACM direct, one.oecd.org, and the MECIR PDF. Two WebSearch queries were used to find the OECD and MECIR URLs. Everything is in [`fetch-log.md`](fetch-log.md) and [`sources/INDEX.md`](sources/INDEX.md). Text extracts were made with [`scripts/totext.sh`](scripts/totext.sh), then grepped and read around the cited passages.
- **Selection.** Kept only the issuing body's own text: the journal article (PMC copy), the official handbook chapter, the agency PDF (or a US-government mirror), the author's blog post, and the template repo. No commentary about the standards was used.
- **Local evidence.** Three scripts measured every `research/20*/README.md`. They were run at 12:42 on the repo state at that time (see Amendments).
- **Self-test.** The draft lint was run on this folder. A dropped-out source (MECIR) is marked [S]/[U], never [P].

## Verdict

**Use a minimal contract with a free body. Don't use a fixed template, and don't stay fully free form.** The contract lists required *elements*: a timestamped protocol, the question, a verdict with its stated confidence, evidence markers, judgments labelled as judgments, sources and a fetch log, Reproduce steps, caveats, and append-only amendments. It does not fix *sections*. An optional default layout ships with it, plus a trials add-on. Draft: [`TEMPLATE.md`](TEMPLATE.md).

Confidence: **moderate to high on the shape, low on how much the contract alone buys.**

- **Shape.** Every mature field I checked separates "what must be reported" from "where it goes":
  - PRISMA: location "not ... prescriptive" [P];
  - Cochrane: "regardless of the headings used" [P];
  - ICD 203: standards applied "in a manner appropriate to its purpose" [P];
  - MADR: a required core plus optional sections [P];
  - OECD GLP: a general plan plus a study-specific supplement for short studies [P].
- **What the contract buys.** The one primary source here that measured checklist effects found that citing PRISMA gave "only slight, statistically non-significant" improvement in search reporting, and that complete-looking reports can still fail to reproduce [P PRISMA-S, Background]. So the contract needs two cheap checks behind it: a lint for presence, and a second-agent QA plus an occasional real re-run for truth.

The workspace's own history supports this split:

- **Free form.** The older runs (13 READMEs, 07-06 to 10-02) have no [P]/[S]/[U] markers and no Question heading. The 2026-10-02 A/B trial is the exception on reproducibility: it saves its harness, inputs and outputs.
- **De facto template.** The 2026-10-03 batch (21 literature runs) converged on near-identical headings (20–21 of 21) yet records almost none of the reproducibility fields:
  - effort level: 0 of 21;
  - search queries: 0 of 21;
  - access dates: 1 of 21;
  - run model: 1 of 21;
  - Reproduce section: 0 of 21.

  Its "Top lessons" slot held 9–13 items in every run. Only 40 of the 235 lessons carry an evidence marker, and the inference from source to "AI-era work" is unlabelled.

In short, uniform headings did not make these runs reproducible, and the most uniform slot is where markers drop out.

## Comparison: how mature fields structure reports

| Field standard | What it requires | What it costs | Fit for this workspace |
|---|---|---|---|
| **PRISMA 2020** (systematic reviews) | 27 items in 7 sections. Sources plus last-search date (item 6), full search strategies (7), certainty assessment (15, 22), protocol and amendments (24a–c), data and code availability (27). The template location is a suggestion only [P "How to use PRISMA 2020"]. | A checklist pass per review; a flow diagram | **High** for the *items*: search log, dates, amendments, materials. The meta-analysis items don't apply. |
| **PRISMA-S** (search reporting) | 16 items so a search can be reproduced: database plus platform, strategies "copied and pasted exactly as run", limits, dates, record counts [P Table 1, item 8]. "Use and report those items relevant" [P]. | Logging every query verbatim | **High**: maps to `fetch-log.md` and a queries list. Also a warning: checklists alone barely moved compliance [P Background]. |
| **Cochrane Handbook ch. III + MECIR** | Follow PRISMA. A RevMan template that authors "adapt ... where required". A "Differences between protocol and review" section. Conclusions consistent across abstract and body. MECIR covers conduct, PRISMA covers reporting [P ch. III intro, III.2, III.3.4.1]. MECIR itself: not obtained. | Template, editorial enforcement, word limits | **Medium-high**: deviations section, conduct ≠ reporting. The full template is too heavy for 1-hour runs. |
| **IMRaD** | Fixed four-part order. Became universal only when editors enforced it: >80% by the 1970s, the only form by the 1980s. Benefit: "modular reading" [P Sollaci & Pereira 2004, Results/Discussion]. | Low per paper. Fits experiments, poorly fits reviews and arguments [U]. | **Low-medium**: shows a fixed layout spreads by enforcement and buys findability, not rigour. Medawar argued the form misrepresents how the work was actually done [U, not fetched]. |
| **ADR (Nygard 2011) / MADR** | Nygard: 5 short parts (Title, Context, Decision, Status, Consequences), never renumbered; reversed decisions marked superseded, not deleted [P]. MADR: a required core, many "optional element. Feel free to remove" sections, an optional "Confirmation" [P]. | Minutes per record | **High** for the `Status` field, supersede-don't-delete, and "small docs stay updated". |
| **ICD 203** (intelligence analysis) | 9 tradecraft *standards*, not sections: describe source quality; express uncertainty with fixed likelihood terms and a separate confidence; separate information from assumptions and judgments; consider alternatives; main message up front; explain change from earlier judgments, "avoid using boilerplate" [P §D.6.e(1)–(8)]. Products are evaluated against the standards [P §D.2]. | Training plus a review programme | **High**: the closest match to the "misleading" worry. A confidence statement and judgment labelling are cheap and slot-free. |
| **OECD GLP No. 1** | Written study plan *before* the study starts [P II.8.1.1]. Amendment (intended change) vs deviation (unintended), both dated [P I.2.3–5, II.8.1.2]. Changes don't obscure the original [P II.8.3.4]. Independent QA signs a statement in the final report [P II.2.1.3, II.2.2.1(f)]. Short studies may use a general plan plus a study-specific supplement, and a standard report plus a study-specific extension [P II.8.1.3, II.9.1.1]. Reformatting is not an amendment [P II.9.1.5]. | QA staff, archives, signatures | **High** for the four gaps the GLP run found. The "general plan + supplement" clause is exactly the contract + free body pattern. |
| **Registered Reports (COS)** | Protocol peer-reviewed before results. In-principle acceptance is not revoked because of the outcome. "Complete flexibility to report serendipitous findings" [P]. | A two-stage process | **Medium**: supports protocol-first without forbidding the unplanned. A timestamped `PROTOCOL.md` is the cheap version. |
| **ACM Artifact Review and Badging v1.1** | Repeatable (same team) / reproducible (different team, same artifacts) / replicable (different team, own artifacts). Exact agreement "not required, or even expected"; differences "should not change the main claims". Review process left open on purpose [P]. | Optional artifact review | **High** for *defining* reproduce for LLM runs: same verdict and key claims, not the same text. |

## Body

### 1. Mature fields mandate content, not layout

- **PRISMA 2020:** "although PRISMA 2020 provides a template for where information might be located, the suggested location should not be seen as prescriptive; the guiding principle is to ensure the information is reported" [P "How to use PRISMA 2020"]. It is also "not intended to guide systematic review conduct" and "should not be used to assess the conduct or methodological quality" [P "Scope"]. A filled-in checklist is not a quality score.
- **Cochrane** supplies a template but says "adapt the template where required" and "Regardless of the headings used, review authors should ensure that all information expected ... is still reported somewhere" [P ch. III.1, III.2, III.3]. It separates conduct from reporting: "good conduct does not necessarily lead to good reporting, good reporting cannot improve poor conduct, and poor reporting can obscure good or poor conduct" [P ch. III.1].
- **ICD 203** is the clearest case of standards as properties of the text. It never lists sections. It requires the "main analytic message up front", source-quality description, uncertainty with a fixed vocabulary, and a separation between information and judgments [P §D.6.e]. It also warns against "boilerplate language" in explaining change [P §D.6.e(7)]. That is a direct caution against slot-filling.
- **OECD GLP** allows "a general study plan accompanied by a study specific supplement" for short-term studies [P II.8.1.3], and a "standardised final report accompanied by a study specific extension" [P II.9.1.1]. Short-term studies are the GLP analogue of a one-hour research run.
- **MADR**, the most widely templated ADR form, marks most sections as optional [P `adr-template.md`]. Nygard's original argument is about size: "Small, modular documents have at least a chance at being updated" [P].

### 2. What a fixed layout buys, and what it doesn't

- **Findability.** IMRaD's case is "modular reading": readers browse to "preestablished areas" [P Sollaci & Pereira, Discussion]. A fixed *order* for the first screen (header, question, verdict) gets most of this. The rest of the note gains little from fixed headings when topics differ this much (queueing maths vs legal canons vs an A/B trial).
- **Completeness, a little.** Observational studies associate PRISMA 2009 with more complete reporting [P PRISMA 2020, Introduction]. Cochrane reviews, which have a template plus editorial enforcement, reported more completely than other reviews in Nguyen 2022 [S, via Cochrane ch. III]. But PRISMA-S reports that compliance with the search items stayed low. Reviews that cite PRISMA showed "only slight, statistically non-significant evidence of improved reporting". Authors "may feel if they completed one of the components of the item that they can check off that item altogether". "Reporting that appears complete may still pose challenges for those wishing to reproduce searches" [P PRISMA-S, Background]. **A presence check is not a reproduction.**
- **Adoption needs an enforcer.** IMRaD sat as "the ideal outline" from the early 20th century but "was not used by authors" until editors insisted [P Sollaci & Pereira, Discussion]. Here, the enforcer is a lint plus the QA agent, not willpower.

### 3. Does a template mislead or limit? (the user's concern)

Yes, in three specific ways, all visible in this repo. The contract has to block each one:

| Risk | Evidence | Contract response |
|---|---|---|
| **Forced slots / quota.** A section exists, so it gets filled to a similar size. | "Top lessons" has 9–13 items in all 21 batch runs (235 total). Only 40 (17%) carry a [P]/[S]/[U] marker and 30 a [P]. 17 of 21 runs have none [this run, `lessons-table.md`]. Most lessons do cite a source by name (97 of 235 have a bracketed or section citation), so unmarked doesn't mean unsourced. But the *application to agents* is inference and is never labelled as such. The batch prompt is not saved, so I can't tell whether it asked for ~10 lessons [U]. | No quotas. Lessons are optional and labelled "(inference)", each naming the claim it rests on (ICD 203 §D.6.e(3)). |
| **False uniformity.** Same headings and tone whether the run read 10 primaries or failed half its fetches. | In 18 of 20 batch verdict sections, the crude hedge-word count is zero (one run has no Verdict heading). No verdict states a confidence level [this run, `verdict-table.md`]. Runs whose key primaries failed still read as firm: the GLP run's OECD material was all [U]; cybernetics didn't obtain Wiener 1948. Both carry the caveat lower down, not in the verdict. | The verdict must state confidence and what it rests on (ICD 203 §D.6.e(2); PRISMA items 15, 22). |
| **Verdict before evidence.** A verdict-first layout can encourage writing the conclusion first and fitting evidence to it. | No direct evidence here. ICD 203's "main message up front" is a *reading* order [P]. GLP, Cochrane and Registered Reports fix the *plan* before data, not the conclusion [P]. | Verdict first in the file, written last. PROTOCOL.md is frozen before fetching. Deviations go on the record. Serendipitous findings are allowed (COS [P]). |

Fully free form has the opposite failures. The 13 older READMEs have no markers, no question headings and 2 Reproduce-like sections. Three runs have no README at all. They can't be compared, and most can't be re-run. The exceptions are the trial runs (`2026-09-03-graphify-vs-zg`, `2026-10-02-asd-ste100`, `2026-10-03-research-skill-vs-prompt`). They are reproducible because they saved harnesses, inputs, outputs and grades, not because of their headings. So reproducibility comes from **artifacts and logs**, which a contract can require and a layout can't.

### 4. What "reproduce" should mean here

LLM runs are not deterministic, so a byte-identical rerun is the wrong bar. ACM's definition fits: a different team using the author's artifacts gets results "in agreement to within a tolerance". Exact replication "is not required, or even expected", and "differences in the results should not change the main claims" [P ACM v1.1]. For a research run:

- **Repeatable:** same agent, same protocol.
- **Reproducible:** a different agent follows `Reproduce` using the saved `sources/` and scripts, and reaches the same verdict and key claims.
- **Replicable:** a different agent does fresh searches and reaches the same verdict.

The Reproduce section should name the key claims to compare.

## Measured consistency of existing runs

Method: [`scripts/measure.py`](scripts/measure.py) detects headings with regexes. [`scripts/lessons.py`](scripts/lessons.py) counts markers in the Top lessons section. [`scripts/verdicts.sh`](scripts/verdicts.sh) counts markers and hedge words in Verdict. Full outputs: [`consistency-table.md`](consistency-table.md), [`lessons-table.md`](lessons-table.md), [`verdict-table.md`](verdict-table.md). Snapshot at 12:42: 38 run folders, 35 with a README.

| Element (heading match) | 10-03 literature batch (n=21) | Older runs with README (n=13) |
|---|---|---|
| Question | 20 (+1 as a bold label: cybernetics) | 0 |
| Method | 20 (+1 bold) | 2 |
| Verdict / Decision / Headline / Summary | 20 (+1 bold) | 9 |
| Comparison table | 21 | 0 |
| "Body" heading | 17 (others use numbered topic sections) | 0 |
| Top lessons | 21 | 0 |
| Unverified / caveats | 21 | 1 |
| Amendments / Addendum | 1 | 1 |
| Reproduce / Regenerating | 0 | 2 |
| [P]/[S]/[U] markers | 21 | 0 |
| `sources/INDEX.md` | 21 (backfilled 2026-10-04, per TASKS.md) | 0 |
| Run model recorded (`Model:` or `claude-*-N` id) | 1 | 2 |
| Effort level / search queries / access dates | 0 / 0 / 1 | 0 / 0 / 0 |

Reading: the batch converged on a format by itself, without a written template. Its headings are near-uniform, but it standardized presentation, not provenance. The run model, effort level, search queries, access dates and a Reproduce section are each missing in ≥20 of 21 runs (a date is present in 14). The draft lint ([`scripts/check_run.py`](scripts/check_run.py)) fails all 37 run folders present when it was run (after the 12:47 change), so the contract should apply going forward with only a light backfill (see Recommendation).

Where the format **helped**: the batch verdicts are up front and readable in 130–320 words. The Unverified/caveats sections are honest and specific; GLP and cybernetics both list their failed fetches. Markers in the body made the 2026-10-04 INDEX backfill possible, and it found two errors in estimation-project-failure (per TASKS.md).

## Recommendation

1. **Adopt the minimal contract in [`TEMPLATE.md`](TEMPLATE.md)** (Part A required, Part B optional layout, Part C trials). It closes the four GLP gaps:
   - protocol first (`PROTOCOL.md`);
   - dated, append-only amendments and deviations;
   - an independent QA statement;
   - a run index, via the `Status:` header.

   It also covers every reproducibility field in the TASKS.md requirement:
   - header: model, effort, skill version;
   - `fetch-log.md`: URLs, access dates, failures, queries;
   - selection criteria under Method;
   - `sources/` + INDEX;
   - `scripts/`;
   - Part C for trials.
2. **Two new rules aimed at "misleading"**:
   - the verdict states its confidence and basis;
   - inferences and lessons are labelled as judgments, with no quotas.
3. **Keep the [P]/[S]/[U] markers as they are.** They worked. Require them in lessons and tables too, not just the body.
4. **Backfill lightly, don't rewrite.** Add `Status:` to each old README. Where a run's records allow, add a one-line "Reproduce: sources/INDEX + scripts; queries and model not recorded". GLP treats reformatting as no amendment [P II.9.1.5]. Don't fake old protocols.
5. **Run status** (the related P1 item): the `Status:` line in each README is the source of truth. An index is generated from it by a script, never hand-edited, like `MY_STARRED_REPOS.md`.

### Where it should live

**In this repo, as `research/CONTRACT.md` (the TEMPLATE.md content) plus `bin/check-run` (the lint). Add a pointer line in `CLAUDE.md` and README "How claims are marked". The global skill gets a 2–3 line generic hook, not the contract.** Reasons:

- **Outsider rule.** GLP's test is that an outsider can rebuild a study from its records [GLP sibling run; P OECD II.8–10]. This repo states "Nothing here links outside it" (CLAUDE.md). A contract living only in `~/.claude/skills/research/` would be invisible to anyone reading the repo, and old runs couldn't say which contract version they followed.
- **Single source of truth.** The markers, `sources/INDEX.md`, `bin/fetch-url` and `TASKS.md` are already defined in this repo. The contract binds to them, so it belongs next to them.
- **The skill already defers.** `~/.claude/skills/research/SKILL.md` step 3 says "match the existing convention". That is the right hook. Add to the skill only what is generic to any repo: "write a timestamped protocol before fetching; log every fetch; if the repo has a research contract (e.g. `research/CONTRACT.md`), follow it and run its check before reporting done." That is a pointer, not a copy.
- **Against putting it in the skill** (TASKS.md's guess): the sibling trial found the skill matches a plain prompt for answers and only earns its place for saved notes [S: `2026-10-03-research-skill-vs-prompt`]. Notes are saved here, so the repo is the home. That run also calls the skill mattpocock's 8-line skill [S], so heavy local edits fork it from upstream [U whether you track upstream].

### Enforcement (cheap, three layers)

1. **Checklist at write time:** the agent reads `research/CONTRACT.md` (via the skill pointer and CLAUDE.md) and fills PROTOCOL.md first.
2. **Lint at `Status: done`:** `bin/check-run research/<run>` checks presence only: header fields, elements by heading or bold label, PROTOCOL timestamp earlier than the first fetch, INDEX covering every saved file, no "unknown" URLs, trial fields. Draft: `scripts/check_run.py`, 70 lines, stdlib only. It could later run as a Stop or PostToolUse hook; manual first.
3. **QA by a second agent:** a fresh session, never the author, re-checks every [P] in the verdict plus k random others against `sources/`, then appends the `QA statement` (TEMPLATE A4). Once per batch, one run is actually **reproduced** from its Reproduce section and the verdicts are compared (ACM "Results Reproduced"). Only this layer tests truth. PRISMA-S is the reason not to trust layer 2 alone.

## Reproduce

To redo this run and check whether you reach the same verdict:

1. Read the inputs listed in `PROTOCOL.md` (repo `CLAUDE.md`, `README.md`, `research/TASKS.md` P1 items, `research/2026-10-03-glp-lab-notebooks/README.md`, `~/.claude/skills/research/SKILL.md`). Note: the repo will have changed since 2026-10-04. For the measurement, use the run folders dated ≤ 2026-10-03.
2. Re-fetch the sources: `scripts/fetch.sh <URL>...` with the URLs from `fetch-log.md` and `sources/INDEX.md`. Then run `scripts/totext.sh`. Or reuse the saved copies; their SHA-256 prefixes are listed below.
3. Re-measure: `python3 scripts/measure.py ~/gitClones/assay/research`, `python3 scripts/lessons.py ~/gitClones/assay/research`, `scripts/verdicts.sh ~/gitClones/assay/research`, `python3 scripts/check_run.py ~/gitClones/assay/research/20*/`.
4. Check the cited passages: `rg -n "should not be seen as prescriptive" sources/PMC8005924.txt`; `rg -n "Regardless of the headings" sources/chapter-iii.txt`; `rg -n "general study plan" sources/oecd_glpcm.txt`; `rg -n "non-significant" sources/PMC7839230.txt`; `rg -n "manner appropriate" sources/ICD-203.txt`; `rg -n "not required, or even expected" sources/artifact-review-and-badging-current.txt`.
5. **Same result means:**
   - (a) the verdict is "minimal contract + free body", not a fixed template and not free form;
   - (b) key claims K1–K4 hold:
     - K1: PRISMA and Cochrane mandate content, not location;
     - K2: PRISMA-S found checklist citing barely improves search reporting;
     - K3: OECD GLP allows a general plan plus a study-specific supplement for short studies;
     - K4: the 10-03 batch has near-uniform headings but ≤1 of 21 runs record model, effort, queries or access dates;
   - (c) the home is the repo, with a skill pointer. Differences in counts by ±2 from regex choices don't change the claims.

Saved-copy SHA-256 prefixes: `ICD-203.pdf` 7025e879b64a · `oecd_glpcm.pdf` 2fd3368d5724 · `PMC8005924.html` 51700610b577 · `PMC7839230.html` 214c587e2535 · `PMC442179.html` a9ddc6ca99fa · `chapter-iii.html` fa7137156feb · `documenting-architecture-decisions.html` 01bdb22a5619 · `adr-template.md` 940d45674563 · `registered-reports.html` 581f75c9191b · `artifact-review-and-badging-current.html` 8b39d00f0617.

## Top lessons (inference, each names its basis)

1. **Mandate elements, not headings.** Basis: PRISMA "not ... prescriptive" [P], Cochrane "regardless of the headings" [P], ICD 203 [P].
2. **Reproducibility lives in logs and artifacts, not layout.** Basis: the 10-03 batch measurement; the trial runs are reproducible because of `src/` and `out/`.
3. **A checklist pass is not a reproduction, so budget a real re-run.** Basis: PRISMA-S Background [P]; ACM badge levels [P].
4. **State confidence in the verdict, and label inference.** This is the cheapest guard against a uniform format looking uniformly certain. Basis: ICD 203 §D.6.e(2)–(3) [P]; the verdict and lessons counts.
5. **Freeze the plan, not the conclusion.** Record deviations. Basis: OECD II.8.1 [P]; Registered Reports [P].

## Unverified / caveats

- **The measurement is regex-based.** Heading matches miss bold-label variants (cybernetics), and the hedge-word count is crude: zero hedge words doesn't prove overconfidence. I did not read all 235 lessons to judge which were forced. Counts may be off by a few. The direction (uniform headings, missing provenance fields) is robust to that.
- **The 10-03 batch prompt is not saved**, so whether it prescribed the sections or a lesson count is [U]. This is the same reproducibility gap the contract targets.
- **MECIR standards not obtained** (PDF blocked). MECIR content here comes only via Cochrane ch. III. The search results' description of MECIR (R1–R109 reporting standards, mandatory vs highly desirable) is [S] and not relied on.
- **PRISMA 2020** was read from the PMC copy, not bmj.com (blocked). The PRISMA website checklist and the E&E paper (n160) were not fetched.
- **OECD GLP** was read from the NIEHS/NTP mirror of ENV/MC/CHEM(98)17. oecd.org served only the landing page (via Wayback). The mirror's cover matches the OECD symbol and date, but it is not the publisher's copy.
- **ACM policy** was read from a Wayback snapshot (acm.org 403). The current live page may differ from v1.1.
- **MADR** was fetched from the `main` branch; no release tag was recorded.
- Nguyen 2022 (Cochrane reviews more complete) is [S] via the Handbook. "IMRaD fits reviews/arguments poorly" and Medawar's 1963 critique are [U].
- The "mattpocock" attribution and the skill-vs-prompt result are [S] from the sibling run, not re-checked.
- **Effort level:** the agent saw only a low numeric reasoning setting from its caller, not a named level. Recorded as "low".
- **QA statement:** none yet. By the contract's own rule, the author can't write it.

## Amendments and deviations

- **2026-10-04, deviation from PROTOCOL source list:**
  - OECD GLP: planned from oecd.org, obtained from the NIEHS mirror (oecd.org blocked).
  - ACM: obtained via Wayback.
  - PRISMA 2020: obtained via PMC.
  - MECIR PDF: not obtained.
  - Not attempted: Medawar 1963, PRISMA-P, the OSF template.
- **2026-10-04, method deviation:** `measure.py`'s first Reproduce regex matched the GLP run's "Reproducibility crisis" heading (a false positive). I narrowed it to `reproduc(e|ing)\b`. The model regex matched subject-matter mentions of Opus or Sonnet, so I narrowed it to `Model:` or full model ids. Both changes were made before the tables in this README were produced. `lessons.py`, `verdicts.sh` and `check_run.py` were added beyond the protocol's single planned script.
- **2026-10-04, input changed during the run:** the tables were generated at 12:42:29. At about 12:47 someone else changed `research/`:
  - `2026-08-31-catalog-sync-diagram` was gone;
  - `2026-09-30-RENAME_OR_INLINE` was replaced by `2026-09-30-arch-perf-patterns`.

  A rerun now gives 34 READMEs in 37 folders, and the older-runs Reproduce count drops from 2 to 1. The 10-03 batch figures are unchanged. The tables are kept as the 12:42 snapshot, and each is stamped with its generation time. This case shows why a run should record the state of its local inputs (a file list or hash), not just its web fetches.
- **2026-10-04, TEMPLATE wording:** the brief asked for the order Question / Method / Verdict. So A3 now says the verdict must be in the first screen, after at most the question and a short method. My first draft said "the verdict comes first".
- **2026-10-04, MECIR obtained after the run** (supplied by the user; the August 2023 version, PDF revised 2024-04-08). The parent session checked it and found:
  - **The [S] description in the caveats was out of date.** MECIR's reporting standards R1–R109 (and PR1–PR44, UR1–UR7) have been *retired*; Cochrane now endorses PRISMA for reporting [P MECIR p. 10]. This *strengthens* the verdict: Cochrane itself moved from its own detailed reporting rules to the PRISMA item checklist, whose locations "should not be seen as prescriptive".
  - **The two levels are confirmed:** "mandatory" (met unless a justification is given) vs "highly desirable" (no justification needed) [P MECIR p. 8]. This matches the contract's required elements vs the optional layout, and suggests one addition: a required element may be skipped only with a written reason.
  - **C36 (mandatory)** asks for the search process to be documented ("sources searched, when, by whom, and using which terms") so that "all the searches ... are reproducible" [P MECIR p. 34]. This backs the contract's `fetch-log.md` requirement directly.
  - Corrections above (the comparison table row and the caveat) were left as written; this amendment supersedes them. The verdict is unchanged.
- **2026-10-04, publisher copies obtained after the run** (supplied by the user; checked by the parent session):
  - **PRISMA 2020 E&E (BMJ n160), the official checklist, PRISMA-S publisher PDF:** the quoted claims match ("should not be seen as prescriptive", E&E p. 2; "only slight, statistically non-significant", PRISMA-S p. 2). The caveat that the PRISMA checklist and E&E were not fetched is withdrawn.
  - **New finding, PRISMA 2020 expanded checklist:** elements are "essential" (required for all reviews, except "If…" elements reported only where applicable) or "additional" (italic, optional) [P p. 1]. With MECIR's mandatory / highly desirable split [P MECIR p. 8], two of the sources use the same two-level design as the contract's Part A (required) vs Part B (optional), and PRISMA's conditional "If…" items match Part C (trials only). Verdict unchanged; this adds support.
  - **OECD GLP:** the publisher's 2005 book (ISBN 92-64-01282-6) has the same wording as the NIEHS mirror for II.8.1.3 (p. 22) and QA independence (p. 17). The "not the publisher's copy" caveat is withdrawn.
  - **ACM:** still only the Wayback copy; the supplied page was the policy index, not the badging policy.
- **2026-10-04, live ACM badging page obtained** (browser save supplied by the user). Version 1.1, August 24, 2020; the cited passages match the Wayback copy word for word. The "current live page may differ" caveat is withdrawn. All primary sources the run planned are now held as publisher or official copies, except Medawar 1963 (not attempted, still [U]).
- **2026-10-04, repo reorganised after the run:** the 19 runs of the 2026-10-03 batch (topics #2–20) were moved under `research/2026-10-03-hidden-gems/`, with their folder names unchanged. The tables in this run are a snapshot taken before the move, and they stand. To redo the measurement, extend the scripts' glob from `research/20*/README.md` to also cover `research/20*/20*/README.md`. The input `research/2026-10-03-glp-lab-notebooks/README.md` in Reproduce is now `research/2026-10-03-hidden-gems/2026-10-03-glp-lab-notebooks/README.md`.
- **2026-10-06, contract v0.1 trial review** (CONTRACT.md "Trial review"). Trial runs: `2026-10-04-mistake-log`, `2026-10-04-state-machine-mindset`, `2026-10-04-scaffold-fading-py-rules`; overhead and lint notes are from those runs' own reports (in `research/TASKS.md`), and the QA and reproduce results are from 2026-10-06 sessions that did not write the runs.
  - **Did the lint catch real gaps?** Only one: run 1's `PROTOCOL.md` `Written:` was typed by hand and came out later than the first fetch. It was fixed by stamping with `date -Iseconds`, and runs 2 and 3 passed first time. It missed:
    - a `Status:` value outside the set (checked now in `bin/check-run`);
    - log times typed by hand;
    - the trial timing (PROTOCOL and inputs before the first model call), which needs a manual check;
    - `.txt` primary sources in `sources/`, which it skips as extracts.

    It also didn't flag `done` without `Reviewed by:` (rule added later; the 3 runs failed it until the user signed them on 2026-10-06).
  - **Did QA find wrong [P] claims?** 3 problems in 64 claims checked (all Verdict claims plus 5 random others per run); no verdict changed.
    - `mistake-log`: 12 checked, 1 not found. Line 97 cites "five items" in TASKS.md line 19; every committed version says four. The run-time file was not copied into `sources/`, so the claim can't be settled.
    - `state-machine-mindset`: 26 checked, all ok. The QA agent checked local inputs against the versions the run read, found by matching fetch-log sha256 to git blobs. This shows that recording hashes pays off.
    - `scaffold-fading-py-rules`: 26 checked, 2 wrong. Line 37 says "every other measured rule holds at 100%", but L3 (Tooling) is 3/6 in `full` and 1/6 in `-tooling`. Line 38 says the protocol named the overlaps in advance; it named 3 of at least 6. Every number in `summary.md` recomputes from `grades.jsonl`.
  - **Did a second agent, following Reproduce, reach the same verdict?** Yes for `state-machine-mindset`, on all 4 of its "same result" criteria. Counts drifted as the repo changed. Gaps in its Reproduce section:
    - Step 5 lists the expected verdict, and step 1 has the reproducer read it before doing anything, so the reproduction wasn't blind.
    - Step 4 points to the Method section, which sits beside the Verdict.
    - Step 2 fetches into the run's frozen `sources/`.
    - Renames needed by `totext` appear only in the fetch-log notes.
    - One cited local book is missing from the steps.
    - No rule tells drift from disagreement.
    - Separately, `scripts/state-inventory.sh` hardcodes the old Status set, so after `review` was added it reports 41 values outside the set.
  - **Overhead per run:** about 6 minutes of contract work each time: 6 of 10, 6 of 10, and 6 of 22 (plus 6 minutes of Part C setup, which is the trial itself). PROTOCOL took 1–3 minutes, the fetch log 2–3, INDEX under 2.
  - **Was a required element skipped often?** No `Skipped:` line in any of the 3. Friction instead:
    - `fetch-log.md` is shaped for web fetches, so a trial logs harness runs awkwardly.
    - `sources/INDEX.md` is required even when a trial has no sources.
    - There's no slot for "protocol rule implemented wrongly".
    - `bin/fetch-url` hides its final error.
  - **Candidate revisions (not applied):**
    - Stamp `PROTOCOL.md` with `date` in the same command that creates it.
    - Copy cited live repo files into `sources/` (or cite a commit and blob).
    - Put the "same result" criteria where a reproducer reads them only after writing a verdict, and give a scratch output directory.
    - Let trials with no sources skip `sources/INDEX.md`.
    - Add a trial-timing check and a `.txt`-source check to the lint.
  - **Decision (user, 2026-10-06): revised to v0.2.** Applied to `research/CONTRACT.md`:
    - the first 4 candidate revisions above;
    - Reproduce lists every input instead of pointing to Method;
    - trials may log a harness run as one row;
    - an "implementation error" deviation type;
    - claims about the run's own process quote PROTOCOL.md;
    - result numbers come from a generated file, not retyped.

    Tools, the same day: `bin/check-run` 0.3 checks `calls.log` against the PROTOCOL time and flags a lone `.txt` in `sources/`; `bin/fetch-url` lists every method's error for a failed URL.
- **2026-10-04, status set changed during the trial** (moved here from CONTRACT.md on 2026-10-06): at the user's request, `review` was added and `amended` dropped; the Amendments section still records every change.
- **2026-10-06, contract history entry: v0.2 wording pass** (`/contract-review` audit by a second agent; applied at the user's go). Same rules, reworded: duty words made `must`/`must not`/`may`, rules in one voice to the run's author, "element" for "item", history and extra examples removed, MECIR p. 8 and PRISMA-S p. 2 cited, the ACM quote dropped. Decisions by the user: `bin/check-run` looks for "rubric" or "grading", and "repeat", in PROTOCOL.md (was "rubric"/"repeat" in the README); Part A elements not on the skip list must not be skipped; group status order `protocol` < `wip` < `review` < `done`, `abandoned` ignored; one reproduce per group folder; `wip` starts at the first fetch or tool run; contract changes are called contract history entries; Part B gets a "Deviations and amendments" section; the version is no longer copied into CLAUDE.md, README.md or research/README.md.
- **2026-10-06, contract history entry: outside review of v0.2.** Two cold reads: Cursor/Grok 4.7 (`qa/contract-v0.2-outside-review.md`: Q1 18, Q2 12, Q3 11; lint edges tested on throwaway folders) and ChatGPT/GPT-5.6 Luna (`qa/contract-v0.2-outside-review-chatgpt.md`: no repo access, so no lint findings; line numbers off). The parent reproduced 4 lint bugs (a `Skipped: fetch-log` line parsed as `fetch`; `Status: Done` and `Status: review pending` accepted; `## Decision rule` counted as the verdict). `bin/check-run` 0.4 fixes those plus: `Z`/fractional/`+0300` timestamps, whole-name INDEX matching, `[P` only as a marker, `Reviewed by:` needs `<who>, <YYYY-MM-DD>`, headings up to h6. Contract decisions by the user (all as recommended): A4 before `done`, not `review`; a tool run is a fetch, search or computation that produces evidence (planning reads are not); a group folder holds 2+ runs, all-abandoned → `abandoned`, a run outside a group needs QA only; skipping `protocol`/`fetch-log` lets the file be absent; numbers pasted or linked from a generated file, never typed from memory; [S] read in a saved copy or another run's file, else [U]; only commitments quote PROTOCOL.md; the final harness reruns unchanged, fixes logged as implementation errors; commit + path gets an INDEX row with `<commit>:<path>`; planned repeats in PROTOCOL.md, actual n in README; `trial` = two or more arms, `mixed` = no arms; "any order" names its two placement exceptions; `done` needs only `Reviewed by:`. Not adopted: the ChatGPT review's precision questions (value of k, file formats, date formats, environment inputs).
- **2026-10-06, contract history entry: `/contract-review` audit after the outside review** (`contract-auditor`, Opus, high effort): 35 findings, 26 wording fixes applied (one name for the author, "tool run" covers fetches and evidence reads, [P] needs a copy in this run's `sources/`, header within 15 lines, `calls.log` in the run folder, duty words, repeated placement and `Reviewed by` rules removed, Part A citations moved to one Basis line). User decisions (all as recommended): log mtime as `stat -c %y` prints it or use sha256 (an ISO mtime would read as a fetch time); A3.4, A3.5, A3.9 and A3.10 stay unskippable; QA samples at least 5 random [P] claims beyond the Verdict; v0.1 runs may keep `Contract: v0.1`; a harness fix is an implementation error only if it changes how a protocol rule is applied, else a deviation; "first screen" stays loose; the group reproduction happens before the group is set to `done`, on any run; the word "protocol" keeps its three uses. Tools: `bin/run-index` counts a folder as a group only with two or more runs (RUNS.md unchanged). Root `README.md` line 15 no longer states the version or that QA was never done.
- **2026-10-06, contract history entry: A4 scope line** (user decision on `2026-10-06-software-factories` row F7). The A4 QA statement gains `Scope: the verdict answers the PROTOCOL.md question as asked: yes | partly | no`, the analogue of Spotify's LLM judge that compares the diff with the original prompt: QA already checks claims are true, not that the run answered what was asked. `bin/check-run` does not read A4, so no lint change. Version stays v0.2 (field test still open). `/contract-review` not yet run on this change.
- **2026-10-06, contract history entry: one header parser** (architecture review, user decisions). `bin/check-run` 0.5 and `bin/run-index` 0.2 read the A2 header through one module, `bin/runheader.py`, in place of two divergent regex sets: a bold `**Type:** trial` had passed the lint with Part C unchecked, and a bold `**Contract:** v0.2` rendered as pre-contract. Header fields now count only as plain `Key: value` lines (as A2 already wrote them); a bold field fails. The lint now enforces the group-folder Status rule and checks a group folder for its `Status:` only. No contract version change: the rules are unchanged, only their enforcement. Tests: `python3 -m unittest discover bin`.
- **2026-10-06, contract history entry: fetch-url writes its own fetch rows** (architecture review candidate #2, user decisions). `bin/fetch-url` 1.1.0 takes `--log FILE` and appends one Markdown row per attempt (access time, URL, method `direct`/`browser-ua`/`wayback`/`skip`, result) to a tool-only `fetches.md`; A1 lets `fetch-log.md` point to it instead of retyping rows (runs had spent 2–3 of ~10 minutes on the fetch log, and run 1's typed timestamp was wrong). `bin/check-run` 0.6 adds `fetches.md` to the timestamp-order check. No contract version change: the new file is optional. Tests: `bats bin`.
- **2026-10-11, contract history entry: `/contract-review` audit after the A4 Scope and fetch-log changes** (`contract-auditor`, Opus, high effort): 15 findings, 11 wording fixes applied (A1 `fetches.md` sentence as an instruction; harness "execution" not "run"; A3.4 [P] admits commit + path, as A1 already did; A3.10 "earlier run"; A4 value lists written one way, Scope's one line only for partly/no; ICD 203 §D.6.e(3) cited for A3.5, read in the saved source; Enforcement names the `Written:` check and that any `unknown` INDEX cell fails, as `bin/check-run` already did; every run needs QA; pointers name "Amendments and deviations"). User decisions (all as recommended): `fetches.md` pointing is optional (may, not must); A4 and the Review question compare "same result" (A3.8: verdict and key claims), not only the verdict; `QA by` date format and the `Result:` field name kept. No lint change. Skill check 4 now points to `STATUSES` in `bin/runheader.py`.
- **2026-10-11, contract history entry: v0.2 field test review; v0.2 adopted** (user decision). Runs under v0.2: `2026-10-06-opus-5-5-config-review`, `2026-10-06-software-factories`, `2026-10-07-programming-books`, and the trial `2026-10-11-review-subagent-trial` (`2026-10-06-precedence-line` abandoned). Review questions:
  - *Lint:* `check-run` passed first time on all 4; it caught no gap. What went wrong sat outside a presence lint: a weak Reproduce section, A4 after `done` (software-factories), A4 on 1 of 3 batches (programming-books).
  - *QA:* 6 wrong, overstated or not found of 99 [P] claims checked (2/25, 3/22, 0/37, 1/15); no verdict changed.
  - *Reproduce:* blind reproduction of `opus-5-5-config-review` by a fresh Opus subagent (Reproduce section only; `qa/opus-5-5-config-review-repro-{verdict,compare}.md`): same verdict and key counts; one top item (S3) missed because `~/.claude/settings.json` had changed. 9 gaps in the Reproduce section; the two worst break rules already in the contract (local input not pinned, A1; a script writing into the run's `sources/`, A3.7), and neither lint nor QA caught them.
  - *Overhead:* not measured on any v0.2 run; time it on the next run.
  - *Skips:* no `Skipped:` line in any v0.2 run.
  Decision: v0.2 adopted with its rules unchanged; one enforcement line added to the A4 template, `Reproduce inputs:` (QA checks A1 pinning and A3.7 scratch output). `bin/check-run` does not read A4, so no lint change. `/contract-review` not yet run on this line.
- **2026-10-11, contract history entry: `/contract-review` audit after adoption** (`contract-auditor`): 9 findings, all applied as wording fixes. The A4 `Reproduce inputs:` line becomes `Reproduce inputs and outputs`, names A1's own record (path and sha256 or mtime) in place of "pinned", spells out A3.7 as no step writing into `sources/`, and applies even when Reproduce was not followed; the header line reads "Contract v0.2", not "Status"; A3.4's citation rule covers every [P]; Enforcement 3 no longer repeats the QA-before-`done` rule; Review questions point to the next version. User decision: "pinned" means A1's existing fetch-log record (rules unchanged), not a new rule that every local input be recoverable. `bin/check-run`'s `unknown` message now says "a cell", matching its regex.
