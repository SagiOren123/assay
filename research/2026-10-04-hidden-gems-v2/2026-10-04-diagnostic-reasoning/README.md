# Clinical diagnostic reasoning for debugging (2026-10-04)

Status: abandoned
Abandoned: 2026-10-06, by the user; v2 not finished (no QA, 4 runs incomplete). The findings stand as unreviewed; the batch decisions are in `../../2026-10-03-hidden-gems/INTEGRATION.md`.
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: Cursor (Grok 4.7), plain prompt: research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): clinical diagnostic reasoning — differential diagnosis, Bayesian updating, and Croskerry's cognitive-bias research — as a method for debugging and finding root causes. Which practices have stayed solid for decades, what is the primary evidence, and which of them fit the user's Claude Code config as it is today?

## Verdict

**A short differential, used to choose the next observation, is the practice with a primary from 1959 that is still the frame in 2002–2011. The config already requires it. New `adopt` rows: 0.** Confidence: **medium**.

What the saved primaries support: list the candidates the case can resemble and use them to decide what to look at next [P: Ledley & Lusted 1959, `LedleyLu59.txt` lines 69–72; Elstein & Schwartz 2002, `PMC1122649-elstein2002.txt` lines 115–116]; update by how well a finding discriminates, and a likelihood ratio of 1 changes probability by 0 [P: Ledley, Bayes' formula, lines 459–466; McGee 2002, `PMC1495095-mcgee2002.txt` lines 121–122]. Croskerry 2003 named premature closure and proposed metacognition as the main remedy [P: `crosskerry1.txt` lines 14–16 and 212–214]. Norman 2017 finds that teaching people to recognise biases does not reduce errors, and that a general instruction to slow down has little effect beyond slowing [P: `Journal-Club-Geoff-Norman.txt` lines 22–27 and 392–400]. The content-directed questions Norman and Mamede describe — what fits, what does not, what else — are already the line applied on 2026-10-04 in `engineering-discipline.md` §1 (INTEGRATION.md row 3.4). This run does not reopen that decision.

Why medium: those claims were read in saved full texts (Ledley 1959, Elstein 2002, McGee 2002, both Croskerry 2003 papers, Croskerry 2009, Graber 2005, Ely 2011, Mamede 2010, Norman 2017, Graber 2012). The 1978 Elstein book and Kassirer 1989 were not obtained. Graber is a selected series of 100 cases, and Mamede is 36 residents on written cases. Applying any of this to an agent is inference. Assumption: a single-user Claude Code setup, which is what the config files show. What would change the verdict: a transcript of a root-cause claim that skipped the existing line (the gap would be compliance), or a trial in which naming biases reduced agent error (row 2 would become adopt).

## Method

PROTOCOL.md written 2026-10-04T22:19:27+03:00, before any fetch. Log: [`fetch-log.md`](fetch-log.md). Sources: [`sources/INDEX.md`](sources/INDEX.md).

Copied the 2026-10-03 run's sources and logged sha256. Fetched open full texts with `bin/fetch-url`. JAMA returned 403 for Graber 2005 and Mamede 2010; the saved files are Wayback copies, and both contain the article body. `bin/totext` on the new PDFs, the two Wayback pages, and the Elstein, McGee, and NASEM HTML.

**Selection.** Kept Ledley 1959 as the early primary for a differential plus Bayes; Elstein & Schwartz 2002 and McGee 2002 as the differential and likelihood-ratio papers already in hand; Croskerry 2003 (the catalogue and the forcing-strategies paper) and Croskerry 2009; Graber 2005, Ely 2011, Mamede 2010, Norman 2017, and Graber 2012 for what was later measured. Dropped Kassirer 1989 after no open PDF. The autopsy, outpatient-rate, and malpractice abstracts copied from the old run were not used: they state frequencies, not a practice. The NASEM summary was extracted and not cited.

Config check, read-only, hashed in the fetch log: `engineering-discipline.md`, `delegation.md`, `~/.claude/CLAUDE.md`, and `jq` keys of `~/.claude/settings.json` (no values copied). `rg` over rules, skills, hooks, and `~/.claude/CLAUDE.md` is in the fetch log.

## Evidence

**Differential, from 1959 through 2002.** Ledley and Lusted put this in the physician's own account of the job: list the diseases the case can reasonably resemble, then exclude them one by one [P: `LedleyLu59.txt` lines 69–72]. They say it is widely believed that errors of omission are the common failures of that list, and they quote Clendening and Hashinger on incompleteness [P for Ledley's sentence, lines 78–80; S for the Clendening book, which was not fetched]. The probability of the disease given the findings is Bayes' formula [P: lines 459–466]. They say the formal method is a foundation and is not meant for immediate direct application [P: lines 68–70].

