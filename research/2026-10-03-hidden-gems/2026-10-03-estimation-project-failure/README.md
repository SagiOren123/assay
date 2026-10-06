# Software estimation and project failure — and what agents change

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Date: 2026-10-04. Markers: **[P]** primary-verified (source read, saved in `sources/`), **[S]** secondary, **[U]** unverified / written from memory.

## Question

What do 45 years of estimation research (COCOMO, function points, cone of uncertainty, planning fallacy / reference-class forecasting, CHAOS + critiques, Brooks) and official failure post-mortems (FBI VCF, Healthcare.gov) teach — and do AI coding agents change estimation, essential vs accidental complexity, or the evidence base (2023–2026)?

## Method

- Fetched + read primaries: Brooks 1986 NSB; Flyvbjerg 2006 (*Project Management Journal* 37(3):5–15; arXiv 1302.3642 posted 2013, RCF + Kahneman/Tversky lineage); Eveleens & Verhoef 2010 IEEE Software (author PDF, VU); DOJ OIG Audit 05-07 full report, 95 pp (Wayback copy); GAO-14-694; METR RCT (arXiv 2507.09089); METR time-horizon (arXiv 2503.14499 v4); METR blog 2026-02-24 uplift update. All in `sources/` (+ `.txt` extracts).
- Not fetched (books / paywalled): Boehm 1981/2000, Albrecht 1979, Brooks MMM 1975 book, McConnell 2006, Kahneman & Tversky 1979 original, Glass critiques, HHS OIG Healthcare.gov report → all [U].

## Verdict

- **Estimation fails mostly from bias + changing requirements, not missing formulas.** Inside-view forecasts are systematically optimistic; outside view (reference class) is the only well-evidenced correction [P Flyvbjerg 2006]. Both official post-mortems name requirements churn + weak oversight, not coding speed [P DOJ OIG 05-07; P GAO-14-694].
- **Headline failure stats are weak.** CHAOS "16% success" rests on definitions that count forecast accuracy as project success; Eveleens & Verhoef call results "misleading, one-sided, pervert the estimation practice, and result in meaningless figures" [P].
- **Agents attack accidental complexity; Brooks's essence argument still binds.** If accidental work < 9/10 of effort, zeroing it cannot give 10x [P Brooks 1986]. Agents shrink coding/typing; specification, requirements, verification (essence) remain.
- **Agents make estimation *harder* short-term: humans mis-forecast AI speedup itself.** METR RCT: devs forecast −24% time, believed −20% after, measured **+19%** (slower) [P]. Feb 2026 follow-up: likely faster now, but data "only very weak evidence" due to selection effects [P METR 2026-02-24].
- **New estimation unit exists for agents:** 50%-success time horizon (~110 min for o3-era frontier; doubling ~7 months since 2019) [P METR time-horizon v4] — a capability reference class, not a project-estimate tool; external validity flagged by authors [P].

## Comparison table

| Item | Year / source | Claim | Status | Holds in agent era? |
|---|---|---|---|---|
| COCOMO / COCOMO II | Boehm 1981 / 2000 | Effort = a·Size^b × cost drivers; diseconomy of scale (b>1) | [U] | Size input (KLOC/FP) loses meaning when code is cheap to generate; scale diseconomy (integration, communication) persists [U inference] |
| Function points | Albrecht 1979 (IBM) | Size by user-visible function, not LOC | [U]; FP used as forecast unit in Eveleens org Y [P] | More relevant: function-based size survives LOC inflation by agents [inference] |
| Cone of uncertainty | Boehm 1981; McConnell 2006 | Early estimates range ~0.25x–4x, narrows as decisions made | [U] for ranges; Eveleens f/a plots "resemble Boehm's cone" [P] | Yes — cone narrows by *decisions*, not typing; agents don't make decisions disappear |
| Planning fallacy / RCF | Kahneman & Tversky 1979; Flyvbjerg 2005/2006 | Inside view optimistic; use distribution of comparable actuals | [P] via Flyvbjerg 2006 (cites K&T 1979a,b) | Yes — and applies to forecasting AI speedup (METR) [P] |
| CHAOS | Standish 1994+ | 16% success, 53% challenged, 31% failed (1994) | [P] as quoted by Eveleens & Verhoef | Avoid as evidence |
| CHAOS critique | Eveleens & Verhoef 2010; Glass 2005/06 | Definitions + biased forecasts → meaningless rates | [P] E&V; [U] Glass | Same trap for AI-productivity claims (self-report) |
| Mythical Man-Month | Brooks 1975 | Adding people to late project makes it later; communication O(n²) | [U] (book not fetched) | Analog for parallel agents: coordination cost — see [classic-multi-agent](../2026-10-03-classic-multi-agent/) |
| No Silver Bullet | Brooks 1986 | No single tech gives 10x in a decade; essence vs accident | [P] | Strongest frame for agents |
| FBI VCF | DOJ OIG 05-07, Feb 2005 | >3 yrs, $170M, no clear timetable; requirements changed post-9/11 | [P] | Requirements churn unchanged by agents |
| Healthcare.gov | GAO-14-694, Jul 2014 | Started with unknown requirements; FFM $56M→>$209M; launched without verifying performance requirements | [P] | Verification gap is *the* agent-era risk |
| METR RCT | arXiv 2507.09089 (2025) | 16 devs, 246 tasks, +19% time with AI | [P] | Direct evidence; early-2025 tools |
| METR uplift update | metr.org 2026-02-24 | Selection effects; new estimates −18% / −4% (see body) | [P] | Weak evidence of speedup |
| METR time horizon | arXiv 2503.14499 v4 | 50% horizon ~110 min (o3); doubling ~7 months | [P] | Capability trend ≠ project estimate |

