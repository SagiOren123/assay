# Clinical diagnostic reasoning → debugging method

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

What can debugging and root-cause analysis (by humans and AI agents) take from clinical diagnostic reasoning? Covers differential diagnosis, the hypothetico-deductive method (Elstein, Shulman & Sprafka 1978), Bayesian updating (pretest/posttest probability, likelihood ratios), dual-process theory, cognitive biases (Croskerry 2003: anchoring, premature closure, availability), diagnostic timeouts and cognitive forcing strategies, "can't-miss" diagnoses, Occam vs Hickam, and diagnostic error rates.

## Method

- PubMed abstracts pulled via NCBI E-utilities (`efetch`, saved as `sources/pubmed-<PMID>-*.txt`). Full text read for Elstein & Schwartz 2002 (BMJ) and McGee 2002 (JGIM) from PMC. NASEM 2015 Summary chapter read from nap.edu (fetched via `bin/fetch-url`). Index: [`sources/INDEX.md`](sources/INDEX.md).
- Tags: **[P]** checked against primary text saved here · **[S]** secondary (one paper describing another's work) · **[U]** unverified / from memory / my inference.
- Most items are abstracts only. Numbers quoted from an abstract are [P] for "the paper says X"; the methods behind them were not checked.
- Elstein, Shulman & Sprafka 1978 (*Medical Problem Solving*) was not obtained. Its content here comes via Elstein & Schwartz 2002, so it is [S].
- The debugging mapping is **my inference** [U]. None of these sources studies software or LLM agents.

## Verdict

Yes, it transfers well, with a caveat. The parts that hold up are structural: **keep an explicit differential, update it with evidence weighted by how well it discriminates, and rank by danger as well as likelihood.** The most common cognitive failure in the error studies is **premature closure**, i.e. failing to consider the right answer at all [P: Graber 2005; Ely 2011]. Agents fail the same way when they lock onto the first plausible cause [U]. The caveat: training people to "know their biases" does **not** reduce errors. What helps a little is structured reflection or re-analysis and better domain knowledge [P: Norman 2017; Mamede 2010; Graber 2012]. So put the forcing step into the process (checklists, gates, required alternatives) instead of hoping for vigilance.

## Comparison: clinical concept → debugging analogue

| Clinical concept | Evidence | Debugging analogue [U: mapping is mine] |
|---|---|---|
| Hypothetico-deductive: generate a few hypotheses early, use them to guide data collection | [S] Elstein & Schwartz 2002 describing Elstein 1978 | Write down 2–4 candidate causes before collecting logs. Each one predicts specific observations |
| Pattern recognition (experts, easy cases) vs systematic hypothesis testing (hard cases) | [P] Elstein & Schwartz 2002 | Fast "seen this before" fix is fine for familiar bugs. Switch to an explicit differential when the first fix fails or the bug is novel |
| Bayes: posttest = f(pretest, LR) | [P] Elstein & Schwartz 2002; McGee 2002 | Prior = base rate of this failure class. Evidence weight = how much more likely the observation is under H1 than H2 |
| LR ≈ 1 changes nothing | [P] McGee 2002 table (LR 1 → 0%) | A log line that every hypothesis predicts is not evidence. Pick tests that split the differential |
| Anchoring and insufficient adjustment; conservatism | [P] Elstein & Schwartz 2002 | First stack trace or first agent guess becomes the anchor. Later evidence gets under-weighted |
| Availability | [P] Elstein & Schwartz 2002; Mamede 2010 | "Last incident was DNS, so it's DNS again" |
| Premature closure is the most common cognitive cause | [P] Graber 2005 | Agent declares root cause after the first passing test |
| Cognitive forcing / checklists / differential checklist | [P] Ely 2011 (proposed, not rigorously evaluated) | Required "what else could it be?" step before closing a ticket or accepting an agent's RCA |
| Reflection (structured re-analysis) beats non-analytic recall on look-alike cases | [P] Mamede 2010 | Second pass: re-list findings, ask what fits and what doesn't for each candidate |
| Bias-awareness training doesn't work; knowledge reorganization helps a little | [P] Norman 2017 | Don't rely on "be careful" prompts. Supply system-specific failure catalogs and runbooks |
| "Big Three" dangerous categories = ~74% of serious malpractice harms | [P] Newman-Toker 2019 | Keep a can't-miss list (data loss, security breach, corruption, silent wrong results) and rule it out explicitly |
| Occam (one unifying cause) vs Hickam (several concurrent causes) | [U] | Incidents often have several contributing causes. Don't stop at the first one that explains "most" symptoms |

## Body

### Hypothetico-deductive method and pattern recognition

- Earliest formulation: hard cases are solved by "generating a limited number of hypotheses early in the diagnostic process and using them to guide subsequent collection of data". Each hypothesis predicts which findings should be present [P: Elstein & Schwartz 2002, citing ref 1 = Elstein, Shulman & Sprafka 1978 → S for the 1978 book].
- Successful and unsuccessful diagnosticians both use hypothesis testing. Accuracy depends more on **mastery of content** than on strategy [P: Elstein & Schwartz 2002].
- Experts in familiar situations often don't test hypotheses explicitly. They use pattern recognition or direct retrieval. "Easy cases can be solved by pattern recognition: difficult cases need systematic generation and testing of hypotheses." Easy vs hard depends on the clinician's experience [P: Elstein & Schwartz 2002].
- Elstein 1978 is often said to report a typical count of about 4 simultaneous hypotheses (range ~3–5) [U: from memory, not seen in the saved text].

### Bayesian reasoning, pretest and posttest, likelihood ratios

- Diagnosis = opinion revision. Posttest probability depends on pretest probability and the strength of evidence (the likelihood ratio). Bayes describes how people should reason, not how they do. Only a minority of clinicians use it day to day [P: Elstein & Schwartz 2002].
- Bayes points at two error classes: a wrong pretest estimate, or a wrong estimate of evidence strength [P: Elstein & Schwartz 2002].
- McGee's bedside rule: **LR 2 / 5 / 10 → +15 / +30 / +45 percentage points**, and LR 0.5 / 0.2 / 0.1 → −15 / −30 / −45. Within 10 points of the exact answer for pretest probability 10–90% (mean error 4%). Not valid at the extremes, but at <10% or >90% further testing is usually unnecessary anyway [P: McGee 2002].
- Worked example: bulging flanks (LR 2.0) moves ascites from 40% to 57% exact (≈55% by the rule) [P: McGee 2002].

### Dual-process theory

- Dual-process (System 1 intuitive / System 2 analytic) is "the predominant approach". Croskerry offers a universal model built on it, with the caveat that not all reasoning fits either system neatly [P: Croskerry 2009 abstract].
- Errors come from **both** types. Type 1 errors come from associative memory and biases. Type 2 errors come from limited working memory. With more expertise, errors decrease [P: Norman 2017].
- Speed-vs-accuracy studies (Sherbino, Norman et al. ~2012) found that faster answers were not less accurate [U: from memory, not fetched].

### Cognitive biases (Croskerry 2003 and others)

- Croskerry 2003 coins the umbrella term "cognitive dispositions to respond" (CDRs) for perceptual failures, failed heuristics and biases. He lists them and proposes "cognitive debiasing", chiefly **metacognition**: step back and examine your own thinking [P: Croskerry 2003 abstract]. The full list (about 30 CDRs, including anchoring, premature closure, availability, search satisficing, confirmation bias) is [U]. Full text not read.
- Elstein & Schwartz 2002 define availability, representativeness (base-rate neglect, conjunction fallacy), and anchoring with insufficient adjustment, plus conservatism (under-revision when data arrive sequentially) [P].
- **Premature closure** is "the single most common cause" among cognitive factors. Graber 2005 defines it as "the failure to continue considering reasonable alternatives after an initial diagnosis was reached". 100 cases; system factors in 65% and cognitive in 74%; 5.9 factors per case; **faulty knowledge was uncommon** [P: Graber 2005].
- Availability bias can be induced experimentally. Second-year residents scored lower on look-alike cases (1.55 vs 2.19 of 4) after recent exposure to similar cases, and **reflective reasoning** improved accuracy in both years [P: Mamede 2010, n=36].
- How much biases contribute to real-world error is "not well established". **Teaching bias recognition is ineffective.** Knowledge-reorganization strategies give "small but consistent benefits" [P: Norman 2017]. This is the main counterweight to the Croskerry debiasing program.

### Diagnostic timeouts, checklists, cognitive forcing

- Ely, Graber & Croskerry 2011 propose 3 checklists: (1) a general cognitive-approach checklist, (2) a differential-diagnosis checklist against "the most common cause of diagnostic error—failure to consider the correct diagnosis as a possibility", (3) disease-specific pitfalls plus "cognitive forcing functions". **Developed informally, not rigorously evaluated** [P: Ely 2011].
- Graber 2012 narrative review: 141 articles, 42 with tested interventions, grouped as knowledge/experience, reasoning skills (reflection, metacognitive review), and cognitive "help" (decision support, second opinions). Evaluations were mostly trainees in artificial settings, so results are hard to extrapolate [P: Graber 2012].
- "Diagnostic timeout" as a named practice (pause before closing: what else, what doesn't fit, can't-miss ruled out?) [U: term and exact form from memory; attributed to Graber/Trowbridge circa 2008–2012; not fetched]. "Cognitive forcing strategies" as Croskerry's term (Ann Emerg Med 2003) [U].

### Can't-miss diagnoses

- Malpractice claims 2006–2015 (CRICO, 28.7% of US claims): vascular events, infections and cancers accounted for **74.1%** of high-severity misdiagnosis cases. 15 diseases → 47.1%. Top in each category: stroke, sepsis, lung cancer. **85.7%** of causes involved clinical-judgment factors [P: Newman-Toker 2019].
- Implication: a short can't-miss list covers most serious harm. The 2024 follow-up says 15 diseases → 50.7% of serious harms; the top 5 (stroke, sepsis, pneumonia, VTE, lung cancer) → 38.7% [P: Newman-Toker 2024].
- "Rule out worst first" as a teaching heuristic (e.g. chest pain: MI, PE, dissection) [U: standard teaching, no source fetched].

### Occam's razor vs Hickam's dictum

- Occam (parsimony): prefer one diagnosis that explains all findings. Hickam's dictum (attributed to John Hickam, 1950s): "patients can have as many diseases as they damn well please." Saint's triad is cited as a counterexample to parsimony in older patients [U: all from memory, no primary source exists or was fetched; the attribution is oral tradition].
- PubMed has many case reports titled "Occam's razor or Hickam's dictum?" (e.g. PMID 26699763, Thorax 2016). That shows the phrase is in current use, nothing more [P for existence only; reports not read].

### Diagnostic error rates (primary numbers)

- **NASEM 2015** definition: diagnostic error is "the failure to (a) establish an accurate and timely explanation of the patient's health problem(s) or (b) communicate that explanation to the patient" [P: NASEM Summary].
- NASEM figures: ~**5%** of US adults seeking outpatient care per year; diagnostic errors contribute to ~**10% of patient deaths** (postmortem research); **6–17% of hospital adverse events**; leading type of paid malpractice claim; "most people will experience at least one diagnostic error in their lifetime". Eight goals for improvement [P: NASEM Summary].
- **Singh, Meyer & Thomas 2014**: outpatient error rate **5.08%**, ≈12 million US adults/yr, about half potentially harmful. Based on 3 studies (e-trigger primary-care returns; colorectal and lung cancer missed opportunities) [P: Singh 2014].
- **Shojania 2003** autopsy meta-analysis: median major error 23.5%, class I (likely affected outcome) 9.0%. Falling ~19%/decade (major) and ~33%/decade (class I). Contemporary estimate: class I 4.1–6.7% [P: Shojania 2003].
- **Newman-Toker 2024**: ~**795,000** US deaths or permanent disabilities per year from misdiagnosis (plausible range 598k–1.02M; conservative 549k). Per Big-Three case: error 11.1%, serious harm 4.4% [P: Newman-Toker 2024]. Caveat: extrapolated model; the authors disclose diagnostic-error advocacy roles [P].

## Top lessons for AI-era work

All mappings below are [U] (my inference).

1. **Write the differential down.** Before acting, the agent or human lists 2–4 candidate root causes, each with what it predicts. No list means no root-cause claim.
2. **Cheapest discriminating test first.** Choose the next check by how well it separates the candidates relative to its cost. A log line every hypothesis predicts has LR ≈ 1 and is worth nothing (McGee).
3. **Use base rates as priors.** Ask what usually breaks here (config, deps, recent deploy) before reaching for exotic causes. Representativeness ignores base rates (Elstein).
4. **Gate premature closure.** Before an agent marks a bug fixed or an RCA done, require answers to: what else could explain this? What finding does my cause *not* explain? (Graber 2005, Ely 2011).
5. **Can't-miss list per system.** Explicitly rule out data loss, corruption, security exposure and silent wrong output, even when they're unlikely (Newman-Toker 2019).
6. **Hickam over Occam for incidents.** Allow several concurrent causes. Don't stop at the first cause that explains most symptoms.
7. **Process beats "be careful".** Telling agents or humans to avoid bias doesn't help (Norman 2017). Structured re-analysis prompts (Mamede 2010) and checklists in the workflow do.
8. **Knowledge beats meta-strategy.** Accuracy tracks domain mastery (Elstein, Norman), so feed agents system-specific failure catalogs, runbooks and past incidents.
9. **Switch mode on failure.** Pattern-match fixes are fine for familiar bugs. When the first fix fails, switch to a full hypothesis-driven differential (Elstein's easy/hard split).
10. **Fresh-eyes review counters anchoring.** A second agent or person gets the raw findings, not the first agent's conclusion. This parallels "second opinions" (Graber 2012) and the anchoring finding (Elstein).
11. **Close the feedback loop.** Track whether "root causes" held (recurrence after fix), since limited diagnostic feedback is one of NASEM's named causes.
12. **Watch automation bias when an agent supplies the differential**: see [`../2026-10-03-automation-human-factors/`](../2026-10-03-automation-human-factors/README.md). For 5 Whys and Kepner-Tregoe as RCA structures, see [`../2026-10-03-proven-legacy-standards/`](../../2026-10-03-proven-legacy-standards/README.md).

## Unverified / caveats

- **Elstein, Shulman & Sprafka 1978** (*Medical Problem Solving*, Harvard UP): not obtained. Content is via Elstein & Schwartz 2002 [S]. The "~4 hypotheses" figure is [U].
- **Croskerry 2003**: abstract only. The specific bias list and the exact "cognitive forcing strategies" wording are [U]. That term is used in Ely 2011 as "cognitive forcing functions" [P].
- **Diagnostic timeout**: the named practice and its attribution are [U].
- **Hickam's dictum / Saint's triad**: attribution and wording are [U]. No citable primary source.
- **Sherbino/Norman speed-accuracy results**: [U].
- **Abstract-level evidence**: Singh 2014, Shojania 2003, Graber 2005/2012, Mamede 2010, Norman 2017, Newman-Toker 2019/2024 and Croskerry 2009 are abstracts only. Methods were not audited.
- Mamede 2010 is small (n=36) and uses written cases. Graber 2005 is 100 selected cases (selection bias toward detectable errors). Error-rate estimates vary by definition and method (autopsy vs e-trigger vs claims).
- The whole debugging mapping is analogy [U]. No study tests these techniques on software debugging or LLM agents.
