# Human factors of automation → human-in-the-loop AI coding agents

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

## Question

What do 70 years of automation human-factors research (Fitts 1951, Sheridan & Verplank 1978, Bainbridge 1983, Sarter & Woods, Parasuraman et al. 2000, Lee & See 2004, Parasuraman & Manzey 2010) and primary accident reports (AF447, Asiana 214, Uber Tempe) say about supervising automation? How does it map to AI coding agents: permission-prompt fatigue, rubber-stamp review, deskilling, what the human keeps doing, how agents expose mode/state?

## Method

- Pulled original papers/reports, read relevant sections, grepped text for claims. Saved in `sources/`.
- Tags: **[P]** checked against primary text saved here · **[S]** secondary (another paper describing it) · **[U]** unverified / from memory / my inference.
- The AI-agent mapping is **my inference** from the findings. None of these sources studies LLM agents.
- Checklists, CRM, and sterile cockpit are covered in the sibling note [`../2026-10-03-proven-legacy-standards/`](../../2026-10-03-proven-legacy-standards/README.md) and are not repeated here.

## Verdict

- The problem is old and well documented. **Asking humans to monitor reliable automation and take over when it fails is a task design that fails in predictable ways.** Fitts said so in 1951 [P], Bainbridge called it "an impossible task" in 1983 [P], and the NTSB repeated it in 2019: "humans are very poor at this task" [P].
- **Failure modes:** vigilance decays within about 30 minutes; skills atrophy when unused; monitors lack the current-state picture needed to take over; checking a faster, better system in real time cannot work; mode changes the human did not command go unnoticed; trust drifts toward over-reliance. Training, practice, expertise, and a second person **do not eliminate** complacency or automation bias [P].
- **What works:** keep the human doing real work; check *effects* rather than every action; make automation fail **loudly** and make its mode and targets visible; let the human see the automation's process and track record so trust is calibrated; make humans accountable for the overall outcome; practise the manual skill deliberately.
- **For AI coding agents:** per-command approval prompts are classic low-signal monitoring and will turn into rubber-stamping. Move assurance to effect checks (tests, sandboxes, diffs, CI gates). Spend human attention on fewer, higher-stakes decisions. Have the agent always show its mode and announce mode changes. Keep humans writing and debugging code on purpose.

## Comparison table

| Source | Core claim | Failure mode named | Prescription | Agent mapping (inference) | Tag |
|---|---|---|---|---|---|
| Fitts (ed.) 1951, NRC report | Humans better at detection, perception, improvisation, long-term memory, induction, judgment. Machines better at speed/force, routine work, short-term storage, deduction, doing many things at once | "men, on the whole, are poor monitors"; skill loss from autopilot reliance | Caution before assuming men can monitor and take over; consider machines that monitor *men* | Have tools check the human and the agent (linters, tests); don't count on the human catching agent slips | [P] |
| Sheridan & Verplank 1978 (MIT/ONR) | Automation is a 10-level ladder, not on/off | — | Choose the level deliberately | Suggest → execute-on-approval → veto window → act-then-inform = permission-mode ladder | [S]/[U] |
| Bainbridge 1983 | Automating leaves the human the tasks the designer couldn't automate, with less practice | Skill decay, no working-memory picture of state, vigilance limit (~½ h), unable to check a faster system | Checks on effects; obvious failure; decisions the operator can follow; manual practice; simulators | Approval fatigue, rubber-stamp review, deskilling | [P] |
| Parasuraman, Sheridan & Wickens 2000 | 4 function types: info acquisition, info analysis, decision/action selection, action implementation, each with its own level | — | Set the level per type | Agent can read/search freely (acquisition) while edits/exec stay low-level (implementation) | [S] via Lee & See |
| Sarter & Woods (NASA CR-177617; HF 1995) | Glass-cockpit automation changes mode on its own, without direct pilot commands | Mode error, loss of mode awareness, "What is it doing? Why did it do that? What will it do next?" | Better feedback on automation state; fix gaps in mental models | Agent must show mode, targets, and uncommanded transitions | [P] (CR) / [S] (1995 paper) |
| Lee & See 2004 | Trust guides reliance when full understanding is impractical | Misuse (over-reliance), disuse | "Design for appropriate trust, not greater trust"; show past performance, process, purpose | Show agent track record, intermediate reasoning, confidence | [P] (preprint) |
| Parasuraman & Manzey 2010 | Complacency and automation bias share an attentional root | Omission + commission errors; under multitask load; in experts too | Training/instructions don't prevent it; accountability for overall performance helps a little; showing confidence info helps | Two humans rubber-stamping is no safer than one; multitasking supervisors are the worst case | [P] |
| BEA AF447 2012 | Automation handed control back in a degraded, surprising state | Startle, loss of cognitive control, no manual high-altitude training, misleading FD cues, stall warning not believed | Train manual handling and surprise; clear display of inconsistencies | Agent failure handed to a human with no context and rusty skills | [P] |
| NTSB AAR-14/01 Asiana 214 | Crew unintentionally deactivated airspeed control (A/T → HOLD) | Mode error from complexity; monitoring degraded by "automation reliance" | Simplify automation; train it better; practise manual flying | A silent mode switch (e.g. auto-accept left on) goes unnoticed | [P] |
| NTSB HAR-19/03 Uber Tempe | Safety driver distracted by phone; ADS detected the pedestrian 5.6 s before impact | Automation complacency; company had no countermeasures | Organisations must actively counter complacency | "Human approves everything" without countermeasures = Uber's safety model | [P] |