## Body

### Classical estimation models

- **COCOMO (Boehm 1981, *Software Engineering Economics*)**: parametric effort model from KLOC with exponent >1 and multiplicative cost drivers; **COCOMO II (Boehm et al. 2000)** added early-design/post-architecture sub-models, scale factors, and FP/object-point sizing [U].
- **Function points (Albrecht 1979, IBM, GUIDE/SHARE/IBM application development symposium)**: count inputs, outputs, inquiries, files, interfaces; technology-independent size [U]. Eveleens & Verhoef's org Y forecast in function points (100 f/a ratios, 83 projects) [P].
- **Cone of uncertainty**: Boehm 1981 showed estimate error shrinking across phases; McConnell (*Software Estimation*, 2006) popularized it with ~4x/0.25x at initial concept [U]. Eveleens & Verhoef: their unbiased org's f/a ratios plotted over project time "resemble Boehm's" cone [P].
- Common thread [inference]: all models need a *size* input fixed early; error is dominated by size/requirements uncertainty, not productivity constants.

### Planning fallacy and reference-class forecasting

- Flyvbjerg 2006: explains inaccuracy by **optimism bias** (self-deception) and **strategic misrepresentation** (deliberate); cures differ [P].
- RCF "achieves accuracy by basing forecasts on actual performance in a reference class of comparable projects", bypassing optimism bias + misrepresentation; "outside view" vs conventional "inside view" [P]. Lineage: Kahneman & Tversky 1979a,b; Kahneman's 2002 Nobel [P as cited by Flyvbjerg].
- Neglect of distributional information "perhaps the major source of error in forecasting" (Flyvbjerg quoting K&T) [P].
- APA officially endorsed RCF [P Flyvbjerg 2006]. First practical instance: UK/Edinburgh tram cost forecasts with optimism-bias uplifts [P, details in paper].

### CHAOS and its critics