Elstein and Schwartz, reviewing the cognitive literature, describe the same shape for hard cases: generate a limited number of hypotheses early and use each one to predict which findings should be present [P: lines 115–116]. They attribute that formulation to Elstein, Shulman, and Sprafka 1978 [S: the book is reference 1, line 215, and was not obtained]. Successful and unsuccessful diagnosticians both test hypotheses; accuracy tracks mastery of the content more than the strategy [P: lines 121–122]. Easy cases are solved by pattern recognition; difficult cases need the explicit list. Which cases are easy depends on the clinician's experience [P: line 137]. The correct diagnosis is often missing from the first list, and commitment to one hypothesis makes restructuring harder [P: line 139]. A count of about four simultaneous hypotheses does not occur in this extract [P: `rg` in the fetch log].

**Bayesian updating.** Elstein and Schwartz: post-test probability depends on the pretest probability and the likelihood ratio. Bayes says how one should reason. A minority of clinicians use it day to day. The two error classes are a wrong pretest estimate and a wrong estimate of how strong the evidence is [P: lines 145–147]. Interpreting every finding as fitting one hypothesis, and forgetting findings that do not fit, are errors in the implicit likelihood ratio [P: line 187]. Availability overweights vivid events [P: line 151]. Representativeness ignores base rates: a case that resembles a common disease and a rare disease equally is more likely the common one [P: line 153]. When findings arrive in sequence, probabilities move less than Bayes implies; that under-revision is called conservatism, and one account of it is insufficient adjustment from an anchor [P: lines 181–182].

McGee's table: a likelihood ratio of 1 changes probability by 0; 2, 5, and 10 correspond to about +15, +30, and +45 points, and 0.5, 0.2, and 0.1 to the same steps downward [P: lines 121–127 and 155–156]. The approximation stays within 10 points of the calculated answer for a pretest probability from 10% to 90% (mean error 4%) and is inaccurate outside that band [P: lines 95–96 and 157]. The worked ascites example moves 40% by about 15 points for a ratio of 2 [P: line 95].

**Croskerry, as proposal.** The 2003 Academic Medicine paper lists cognitive dispositions to respond, including anchoring, availability, base-rate neglect, confirmation bias, premature closure ("When the diagnosis is made, the thinking stops"), and search satisficing [P: `crosskerry1.txt` lines 137–149 and 212–224]. He says a trawl found at least 30 [P: lines 71–72]. The remedy he puts first is metacognition: step back and examine the thinking [P: lines 14–16]. He writes that considerable potential exists for reducing errors this way [P: lines 21–24]. The paper does not report a trial. The same year, the Annals of Emergency Medicine paper describes three levels of cognitive forcing strategy — universal, generic, and specific — and, for search satisficing, a second search once something has been found [P: `croskerry-cognitive-forcing-strategies-1.txt` lines 22–23 and 388–393]. That paper is a teaching method, not an outcome study. The 2009 paper calls dual-process theory the predominant approach and cautions that not all medical reasoning falls into one system or the other [P: `T8-Modelo-Razonamiento-Croskerry.txt` lines 11–22].

**What was later measured.** Graber, Franklin, and Gordon reviewed 100 internal-medicine cases gathered from autopsy discrepancies, quality assurance, and voluntary reports [P: `486642.txt` lines 145–147]. System factors contributed in 65% and cognitive factors in 74%, with 5.9 factors per case [P: line 147]. Premature closure — failing to keep considering reasonable alternatives after an initial diagnosis — was the single most common cognitive phenomenon; the table count is 39 [P: lines 131 and 303]. Faulty knowledge was uncommon (11 instances of inadequate knowledge or skills, 4 of them knowledge of a rare condition) [P: lines 147 and 291]. Of 23 heuristic instances, 14 were the assumption that every finding belonged to one cause when the patient had more than one [P: line 303]. The authors write that a different mix of cases would look different, and that voluntary reports carry selection bias [P: lines 337–339].