## Body

### 1. Fitts 1951: the ironies were already in the original

- The "Fitts list" (MABA-MABA) comes from Fitts (ed.), *Human Engineering for an Effective Air-Navigation and Traffic-Control System*, NRC, 1951 (DTIC ADB815893) [P, `sources/Fitts_1951_ADB815893.pdf`, summary + p.10].
  - Humans surpass machines in: detection, pattern perception, improvisation, long-term storage and recall, induction, judgment.
  - Machines surpass humans in: fast, precise force; repetitive routine; brief storage then complete erasure; deduction/computation; many operations at once.
- The same report warns: "men, on the whole, are poor monitors"; "great caution be exercised in assuming that men can successfully monitor complex automatic machines and take over if the machines break down"; engineers should consider "machines [that] would monitor men" [P, summary].
- It also covers skill maintenance: a pilot who "relies too much on the auto-pilot may lose some of his skill in manual control" [P, p.10].
- **Takeaway:** the static task-allocation reading of Fitts is a later simplification. Bainbridge argues the Fitts-list approach "is no longer sufficient" because it ignores integration and keeping the operator effective [P, Bainbridge §3].

### 2. Sheridan & Verplank 1978: levels of automation

- Report: *Human and Computer Control of Undersea Teleoperators*, MIT Man-Machine Systems Lab, 1978. DTIC ADA057655 (NTRL listing; NASA NTRS 19790007441). The PDF fetch failed (DTIC block, no Wayback copy).
- The 10-level scale, as usually reproduced in Parasuraman et al. 2000 [U, from memory, not checked against the primary]:
  1. No assistance.
  2. Offers all alternatives.
  3. Narrows to a few.
  4. Suggests one.
  5. Executes if the human approves.
  6. Gives the human a restricted time to veto, then executes.
  7. Executes, then must inform.
  8. Informs only if asked.
  9. Informs only if it decides to.
  10. Fully autonomous, ignores the human.
- Parasuraman & Manzey cite it as the root of supervisory-control work [S, P&M p.382].
- **Mapping:** coding-agent permission modes sit at level 5 (approve each tool call), level 6/7 (auto-accept edits with a visible diff afterwards), and level 8–10 (bypass/yolo). The research question is *which level for which function*, not the global setting.

### 3. Parasuraman, Sheridan & Wickens 2000: types × levels

- IEEE Trans. SMC-A 30(3):286–297. No open PDF found, so not primary-verified.
- Four types: information acquisition, information analysis, decision and action selection, action implementation [S, Lee & See 2004 preprint p.20–21].
- Lee & See add an observability point: acquisition automation can be watched even when not relied on, while action-implementation automation can't be observed unless you rely on it. This may explain why trust fails to recover after reliability improves [P, Lee & See p.21].
- **Mapping:**
  - Let the agent search, read, and summarise at high autonomy. This is observable and cheap to verify.
  - Keep irreversible implementation (pushes, deploys, deletes, migrations, network egress) at a low level.
  - Make implementation observable through diffs and logs.