- Standish 1994: 16% success, 53% challenged, 31% failed; sample 365 respondents / 8,380 applications [P as reported by E&V].
- Eveleens & Verhoef 2010 (IEEE Software 27(1)) [P]:
  - Standish "success" = cost/time f/a ≥ 1 and functionality f/a ≤ 1 → measures *forecast accuracy against initial estimate*, not value.
  - Applied Standish definitions to 1,211 real projects; showed an org with unbiased, high-quality forecasts (median EQF 8.5, DeMarco's Estimation Quality Factor) still gets labelled poorly, while padded estimates look "successful".
  - Conclusion: definitions "misleading, one-sided, pervert the estimation practice, and result in meaningless figures".
- Glass (CACM ~2005/2006, "The Standish report: does it really describe a software crisis?") argued similar: unpublished method, implausible failure rates [U].

### Brooks

- **MMM (1975)**: Brooks's law — adding manpower to a late project makes it later; ramp-up + intercommunication n(n−1)/2; "no silver bullet" precursor ideas; conceptual integrity via surgical team [U].
- **No Silver Bullet (1986)** [P]:
  - "no single development, in either technology or management technique, which by itself promises even one order-of-magnitude improvement within a decade in productivity, in reliability, in simplicity."
  - Essence = "conceptual structures that compose the abstract software entity"; accidents = difficulties of representing them.
  - Arithmetic: unless accidental work "is more than 9/10 of all effort, shrinking all the accidental activities to zero time will not give an order of magnitude improvement."
  - Promising attacks on essence: buy vs build, requirements refinement + rapid prototyping, "growing" software incrementally, great designers [P].
- Agent mapping [inference]: code generation, boilerplate, API lookup, syntax = accident. Deciding what to build, specifying, reconciling conflicting requirements, verifying = essence. Brooks's 9/10 bound applies to agents directly. His own "promising" list (prototyping, incremental growth) is exactly where agents help — cheap prototypes reduce essential uncertainty faster, i.e. narrow the cone sooner.

### Official failure reports

- **FBI Virtual Case File — DOJ OIG Audit 05-07 (Feb 2005)** [P]:
  - Trilogy: began 3-yr, $379.8M; grew to $457.8M by FY2002; total $581.1M.
  - VCF: "after more than three years and $170 million expected to be spent", no clear timetable; FICMS successor "unlikely to benefit substantially" from that spend.
  - Causes: design changes after mission shift to counter-terrorism (post-Hanssen, OKC docs, 9/11); poor early management decisions; inadequate oversight; lack of sound IT investment practices.
  - Extra $78M acceleration funding → phases 1–2 "not completed any faster than originally planned" — Brooks's law at budget scale [P fact; inference link].
  - Full report saved (95 pp). It confirms SAIC was the UAC/VCF contractor (awarded June 2001) and that SAIC delivered the first VCF version in December 2003, which the FBI did not accept [P]. The "700k-line" figure is not in it [U].
- **Healthcare.gov — GAO-14-694 (July 2014)** [P]:
  - Task orders issued "when key technical requirements were unknown"; cost-reimbursement contracts; no required acquisition strategy.
  - FFM obligations $56M → >$209M (Sep 2011–Feb 2014); data hub $30M → ~$85M.
  - Changing requirements + CMS decisions → delays, wasted contractor effort; key approvals delayed; "launched Healthcare.gov without verification that it met performance requirements."
  - HHS OIG follow-up case study (2016, OEI-06-14-00350) on management failures [U — not fetched].
- Common cause in both [inference]: requirements instability + no verification gate + schedule fixed politically. None is a typing-speed problem.

### Agent-era evidence (2023–2026)

- **METR RCT (Becker et al., arXiv 2507.09089, July 2025)** [P]:
  - 16 experienced devs, 246 real issues (~2 h avg), mature repos, avg 5 yrs experience on repo; tools mainly Cursor Pro + Claude 3.5/3.7 Sonnet; Feb–Jun 2025.
  - Forecast −24% time; post-hoc belief −20%; measured **+19%** (CI +2% to +39% per METR 2026 post). Experts forecast −39% (econ), −38% (ML).
  - Evaluated 21 candidate factors; slowdown "unlikely to primarily be a function of our experimental design".
  - Estimation lesson: self-reported AI speedup is a biased inside view — the planning fallacy, measured.
- **METR uplift update (2026-02-24)** [P]:
  - New study from Aug 2025 compromised: developers refused to work without AI; 30–50% withheld tasks they didn't want to do without AI; pay cut $150→$50/h; time measurement unreliable with concurrent agents.
  - Returning devs: speedup estimate "−18%" (CI −38% to +9%); new devs "−4%" (CI −15% to +9%); METR frames raw results as "some evidence for speedup" and says estimates are likely a lower bound. Sign convention: % change in task time, negative = faster. Checked on the post: it reports the 2025 result on the same scale ("tasks to take 19% longer, with a confidence interval between +2% and +39%") and calls the new numbers "some evidence for speedup" [P]. Both new intervals cross zero, so neither is significant.
  - METR: "likely that developers are more sped up ... in early 2026", but data "only very weak evidence for the size".
- **METR time horizon (Kwa, West et al., arXiv 2503.14499 v4)** [P]:
  - 50%-task-completion time horizon: human-expert time of tasks AI completes at 50% success. o3-era frontier ~110 min; doubling ~every 7 months since 2019, "may have accelerated since 2024".
  - Extrapolation: within 5 years, month-long human tasks — conditional on generalizing to real-world software tasks (authors flag external validity).
  - v1 (Mar 2025) headline was ~50 min for Claude 3.7 Sonnet [U from memory].
- Other 2023 RCT: Peng et al. (arXiv 2302.06590) Copilot, 55.8% faster on a greenfield HTTP-server task [U — title confirmed in search, number from memory]. Contrast with METR: greenfield toy task vs mature repo — reference class matters.

### Do agents change estimation?

- **Size input breaks** [inference]: LOC/KLOC (COCOMO input) inflates cheaply; FP / user-visible function or test-defined acceptance survives.
- **Productivity constant becomes volatile**: capability doubling ~7 months [P METR] means historical reference classes go stale quickly; RCF needs recent, tool-matched classes.
- **Error moves to verification + requirements**: both official reports already located failure there [P]; agents increase output rate, so unverified output grows faster [inference]. Formal/spec-driven checks become cheaper relative to code — see [formal-methods-revival](../2026-10-03-formal-methods-revival/).
- **Coordination cost returns with parallel agents**: METR couldn't even measure time reliably with concurrent agents [P]; Brooks's n² intercommunication is the prior [U MMM] — see [classic-multi-agent](../2026-10-03-classic-multi-agent/).
- **Essence unchanged**: Brooks's 9/10 bound [P] means agent gains are capped unless agents also reduce essential work (spec, design, reconciliation) — open question, no primary evidence found.

## Top lessons for AI-era work

1. Estimate agent tasks from logged actuals (outside view), never from "the agent will do it fast" — METR devs mis-forecast by ~40 points.
2. Measure agent speedup with timed A/B on your own tasks; treat self-reported uplift as [U].
3. Size work by acceptance criteria / user-visible function, not generated LOC or PR count.
4. Fix requirements before fan-out: VCF and Healthcare.gov failed on churn, which agents amplify (more code built on wrong spec).
5. Make verification a hard gate (tests, perf checks, spec) — "launched without verification" is the agent default unless blocked.
6. Use agents to buy down the cone early: cheap throwaway prototypes to resolve essential uncertainty, then estimate.
7. Don't add parallel agents to a late task; coordination/merge cost is Brooks's law with new labour.
8. Match task length to time horizon: decompose into chunks well under the model's 50% horizon; 50% success is not shippable reliability.
9. Re-baseline reference classes every model generation (~months), not yearly.
10. Ignore CHAOS-style headline rates (and vendor "Nx productivity" stats) unless definitions + sample are published.

## Unverified / caveats

- [U] COCOMO/COCOMO II details, Albrecht FP components, McConnell cone ranges (0.25x–4x), MMM content (Brooks's law, n² comms): books not fetched; from memory.
- [U] Kahneman & Tversky 1979 original ("Intuitive prediction: biases and corrective procedures") not read — only as cited by Flyvbjerg 2006.
- [U] Glass's CHAOS critique citation/year; Peng et al. 55.8% figure; METR time-horizon v1 "~50 min Claude 3.7" figure; HHS OIG 2016 Healthcare.gov report ID.
- DOJ OIG 05-07: the saved file is the full 95-page report (Wayback copy; original oig.justice.gov URL 404). Corrected 2026-10-04: an earlier caveat said only the 5-page summary was obtained. SAIC and the Dec 2003 delivery are [P]; lines of code are not in the report.
- METR time-horizon PDF is v4; arXiv stamp reads "10 Jul 2026" — numbers here are from that version, not the March 2025 original.
- METR 2026 "speedup of −18%" sign: resolved 2026-10-04. It is the change in task time (negative = faster), matching the post's own phrasing of the 2025 +19%. The CI (−38% to +9%) crosses zero.
- METR RCT n=16, early-2025 tools, mature repos, experts on own code — weak transfer to greenfield, juniors, or 2026 agents (METR itself says so).
- Time horizon measured on benchmark suites (RE-Bench, HCAST, 66 novel shorter tasks); authors flag external validity.
- Agent-mapping statements marked [inference] are this note's reasoning, not source claims.


## Amendments

- 2026-10-04: Flyvbjerg paper re-dated 2013 → 2006 (the PDF says *Project Management Journal* 37(3), Aug 2006; 2013 is the arXiv posting). The DOJ OIG file is the full report, not the summary, so its caveat and the SAIC detail were updated. Found by the sources/INDEX.md backfill.