Ely, Graber, and Croskerry propose three checklists and say they were developed informally and have not been rigorously evaluated [P: `checklists-for-diag-errors-Croskerry-2011.txt` lines 12–26]. They call failure to consider the correct diagnosis the most common cause [P: lines 16–18].

Mamede and colleagues: 36 of 42 eligible residents, written cases, one sitting [P: `186585.txt` lines 179 and 183]. With a fast pass, second-year residents scored 1.55 on cases similar to a recent one and 2.19 on the others (perfect score 4) [P: line 149]. The reflection pass told them to list findings that support the diagnosis, findings that speak against it, findings that should have been present and were not, then alternative diagnoses, and to repeat that for each alternative [P: line 207]. Mean scores on the similar cases rose to 2.03 (second year) and 2.31 (first year), P = .006 [P: line 149]. Of the diagnoses carried over from the exposure phase, reflection corrected 5 of 14 (36%) in the first year and 8 of 26 (31%) in the second year; 50% and 63% were kept [P: line 245].

Norman and colleagues, reviewing that literature: both Type 1 and Type 2 processes contribute to error; biases can be induced, and how much they contribute in practice is not well established; teaching recognition of biases is ineffective; reorganising knowledge has small, consistent benefits [P: `Journal-Club-Geoff-Norman.txt` lines 16–27]. General admonitions to slow down, reflect, or be careful have minimal effect beyond slowing the process [P: lines 392–396]. Directing people at the content of the case showed some benefit [P: lines 410–420]. The saved PDF is a journal-club copy whose running header still says Acad Med. XXXX [P: line 70]. The title, authors, and abstract match the PubMed record copied with this run.

Graber and colleagues' 2012 narrative review: 141 articles, 42 with a tested intervention, mostly trainees in artificial settings [P: `cog-interventions-diag-error-graber-BMJ-QS-2012.txt` lines 36 and 61]. On second opinions they write that the overall impact appears mixed [P: line 969].

## Lessons (inference)

Each one applies a [P] claim above to this config. None of these is a clinical recommendation.

1. The line already in §1 is the content-directed pass, not the bias catalogue. Mamede's instructions were: what supports this, what speaks against it, what is missing, what else [P: `186585.txt` line 207]. Norman separates that from "be careful" [P: lines 392–420]. Croskerry's list of names was a proposal whose later review found no error reduction from recognition training [P: Norman lines 22–27].
2. "2–4" is the applied line's width. Elstein 2002 says a limited number and does not state a count in the extract read here [P: line 115; `rg`]. Croskerry notes that collapsing the list to three familiar labels can drop the serious remainder into "I don't know" and then not pursue it [P: `crosskerry1.txt` lines 172–175]. This run leaves the count as it was applied.
3. McGee's +15/+30/+45 steps are a memory aid for pretest probabilities between 10% and 90% [P: lines 155–157]. The part that matches a debugging note is the zero row: a finding every candidate predicts is not evidence [P: lines 121–122]. The existing "what each predicts" is that test. The point values do not transfer.
4. Base rate and "rule out the worst" are both in Croskerry's own list, as opposite pulls [P: `crosskerry1.txt` lines 143–145]. A single new sentence cannot carry both. A general admonition is what Norman found weak [P: lines 392–396]. The benefit he reports is reorganising knowledge the clinician already has [P: lines 396–400]. Inference: that benefit needs the frequencies, which a global rule does not contain.

## Unverified / caveats

- [U] The text of Elstein, Shulman, and Sprafka 1978. Elstein 2002 cites it as the source of the early-hypothesis account [S: line 215]. The book was not obtained. The "~4 hypotheses" figure is absent from the 2002 extract and stays [U].
- [U] Kassirer, "Diagnostic Reasoning," Ann Intern Med 1989. No open PDF. Not cited.
- [U] Hickam's dictum and the wording of a "diagnostic timeout." Neither was fetched. Graber 2005 does record, in these 100 cases, the assumption of a single cause when more than one was present [P: line 303].
- [U] That the copied PMC HTML still matches the live pages. `fetch-url` was not re-run on those URLs. The paragraphs above were read in the copies.
- [U] That the course PDFs of Croskerry 2003, the forcing-strategies paper, Ely 2011, Croskerry 2009, and Graber 2012 are byte-identical to the publisher files. Headers and citations match the articles named in the index.
- The Norman file is a journal-club PDF with an uncorrected running header (`Acad Med. XXXX;XX:00–00`, line 70). It is [P] for the words in that file.
- Graber 2005 and Mamede 2010 are Wayback HTML after HTTP 403 from jamanetwork.com. The results quoted above are in those files. They are not the publisher PDF.
- Graber 2005 states its own selection bias [P: lines 337–339]. Mamede is one session of written cases, and reflection left most of the carried-over diagnoses in place [P: line 245].
- The Maastricht CRIS page, which Semantic Scholar marked as the open copy of Mamede 2010, contains no PDF.
- Unpaywall returned HTTP 422 for both DOIs. No open-access URL came back from that call.