### 4. Bainbridge 1983: Ironies of Automation

Automatica 19(6):775–779 [P, `sources/Bainbridge_1983_Automatica.pdf`].

**The ironies:**
- **Designer irony.** Designers see the operator as unreliable, yet designer errors are a major source of problems. Removing the operator "still leaves the operator to do the tasks which the designer cannot think how to automate", an "arbitrary collection of tasks" [P, §1].
- **Manual skill decay.** "Physical skills deteriorate when they are not used." A formerly experienced monitor "may now be an inexperienced one". Take-over happens when something is already wrong, so the operator needs to be *more* skilled and *less* loaded [P, §1.1.1].
- **Cognitive skill decay.** Knowledge retrieval depends on frequency of use. Current operators are "riding on their skills, which later generations of operators cannot be expected to have" [P, §1.1.2]. This is the deskilling and pipeline problem for junior developers.
- **Working storage.** On-line operators carry a predictive model of current state that takes 15–30 minutes to build. A monitor who must act fast does so "on the basis of minimum information" [P, §1.1.2, §2.2].
- **Vigilance.** It is "impossible for even a highly motivated human being to maintain effective visual attention towards a source of information on which very little happens, for more than about half an hour". Logging doesn't fix it: "people can write down numbers without noticing what they are" [P, §1.1.3]. This is approval fatigue, described in 1983.
- **The impossible check.** If a computer decides faster and on more dimensions, the human cannot check it in real time, only at a "meta-level" ("acceptable?"). "The human monitor has been given an impossible task" [P, §1.1.3].
- **Final irony.** "the most successful automated systems, with rare need for manual intervention, … may need the greatest investment in human operator training" [P, §2.3].
- "By taking away the easy parts of his task, automation can make the difficult parts … more difficult" [P, §3].

**Prescriptions:**
- Automatic control can "camouflage" failure by compensating until it is beyond control. "automatic systems should fail obviously" [P, §2.1].
- To be monitorable, the computer must decide "using methods and criteria, and at a rate, which the operator can follow", even if that is less efficient [P, §2.1].
- Raising the signal rate with fake failures backfires on trust [P, §2.1].
- Put checks on the **effects** of actions, not on the action sequence [P, §3.2]. This is the strongest single argument against per-command approval prompts.
- The human must know "which tasks the computer is dealing with and how", or you get the team problem of "no clear allocation of responsibility" [P, §3.4, citing Enstrom & Rouse].
- Hands-on control for part of each shift, or simulator practice [P, §2.3].

### 5. Sarter & Woods: mode error and automation surprise

Primary: Sarter & Woods, NASA CR-177617, *Cognitive Engineering in Aerospace Application: Pilot Interaction with Cockpit Automation* [P, `sources/Sarter_Woods_NASA-CR-177617.pdf`]. Journal version: "How in the world did we ever get into that mode?", Human Factors 37(1):5–19, 1995 [S, TRID/SAGE listings; not fetched].

- Wiener's three glass-cockpit questions: "What is it doing? Why did it do that? What will it do next?" [P, CR p.~8, quoting Wiener 1989].
- Mode error: executing an intention suited to one mode while the device is in another (after Norman). Modern automation has many subsystems, each with modes. Status "can change independent of immediate and direct pilot commands" [P].
- Root causes:
  - poor feedback on automation state;
  - "buggy mental models";
  - poor feedback blocks learning, so models stay buggy.
  - Problems occurred "even with pilots who have relatively extensive glass cockpit experience" [P].
- "Clumsy automation" (Wiener): automation that helps in low-workload phases and adds workload in high-workload ones [P].
- **Mapping:**
  - Agent mode (plan / ask / auto-accept / bypass), active targets (branch, worktree, model, budget, sandbox on/off), and any self-initiated mode change must be persistently visible. Don't show them once.
  - Uncommanded transitions are the danger: compaction dropping instructions, a fallback model, auto-retry, a sub-agent spawn, sandbox escalation.

### 6. Lee & See 2004: trust calibration

