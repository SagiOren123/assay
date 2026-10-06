# Completed staff work, MDMP, and time allocation as a model for orchestrator/subagent delegation

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Date: 2026-10-04. Markers: [P] verified in a primary source this run (saved copy in `sources/`), [S] secondary source read this run, [U] unverified or from memory.

## Question

Military doctrine on delegation and staff work: the "Completed Staff Work" memo (1942; attribution?), MDMP (FM 5-0; ATP 5-0.1), COA development/comparison, wargaming, staff estimates, staff studies / decision papers, confirmation briefs and backbriefs, rehearsals, the 1/3–2/3 rule. What do they say about how a subagent should return a finished, decision-ready product, and how an orchestrator should plan and allot time?

## Method

- Completed Staff Work: earliest full text found is a 9 Aug 1943 First Canadian Army reissue, transcribed by regimentalrogue.com (`sources/1943_completed_staff_work.htm`). Attribution checked against govleaders.org (`sources/completed-staff-work.php`), a Texas A&M extension leaflet by Kenneth Wolf (`sources/Leaf1673.pdf`), and Wikipedia (read, not kept).
- MDMP: current FM 5-0 (Nov 2024) and FM 5-0 (May 2022) **not obtained**. armypubs blocked the scripted fetch, the Wayback copy 404'd, and the ARN filename I tried was a guess. Used **FM 5-0 (20 Jan 2005)** from an ROTC mirror (elon.edu) instead: `sources/FM-5-0-2005.pdf`, text in `.txt`. It is a primary source, but superseded. Doctrinal claims below carry the date of the edition they come from.
- Mission command: ADP 6-0 (2019) from the sibling run's `sources/`, not refetched.
- Not fetched: ATP 5-0.1, FM 6-0, the 1942 Army and Navy Journal issue, the Rehm memo. ADA187184 (DTIC) arrived truncated and was discarded.
- Sibling notes, not redone here: [2026-10-03-proven-legacy-standards](../../2026-10-03-proven-legacy-standards/README.md) (commander's intent, OPORD, BLUF, AAR); [2026-10-03-classic-multi-agent](../2026-10-03-classic-multi-agent/README.md) (Contract Net, orchestrator-worker).

## Verdict

- **Completed Staff Work transfers directly to subagents.** The test it sets is that the chief only approves or disapproves. Applied to an agent: the returned product is a single recommended action in finished form (a diff, a command, a decision), checked against "would you sign it and stake your reputation on it" [P 1943 text §2, §7].
- **Doctrine already supplies a return schema.** The FM 5-0 staff study runs Problem, Recommendation, Background, Facts, Assumptions, COAs, Criteria (screening/evaluation/weighting), Analysis, Comparison, Conclusion, Coordination (concur/nonconcur), Approval [P FM 5-0 2005 Fig A-1]. Its 15-question "common problems" checklist works as a reviewer rubric for agent output [P A-33].
- **Orchestrator time rule:** spend at most 1/3 of the available time on your own planning and give at least 2/3 to subordinates. With parallel/collaborative planning the ratio can reach 1/5 to 4/5 [P FM 5-0 2005 ¶1-102]. Send warning orders early so subordinates can start in parallel [P ¶1-93].
- **Use confirmation briefs and backbriefs as cheap checks before execution.** In a confirmation brief, the subordinate restates intent, tasks, and purpose right after receiving the order. In a backbrief, the subordinate presents its completed plan before executing it [P ¶4-54, 4-55]. These map to "restate the task" and "plan-then-approve" gates on subagents.
- **Attribution is uncertain.** The usual story is that Col. (not yet Brig. Gen.) Archer L. Lerch drafted the memo for the Provost Marshal General, published in the *Army and Navy Journal* on 29 Jan 1942 [S govleaders; S Wolf leaflet says "developed by Colonel Archer L. Lerch in 1942"]. Competing attributions point to MacArthur's SWPA HQ (Rehm memo) and to Truman (James Webb oral history) [S Wikipedia]. No 1942 original was seen this run [U].

## Comparison table

| Doctrine element | What it is (source) | Agent analogue | Who owns it |
|---|---|---|---|
| Completed Staff Work | Staff solves the problem fully; chief approves or disapproves [P 1943 §2] | Subagent returns a finished, apply-ready recommendation | Subagent |
| "Answers, not questions" | "advise your chief what he ought to do, not … ask him what you should do" [P 1943 §3] | Resolve details with tools and peers; escalate only intent conflicts | Subagent |
| Rough-draft rule | A draft is allowed, but "must not be a half-baked idea" [P 1943 §5] | A partial result must be complete in substance, with its gaps labeled | Subagent |
| Final test | "would you be willing to sign … and stake your professional reputation" [P 1943 §7] | Self-verification gate before handback | Subagent |
| Staff study | Formal, coordinated, stand-alone body; annexes optional; includes implementing documents [P A-1, A-2] | Long-form report: body readable on its own, evidence in appendices | Subagent |
| Decision paper | Brief and not self-contained; requests action and attaches implementing docs [P A-34, A-35] | Short handback when the orchestrator already has the context | Subagent |
| Screening criteria | Suitable, feasible, acceptable, distinguishable, complete [P ¶2-41] | Filter candidate approaches before comparing them | Orchestrator / planner |
| Evaluation criteria | Short title, definition, unit, benchmark, formula [P ¶2-42] | Fix the scoring rubric *before* analysis | Orchestrator |
| Wargaming | "iterative process of action, reaction, and counteraction"; "should be allocated more time than any other step" [P ¶3-150, 3-151] | Red-team / adversarial pass on each candidate plan | Critic subagent |
| Decision matrix | Most common COA comparison technique [P ¶2-56] | Weighted scoring table in the handback | Subagent |
| Staff estimate | Each staff section assesses how its functional area affects each COA and recommends one [P ¶3-37] | Specialist subagents (security, perf, tests) score the same candidates | Specialist subagents |
| Nonconcurrence | Dissent stays attached, with a "consideration of nonconcurrence" answering it [P A-31, A-32] | Keep reviewer dissent verbatim; don't average it away | Orchestrator |
| 1/3–2/3 rule | ≤1/3 of time for own planning; 1/5–4/5 possible [P ¶1-102] | Cap orchestrator planning tokens/time; delegate early | Orchestrator |
| Planning timeline | Mission analysis 30%, COA development 20%, analysis/comparison/decision 30%, orders 20% (division example) [P ¶3-52] | Default budget split for an orchestrator's own planning third | Orchestrator |
| Warning orders | MDMP prescribes at least 3 WARNOs during planning [P ¶1-93] | Stream early task stubs so workers start in parallel | Orchestrator |
| Confirmation brief | Right after receiving the order: restate intent, tasks, purposes, and how they relate to others' tasks [P ¶4-54] | Subagent restates goal and constraints before acting | Subagent → orchestrator |
| Backbrief | Subordinate, given time to finish its plan, explains its actions start to finish; cheapest rehearsal [P ¶4-55] | Plan review before a costly or irreversible execution | Subagent → orchestrator |
| Mission orders | "results to be attained, not how they are to achieve them" [P ADP 6-0 2019 ¶1-53] | Brief the outcome and intent, not the steps | Orchestrator |

## Body

### Completed Staff Work: the memo

- Text (1943 Canadian reissue, matching govleaders' 1942-attributed text nearly word for word) [P transcription; S provenance]:
  - Definition: study of a problem and presentation of a solution "in such form that all that remains to be done … is to indicate his approval or disapproval of the completed action" (§2).
  - Piecemeal presentation is named as the failure mode, and it gets worse as problems get harder. "You may and should consult the other staff officers", but not the chief, on details (§2).
  - Converge on "a single proposed action—the best one of all you have considered" (§3).
  - Don't write a memo *to* the chief. Write one *for* the chief to send to someone else, so the chief can adopt it by signing. "If he wants comment or explanation, he will ask for it." (§4)
  - Payoff is more work for the staff officer and more freedom for the chief (§6).
- **Caveat for agents:** "single proposed action" conflicts with the staff study's requirement to show the COAs that were considered. Doctrine resolves this by putting the recommendation first and the analysis behind it (study §1 Problem, §2 Recommendation) [P Fig A-1]. That is BLUF, covered in the sibling note.

### Attribution

- Lerch: Colonel and Deputy Provost Marshal General in 1942. The University of Hawaii eVols catalog lists 1942 PMG memoranda that carry his correspondence [S search-result catalog entries, not opened]. The leaflet calls him "Colonel Archer L. Lerch"; govleaders gives "Archer J. Lerch" (likely a typo) [S]. He later became a general officer and Military Governor in Korea [U, from memory].
- Publication: *Army and Navy Journal*, 29 Jan 1942 [S govleaders only; issue not seen].
- Rival claims: Brig. Gen. George A. Rehm memo crediting MacArthur's SWPA HQ, and James Webb crediting Truman [S Wikipedia, citing a Truman Library oral history and a 2009 Rehm posting]. The Rehm and Truman claims postdate Jan 1942 or concern later practice, so the Lerch/PMG origin is the most plausible [U, inference].
- Spread: Canadian Army reissue on 9 Aug 1943 (Brig. G.E.R. Smith, DDST, First Cdn Army) [P transcription]. Wikipedia says the earliest US Army publication is the *Army Information Digest*, Jan 1953 [S].

### MDMP (FM 5-0, 2005 edition)

- Seven steps: receipt of mission, mission analysis, COA development, COA analysis (war game), COA comparison, COA approval, orders production [P Fig 3-1]. Each step has defined inputs and outputs, including a WARNO after key steps. The step names have stayed the same in later editions [U for 2022/2024].
- COA screening: suitable, feasible, acceptable, distinguishable, complete [P ¶2-41]. Evaluation criteria have five defined parts [P ¶2-42].
- Wargame: action → reaction → counteraction, iterated per phase. It "tests and improves COAs" and may spawn a new COA [P ¶3-150–3-152].
- Tension inside the doctrine: ¶3-151 says the wargame gets "more time than any other step", yet the ¶3-52 sample timeline gives mission analysis 30% and lumps analysis, comparison, and decision together at 30% [P]. So treat the percentages as defaults to adjust "based on METT-TC" [P ¶3-53].
- Staff estimates are continuous, not one-shot. Each one evaluates the COAs from a functional area and recommends one [P ¶3-37].

### Time allocation

- 1/3–2/3: "they use one-third of the time available for their planning and allocate the remaining two-thirds to their subordinates" [P ¶1-102]. The rationale: "Few factors are more important than giving subordinates enough time to prepare" [P ¶1-101]. "When plans arrive late, subordinates can only react" [P ¶1-103].
- Worked example: with 48 h available, mission analysis is due at R+4h48m [P ¶3-53].
- Parallel planning, meaning two or more echelons planning at once, depends on timely WARNOs [P ¶1-91, 1-93].
- Current-edition wording (2022/2024) unverified. I believe the rule is retained [U].

### Briefs and rehearsals

- Company-level rehearsal types: confirmation brief, backbrief, combined arms rehearsal, support rehearsal, battle drill/SOP rehearsal [P ¶4-53]. ADP 6-0 lists "Backbriefs and rehearsals" as a form of command presence [P ADP 6-0 2019, Command Presence list].
- Confirmation brief = understanding check, done immediately. Backbrief = plan check, done after the subordinate has had time to plan [P ¶4-54, 4-55].

## Top lessons for AI-era work

1. **Approve/disapprove test.** Ask whether the orchestrator can apply the subagent's output (a patch, command, or decision) without redoing any work. If it can't, the work isn't finished.
2. **Recommendation first, with one pick.** The subagent returns its best option at the top. Rejected alternatives go in a short "COAs considered" section, not a menu for the orchestrator to choose from.
3. **Sign-it gate.** Before handing back, the subagent asks "would I stake correctness on this?" If not, it keeps working or labels exactly what is unverified.
4. **Facts separate from assumptions.** The return schema keeps observed facts and assumptions in separate fields, mirroring staff study §4/§5.
5. **Fix criteria before analysis.** The orchestrator states the scoring criteria in the brief. A subagent that adds new criteria mid-analysis is a red flag (A-33).
6. **Screen before comparing.** Drop candidate approaches that aren't suitable, feasible, acceptable, distinguishable, and complete before spending tokens on comparison.
7. **Cap orchestrator planning at 1/3.** Planning gets at most 1/3 of the wall-clock/token budget, and 2/3 goes to workers. Aim for 1/5 when task stubs can stream out early (the WARNO analogue).
8. **Confirmation brief on every delegation.** The subagent's first output restates the goal, constraints, and how its task fits with the others. Abort on a mismatch. It is the cheapest check available.
9. **Backbrief before irreversible work.** The subagent presents its plan for approval before migrations, deletions, or other expensive runs.
10. **Wargame the plan.** A critic subagent plays reaction/counteraction against the chosen plan (failure modes, adversarial inputs) before execution.
11. **Staff estimates in parallel.** Specialist subagents each score the same candidates from one lens (security, performance, tests), then report back to a single decider.
12. **Keep nonconcurrence.** Reviewer dissent stays attached to the result verbatim, along with the orchestrator's answer to it. Never smooth it away.
13. **Answers, not questions, within limits.** A subagent resolves details from tools and docs ("consult the other staff officers"). It escalates only when intent is ambiguous or the decision exceeds its authority, never piece by piece.

## Unverified / caveats

- **FM 5-0 2022 and 2024 not read.** Every MDMP, timing, and rehearsal paragraph number cited is from the **2005** edition. Wording, numbering, and percentages may have changed [U].
- **ATP 5-0.1 not read.** I believe it is *Army Design Methodology* (2015), not an MDMP manual, so the question's pairing of it with MDMP may be off [U, from memory].
- **No 1942 original seen.** Lerch authorship, the 29 Jan 1942 *Army and Navy Journal* date, and the PMG office origin rest on govleaders.org and the Wolf leaflet [S]. The Rehm/MacArthur and Truman/Webb claims come from Wikipedia only [S].
- **Lerch's rank and later career** (Brig./Maj. Gen., Korea military governor) are from memory [U]. In 1942 he was a Colonel [S].
- The 1943 text is a hobbyist web transcription, not a scan [P for content, S for fidelity].
- The 1/5–4/5 ratio is doctrinal aspiration, not measured performance. No empirical study of the 1/3–2/3 rule was found or sought [U].
- The agent analogues in the table and lessons are my mapping, not doctrine.