## Reproduce

1. Read `research/CONTRACT.md` and this run's `PROTOCOL.md`. This run: Cursor, Grok 4.7, plain prompt `research/2026-10-04-hidden-gems-v2/CURSOR-INSTRUCTIONS.md`.
2. Copy the 2026-10-03 `sources/` files named in `fetch-log.md`, or fetch the URLs in `sources/INDEX.md` with `/home/sagi/gitClones/assay/bin/fetch-url -o <run>/sources`. For the two JAMA URLs, a 403 followed by a Wayback HTML file is the expected result.
3. `bin/totext` on `LedleyLu59.pdf`, `crosskerry1.pdf`, `croskerry-cognitive-forcing-strategies-1.pdf`, `Journal-Club-Geoff-Norman.pdf`, `checklists-for-diag-errors-Croskerry-2011.pdf`, `T8-Modelo-Razonamiento-Croskerry.pdf`, `cog-interventions-diag-error-graber-BMJ-QS-2012.pdf`, `486642.html`, `186585.html`, `PMC1122649-elstein2002.html`, and `PMC1495095-mcgee2002.html`.
4. Re-read `~/gitClones/dotclaude/config/rules/engineering-discipline.md` lines 17–18. Same result means: (a) Ledley 1959 and Elstein 2002 both describe a short differential used to guide the next look; (b) McGee's likelihood ratio of 1 changes probability by 0, and the +15/+30/+45 rule is an approximation for pretest 10–90%; (c) Croskerry 2003 proposes metacognitive debiasing, and Norman 2017 finds recognition training ineffective; (d) zero new `adopt` rows, with the §1 line left as applied on 2026-10-04. Wording can differ.

## Deviations

- Planned Kassirer 1989 as the older differential paper if an open copy existed. No open PDF. Ledley & Lusted 1959 was fetched instead and used.
- Planned a publisher or PMC PDF of Graber 2005 and of Mamede 2010. Semantic Scholar marked Graber closed. JAMA returned 403. Wayback HTML of both articles was saved and read.
- Unpaywall returned 422 for both DOIs (2026-10-04T22:20:35+03:00). No URL from that service was fetched.
- The westerned.org PDF returned 403 on the first User-Agent and saved on the browser User-Agent.
- WebSearch call times were logged in one batch at 2026-10-04T22:20:29+03:00 after the calls returned, not with a `date` stamp on each call.
- The seven-PDF `fetch-url` run was one process from 2026-10-04T22:20:35+03:00 to 2026-10-04T22:21:15+03:00. The log gives that window, not a separate clock time per URL.
- The session prompt said to set `Status: done` after `check-run` passed. The contract, as it stands at the end of this run, says an agent that finishes sets `review`, and `done` needs a `Reviewed by:` line that this run does not have. Header is `review`.

## Amendments

None.

## Relation to earlier runs

Extends `../../2026-10-03-hidden-gems/2026-10-03-diagnostic-reasoning/`. That run left Croskerry 2003, the forcing-strategies paper, Graber 2005, Norman 2017, Ely 2011, and Mamede 2010 as abstracts, and it did not have a pre-1978 primary. This run read those full texts and Ledley & Lusted 1959. It agrees that premature closure is the cognitive failure the case series ranks first, and that a required differential beats a lecture on bias names. It drops the old run's "~4 hypotheses" figure, which is not in the 2002 extract, and it does not repeat Hickam or the diagnostic-timeout attribution. Agrees with `INTEGRATION.md` row 3.4: the differential-before-a-root-cause-claim line is already in `engineering-discipline.md` §1, and this run adds no further `adopt`.

## Fit with the user's config

`INTEGRATION.md` row 3.4 was applied on 2026-10-04 as one line in `engineering-discipline.md` §1. That decision is carried. Decision cells are empty for the user.

The live line, `~/gitClones/dotclaude/config/rules/engineering-discipline.md` lines 17–18:

> Before claiming a root cause, list 2–4 candidate causes and what each predicts; then answer "what else could explain this?" and "what does my cause not explain?".

| # | Lesson (what to do) | Evidence | Config now | Suggested | Cost | Decision |
|---|---|---|---|---|---|---|
| 1 | Before a root-cause claim, list a few candidates and what each predicts, then answer what else could explain the findings and what the chosen cause does not explain. | Limited early hypotheses that predict findings [P: Elstein 2002 lines 115–116]. Premature closure is the most common cognitive factor in the 100-case series [P: Graber 2005 lines 147 and 303]. The reflection pass that moved scores asked for findings for, findings against, and alternatives [P: Mamede 2010 line 207] | `engineering-discipline.md:17–18`, quoted above | skip — already applied, INTEGRATION 3.4. The "2–4" width is that applied line; Elstein 2002 says only "a limited number" [P: line 115] | 0 | |
| 2 | Leave out a catalogue of bias names and a "slow down and be careful" line. | Recognition training is ineffective, and a general admonition to slow down has minimal effect beyond slowing [P: Norman 2017 lines 22–27 and 392–396]. Croskerry 2003 offers the catalogue as a proposal and reports no trial [P: `crosskerry1.txt` lines 21–24] | Not in `rules/*.md`, `skills/*/SKILL.md`, `hooks/`, or `~/.claude/CLAUDE.md`. Command: `rg -n -i 'likelihood\|base.rate\|debias\|anchoring\|premature closure\|cognitive forcing'` over those paths (fetch log, 2026-10-04T22:24:26+03:00 and 22:25:48+03:00): no hits | skip — the evidence is against adding it. The content-directed questions are already row 1 | 0 | |
| 3 | Treat a finding every candidate predicts as non-evidence. Do not add the +15/+30/+45 mnemonic. | Likelihood ratio 1 changes probability by 0 [P: McGee 2002 lines 121–122]. The point steps are an approximation for pretest probability 10–90% [P: lines 155–157] | Row 1 already requires "what each predicts." No likelihood wording in the rules (same `rg`) | skip — the zero row is what "what each predicts" is for; the point values are a bedside memory aid and do not transfer as numbers | 0 | |
| 4 | Add a base-rate line ("prefer the common cause") or a can't-miss line. | Representativeness ignores base rates [P: Elstein 2002 line 153]. Croskerry lists base-rate neglect and, in the same entry, deliberately inflating a rare serious diagnosis [P: `crosskerry1.txt` lines 143–145] | Not present (same `rg`, no `base.rate` hit) | skip — the two instructions oppose each other [P: Croskerry lines 143–145]. A general admonition is what Norman found weak [P: lines 392–396]; the benefit he reports is reorganising knowledge the person already has [P: lines 396–400] | 0 | |
| 5 | Require the differential only after the first fix fails; a familiar pattern needs no list. | Easy cases by pattern recognition, difficult cases by an explicit list, and which is which depends on the clinician's experience [P: Elstein 2002 line 137] | The §1 line fires on the claim, including a familiar one (`engineering-discipline.md:17`) | skip — narrowing the line would reopen INTEGRATION 3.4. Elstein's split depends on experience the config cannot see | 0 | |

Under the table, practices aimed at other audiences: disease-specific can't-miss lists and malpractice categories (the Newman-Toker abstracts were copied and not used; they name vascular events, infections, and cancers); a second clinician's read, which Graber 2012 calls mixed [P: line 969] (`delegation.md:9` is a different check: re-run the artifact before relaying "done"); ward checklists, which Ely 2011 says were not evaluated [P: lines 25–26]; a failure catalog for a particular service, which is Norman's "knowledge matters" pointed at a place that has the frequencies, not at a rule loaded every session.

`~/.claude/CLAUDE.md` has none of the diagnostic wording (`rg` in the fetch log). `~/.claude/settings.json` keys are `agentPushNotifEnabled`, `autoCompactEnabled`, `autoMemoryEnabled`, `cleanupPeriodDays`, `effortLevel`, `enabledPlugins`, `extraKnownMarketplaces`, `hooks`, `includeCoAuthoredBy`, `inputNeededNotifEnabled`, `permissions`, `statusLine`, `theme`. `sandbox` is absent (`jq 'has("sandbox")'`). Hooks on disk are `feedback-surface.sh` and `skill-telemetry.sh`. None of these hold a diagnostic rule.