Human Factors 46(1):50–80 [P, preprint `sources/LeeSee2004.pdf`; page numbers are the preprint's].

- Misuse = over-reliance that violates critical assumptions. Disuse = rejecting capable automation [P, p.2, after Parasuraman & Riley 1997].
- Appropriate trust has three properties:
  - **calibration**: matches true capability;
  - **resolution**: separates contexts where the automation is good from where it is bad;
  - **specificity**: per function and over time [P, §"Appropriate trust"].
- Trust attributes: performance, process, purpose [P].
- Design guidance, verbatim list [P, p.~31]:
  - "Design for appropriate trust not greater trust."
  - Show past performance.
  - Show process/algorithms via comprehensible intermediate results.
  - Simplify.
  - Show purpose/design basis/range.
  - Train on expected reliability.
  - "Carefully evaluate any anthropomorphizing", e.g. a synthetic conversational partner.
- **Mapping:**
  - Show per-task-type success history.
  - Show reasoning and intermediate artefacts.
  - Scope claims to what was verified.
  - Avoid confident human-like tone that inflates trust. This is directly relevant to chatty agents claiming "Done! All tests pass."

### 7. Parasuraman & Manzey 2010: complacency and automation bias

Human Factors 52(3):381–410, doi:10.1177/0018720810376055 [P, `sources/Parasuraman_Manzey_2010.pdf`].

- Complacency shows up under **multiple-task load**, when manual tasks compete for attention. It appears in naive and expert participants and "cannot be overcome with simple practice" [P, abstract].
- Automation bias produces **omission** errors (missing what the aid didn't flag) and **commission** errors (following a wrong aid). It occurs in experts, "cannot be prevented by training or instructions", and affects individuals and teams [P, abstract].
- "The presence of a second crewmember did not affect the strength of automation bias" [P, p.~397, Mosier/Skitka studies]. So two-person review alone is no cure.
- **First-failure effect:** complacency is worst at the automation's first failure in the user's experience; later exposure may improve calibration. Evidence is mixed [P, p.~389].
- Being accountable for *overall performance or accuracy* cut omission and commission errors and increased cross-checking. Accountability for speed did not. The authors note results "are not fully conclusive" [P, pp.396–397, Skitka et al. 2000].
- Aids that show confidence information reduced the damage when they were wrong (McGuirl & Sarter 2006) [P, p.~396].
- Costs are highest with high reliability + high LOA + high task load [P, p.~404].
- **Mapping:**
  - A developer running several agents in parallel while doing other work is the multitask condition. Expect complacency.
  - Reliable agents set up a first-failure trap.
  - Measure reviewers on correctness, not throughput.
  - Have the agent attach confidence and verification status per change.

### 8. Out-of-the-loop and skill degradation: synthesis

Combining Fitts p.10, Bainbridge §1.1–2.3, BEA AF447, and NTSB AAR-14/01:
- Take-over arrives at the worst moment: abnormal state, high workload, cold working memory, degraded skill.
- Prevention is structural: periodic manual operation, realistic failure practice, and automation that stays legible.

### 9. Case evidence

**Air France 447 (A330, 1 June 2009).** BEA Final Report, July 2012 [P, `sources/BEA_AF447_final_en.pdf`, §3.2 pp.199–200; fetched via FAA mirror of BEA's English PDF].
- Pitot icing caused a temporary airspeed inconsistency. That disconnected the autopilot and dropped flight controls to alternate law.
- The failure "completely surprised the pilots". The crew "likely never understood that it was faced with a 'simple' loss of three sources of airspeed information". Failed attempts to understand and crew de-structuring "fed on each other until the total loss of cognitive control".
- The crew "never understood that they were stalling".
- Contributing factors include:
  - "absence of any training, at high altitude, in manual aeroplane handling";
  - "poor management of the startle effect";
  - "lack of a clear display … of the airspeed inconsistencies identified by the computers";
  - transient warnings that "could be considered as spurious";
  - "Flight Director indications that may led the crew to believe that their actions were appropriate, even though they were not" [P].
- BEA on the safety model: it assumes crews can control the flight path and diagnose quickly. When surprise removes that, the model is in "common failure mode" [P, p.199].
- In the analysis, the PF likely tracked the FD crossbar "without having integrated the change of longitudinal engaged mode" [P, §2 FD analysis]. That is a mode-awareness failure.

**Asiana 214 (B777, SFO, 6 July 2013).** NTSB AAR-14/01 [P, `sources/AAR1401.pdf`, §3.2 p.129].
- Probable cause includes "the pilot flying's unintended deactivation of automatic airspeed control" and "inadequate monitoring of airspeed".
- Contributing: "complexities of the autothrottle and autopilot flight director systems … inadequately described … which increased the likelihood of mode error".
- Monitoring failure "resulted from expectancy, increased workload, fatigue, and automation reliance" [P, exec summary].
- A/T went to HOLD, a mode where it doesn't control airspeed [P].
- An Asiana instructor called manual flying a "big scare for everybody" [P, §1.17-ish interviews].

**Uber ATG (Tempe AZ, 18 Mar 2018).** NTSB HAR-19/03 [P, `sources/HAR1903.pdf`, §3.2 p.59].
- Probable cause: operator "visually distracted throughout the trip by her personal cell phone".
- Contributing: Uber's "lack of adequate mechanisms for addressing operators' automation complacency—all a consequence of its inadequate safety culture".
- The ADS detected the pedestrian 5.6 s before impact and recognised an emergency only 1.2 s before [P].
- The Volvo factory ADAS was deactivated in ADS mode [P].
- The operator had run the route 73 times in autonomous mode [P].
- NTSB: "humans are very poor at this task" [P, §2 complacency discussion].
- **Lesson:** responsibility put on a human monitor, without countermeasures, is a paper control.

### 10. Mapping to AI coding agents (inference, [U] as applied claims)

| Problem | Classic root | Do |
|---|---|---|
| Approval fatigue on permission prompts | Vigilance limit; logging without noticing (Bainbridge §1.1.3); complacency under multitask (P&M) | Cut prompt *count* so each one carries signal. Auto-allow reversible, sandboxed, read-only actions. Prompt only for irreversible or external-effect actions. Never fake prompts "to keep them alert" (Bainbridge: false signals erode trust) |
| Rubber-stamp review | Impossible real-time check of a faster system; automation bias in teams too | Check **effects**: tests, type-check, CI, sandbox diff, invariants. Keep diffs small and in steps the reviewer can follow. Agent states what it did *not* verify. Hold reviewers to correctness, not speed |
| Deskilling | Skill decay; "riding on their skills" for one generation | Deliberate manual reps: write the hard parts, debug without the agent, review by re-deriving. Juniors need a manual path to build the skills |
| What the human keeps | Fitts human column (judgment, induction, improvisation) + Bainbridge (the tasks you couldn't automate) | Problem framing, acceptance criteria, architecture and interface decisions, risk calls, novel debugging, the final accept on irreversible actions |
| Mode/state surfacing | Sarter & Woods mode awareness; Asiana HOLD; AF447 FD mode change | Persistent indicator of mode, sandbox, branch/worktree, and autonomy level. Loud notice on any uncommanded change (context compaction, model fallback, permission escalation, sub-agent spawn) |
| Take-over at the worst time | AF447 startle; Bainbridge working storage | On failure, hand over a brief: goal, current state, what was tried, what's broken, what's unknown. Fail loudly and early; never quietly work around |
| Trust calibration | Lee & See | Show the agent's track record per task type. Report confidence and verification evidence. No anthropomorphic over-assurance |

## Top lessons for AI-era work

1. **Check effects, not keystrokes.** Replace per-command approvals with sandbox + tests + diff gates. Prompts are for irreversible or external actions only (Bainbridge §3.2).
2. **Prompt count is a safety budget.** Every routine "approve?" trains the reflex to click yes. Vigilance fails at about 30 minutes (Bainbridge §1.1.3).
3. **A second reviewer doesn't cure automation bias.** Measure reviewers on catching defects, not on throughput (P&M p.~397).
4. **Agents must fail loudly.** No silent workarounds, skipped tests, or "fixed" by weakening assertions. Compensating automation camouflages failure (Bainbridge §2.1).
5. **Mode on screen at all times.** Show permission mode, sandbox, branch, and model persistently. Announce any self-initiated change (Sarter & Woods; Asiana HOLD).
6. **Work at a pace the human can follow.** Small, steps the reviewer can follow beat one giant correct-looking diff (Bainbridge §2.1).
7. **Hand back with a brief.** When escalating, the agent supplies state, attempts, and unknowns. The human arrives with an empty picture (Bainbridge §1.1.2; AF447).
8. **Keep manual reps.** Regularly code and debug without the agent. The best agents need the most-skilled humans (Bainbridge's final irony; Asiana "big scare").
9. **Calibrate, don't maximise, trust.** The agent reports what it verified and what it didn't, with track record. Tone it down (Lee & See guidelines).
10. **Parallel agents plus other work is the danger zone.** Multitask load is where complacency appears. Cap concurrent supervised agents (P&M abstract).
11. **Expect the first-failure surprise.** After a long run of good output, the first bad change is the one most likely to slip through. Schedule spot-audits (P&M first-failure effect).
12. **Human-as-backstop needs countermeasures, or it's paper.** Use audits, accountability, and tooling. "Developer reviews everything" with nothing else is Uber Tempe (NTSB HAR-19/03).

## Sources (saved in `sources/`)

| File | Document | Origin URL |
|---|---|---|
| `Bainbridge_1983_Automatica.pdf` | Bainbridge, Ironies of Automation, Automatica 19(6) 1983 | https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf (mirror of the publisher PDF; Pergamon header verified) |
| `Fitts_1951_ADB815893.pdf` | Fitts (ed.), Human Engineering for an Effective Air-Navigation and Traffic-Control System, NRC 1951 | https://apps.dtic.mil/sti/tr/pdf/ADB815893.pdf |
| `Sarter_Woods_NASA-CR-177617.pdf` | Sarter & Woods, NASA CR-177617 | https://ntrs.nasa.gov/api/citations/19940008774/downloads/19940008774.pdf |
| `LeeSee2004.pdf` | Lee & See, Trust in Automation (preprint, "In press") | https://csel.eng.ohio-state.edu/productions/intel/research/trust/Lee%20%26%20See%20Trust%20Review.pdf |
| `Parasuraman_Manzey_2010.pdf` | Parasuraman & Manzey 2010, Human Factors 52(3) | https://depositonce.tu-berlin.de/bitstreams/cafd2873-814b-4c59-bab1-addd42e249d2/download |
| `BEA_AF447_final_en.pdf` | BEA Final Report AF447, July 2012 (English) | https://www.faa.gov/sites/faa.gov/files/f-cp090601.en_.pdf (BEA's own URLs 404'd this run) |
| `AAR1401.pdf` | NTSB AAR-14/01 Asiana 214 | https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1401.pdf |
| `HAR1903.pdf` | NTSB HAR-19/03 Uber ATG Tempe | https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf |

Not fetched:
- Sheridan & Verplank 1978: https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA057655.xhtml
- Parasuraman, Sheridan & Wickens 2000: IEEE, paywalled.
- Sarter & Woods 1995: https://trid.trb.org/View/426376

## Unverified / caveats

- **Sheridan & Verplank 10-level wording [U]:** written from memory of how PSW 2000 reproduces it. The DTIC PDF was blocked and had no Wayback copy. The original table wording and numbering may differ.
- **PSW 2000 four types [S]:** confirmed only via Lee & See's description. The paper itself wasn't read, including its claims on how to pick levels.
- **Sarter & Woods 1995 journal paper [S]:** not read. Claims are from NASA CR-177617, the related contractor report, whose year wasn't recorded here. Wiener's three questions are quoted second-hand from that CR.
- **Lee & See:** a preprint. Page numbers and wording may differ from the published HF 46(1) version.
- **P&M page numbers ("p.~") are approximate**, inferred from the PDF's running headers.
- **AF447:** the FAA-hosted copy is BEA's English translation. The French version is the reference text. The FD-tracking quote's section/page was not pinned beyond §2 analysis.
- **Asiana:** the "§1.17-ish" location of the instructor quote is approximate.
- **"Bainbridge ~30 min vigilance"** is her summary of Mackworth 1950, not her own data.
- **All AI-coding-agent mappings are inference.** No source here studies LLM agents. Empirical work on approval fatigue and deskilling with coding agents specifically was **not** researched in this run.
- **MABA-MABA:** the acronym itself (men-are-better-at / machines-are-better-at) does not appear in Fitts 1951. It's later shorthand [U on origin].
