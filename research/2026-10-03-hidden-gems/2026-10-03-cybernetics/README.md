# Cybernetics as theory for agent systems

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

**Question.** Does classic cybernetics (Wiener 1948; Ashby 1956 requisite variety; Conant & Ashby 1970 good regulator; Ashby homeostat/ultrastability; Beer VSM + Cybersyn; second-order cybernetics) give usable design rules for supervising and organizing multi-agent AI systems? Specifically: variety matching, variety attenuation/amplification, recursion ↔ orchestrator/subagent nesting, what an agent's "model of the system" must contain.

**Method.** Read primaries, saved to `sources/`:
- Ashby, *An Introduction to Cybernetics* (1956), Principia Cybernetica PDF `http://pespmc1.vub.ac.be/books/IntroCyb.pdf` → `sources/IntroCyb.pdf` (156 pp; text extract `IntroCyb.txt`). Cited by Ashby's own section numbers (S.x/y).
- Conant & Ashby, "Every Good Regulator of a System Must Be a Model of That System", *Int. J. Systems Sci.* 1970, 1(2):89–97, `http://pespmc1.vub.ac.be/books/Conant_Ashby.pdf` → `sources/Conant_Ashby.pdf`.
- Beer, "Cybernetics of National Development Evolved from Work in Chile", Zaheer lecture, 5 Dec 1974 — Beer's own first-person account of Cybersyn. archive.org item `CyberneticsOfNationalDevelopment-StaffordBeer` → `sources/beer-cybernetics-national-development_djvu.txt` (OCR text; minor OCR typos).
- Not obtained: Wiener 1948 full text (archive.org `cybernetics00wien` exists but text file not downloadable — lending-restricted); *Brain of the Firm*, *Heart of Enterprise*, *Design for a Brain*, von Foerster. Claims from those are [U] unless Ashby/Beer texts above confirm.

Tags: [P] primary-verified in saved source · [S] secondary · [U] from memory, unverified.

**Verdict.** Yes, as *constraints and design heuristics*, not as algorithms. Three results transfer almost directly: (1) Requisite Variety — a supervisor cannot regulate more outcome variety than it has response variety/channel capacity; when it is short, the only levers are more regulator variety, less disturbance variety (find constraints), or accepting imperfect regulation [P]. (2) Good Regulator — the *simplest* optimal regulator is a mapping of the system it regulates; an orchestrator without a model of its subagents' behaviour is either suboptimal or needlessly complex [P]. (3) Beer's recursion + algedonic escalation — same model at every level, local autonomy, raw data up, alarms handled locally, escalate only when a local recovery clock expires [P]. Error-controlled (pure feedback) regulation can never be perfect [P] → supervision needs anticipation (model) plus feedback. Weak spots: theorems are about idealized discrete sets/entropy; "variety" of an LLM task is not measurable in practice; Cybersyn never ran the economy and lasted < 2 years [P].

## Comparison

| Idea | Source | Core claim | Agent-system mapping | Tag |
|---|---|---|---|---|
| Cybernetics = control + communication | Wiener 1948, as quoted by Ashby S.1/1 | "science of control and communication, in the animal and the machine" | supervision is an information-flow problem first | [P] (via Ashby quote) |
| Feedback / error-controlled regulator | Ashby S.12/4–12/5 | closed loop E→R; "cannot be perfect" | review-after-the-fact (tests, critic agent) lets errors through by construction | [P] |
| Law of Requisite Variety | Ashby S.11/5–11/7 | V_O ≥ V_D − V_R; "only variety can destroy variety"; regulator capacity ≤ its channel capacity | supervisor's response repertoire + bandwidth bounds what it can keep in-spec | [P] |
| Constraint discovery | Ashby S.13/5 | finding constraints in D can turn "regulation impossible" into "possible"; if R fixed, "the only way" | schemas, typed outputs, narrow task specs = shrink disturbance variety | [P] |
| Good Regulator Theorem | Conant & Ashby 1970 | simplest optimal regulator ⇔ mapping h: S→R; non-model optimal regulators are "unnecessarily complex" | orchestrator must carry a model of subagents/environment | [P] |
| Amplifying regulation | Ashby ch. 14 (S.14/1, 14/7) | regulation/intelligence can be amplified by selection | humans supply small selection; agents supply bulk variety | [P] existence; details [U] |
| Homeostat / ultrastability | Ashby S.5/14, 12/15; *Design for a Brain* | keep essential variables in bounds; step-function parameter change when they leave | "if outcome metric breaches bound, change strategy, not just retry" | [P] homeostat/essential vars; ultrastability detail [U] |
| VSM recursion + autonomy | Beer 1974 lecture | same model at every recursion level; autonomy = subtract minimum horizontal variety needed for cohesion | orchestrator ⊃ subagents, each a full viable unit | [P] |
| Algedonic signal | Beer 1974 lecture | alarm goes up a level only if local recovery clock expires | escalation timer per subagent task | [P] |
| VSM Systems 1–5 | Beer, *Brain of the Firm* 1972 | ops / coordination / control+audit / intelligence / policy | worker / scheduler / verifier / scout / goal-holder roles | [U] |
| Second-order cybernetics | von Foerster ~1974 | observer is part of the system observed | supervisor's own model/prompt shapes what it sees | [U] |

## Body

### Wiener: control as communication
- Ashby opens by citing Wiener's definition: cybernetics is "the science of control and communication, in the animal and the machine" — "the art of steermanship" [P, Ashby S.1/1]. Beer repeats the same definition [P, Beer 1974].
- Wiener's own feedback arguments (anti-aircraft predictor, purpose tremor/oscillation from over-correction, 1943 Rosenblueth–Wiener–Bigelow teleology paper) — not read; from memory [U].
- Ashby warns "feedback" alone is "inadequate" for complex systems where many circuits interact; only whole-system behaviour matters [P, S.4/11].

### Ashby: Requisite Variety
- Variety = number of distinguishable states (Beer: "possible number of states of a system") [P, Beer 1974].
- Statement: outcome variety V_O ≥ V_D − V_R; "only variety in R can force down the variety due to D; variety can destroy variety" [P, S.11/6].
- Info-theoretic form: "R's capacity as a regulator cannot exceed R's capacity as a channel of communication"; homologous to Shannon's Theorem 10 (noise correction limited by correction-channel capacity) [P, S.11/7–11/8].
- Insufficient channel → "the regulation is necessarily imperfect" (sensory/motor restriction) [P, S.12/2].
- Very large systems: if regulator capacity is fixed, discovering constraints in the disturbances is "the would-be regulator's only hope" [P, S.13/5].
- Mapping: a human or orchestrator reviewing N parallel agents has fixed bandwidth (tokens, attention, minutes). Either (a) raise V_R — more checkers, tools, rollback; (b) lower V_D — tight specs, schemas, small diffs, deterministic tooling; or (c) accept imperfect regulation explicitly. Adding agents raises V_D faster than V_R unless each brings its own regulation. [inference]

### Attenuation and amplification
- Ashby: regulation "blocks the flow of variety" from disturbances to essential variables [P, S.10/6]. Attenuation = filters that block irrelevant variety before it reaches the regulator.
- Amplification: ch. 14 "Amplifying regulation", S.14/7 "Amplifying intelligence" — small selection by designer drives large regulatory variety [P titles/existence; argument detail not re-read → U].
- Beer's Cyberstride = concrete attenuator: per-variable Bayesian test (Harrison & Stevens) classifying each new datum as chance / transient / slope change / step change; only the last two notify the enterprise; tuning so it "would not overreact" was "the greatest" practical difficulty; goal: "filtration system that will not overload the cortex, and yet will make the cortex aware of everything it should know" [P, Beer 1974].
- Mapping: subagent summaries are attenuators. Good ones are *change detectors on agreed critical variables*, not prose digests. Tuning false-alarm rate is the hard part (alert fatigue ↔ Cyberstride overreaction). [inference]

### Conant & Ashby: Good Regulator
- Theorem: "The simplest optimal regulator R of a reguland S produces events R which are related to the events S by a mapping h: S → R"; optimal = minimizes outcome entropy H(Z) [P, Conant & Ashby 1970, §theorem].
- Caveat in paper itself: optimal non-model regulators can exist but are "unnecessarily complex" [P].
- Corollary claimed: the brain must learn by forming models of its environment [P, abstract].
- What the model must contain (from the formalism): a mapping from each system state/event the regulator can distinguish to the right regulatory action — i.e. states of the reguland that matter to the goal set, and the response for each. Not a full simulation; a homomorphism suffices (paper uses Hartmanis & Stearns homomorphism) [P]. Mapping: orchestrator's model = which subagent states exist (working, stuck, wrong, done, unsafe), how to observe each, and the response to each. If the orchestrator cannot distinguish "subagent wrong" from "subagent done", it cannot regulate that distinction. [inference]

### Homeostasis and ultrastability
- Ashby frames survival as keeping "essential variables" within limits; regulator's function is to "block the transmission of variety from disturbance to essential variable" [P, S.10/3–10/6].
- Homeostat described [P, S.5/14, S.12/15]; ultrastable systems have parameters behaving as "step-functions" [P, S.12/23].
- From memory: *Design for a Brain* (1952) ultrastability = second, slower loop that randomly re-parameterizes the first loop when essential variables leave bounds, until stability returns [U].
- Mapping: two loops per agent — inner loop (retry/fix) and outer loop triggered by essential-variable breach (budget, test-pass rate, drift) that changes strategy/prompt/agent, not just retries. [inference]

### Beer: VSM recursion, autonomy, Cybersyn
- Autonomy, defined: a system regulates itself "by subtracting at all times as little horizontal variety as is necessary to maintain the cohesion of the total system" [P, Beer 1974]. Centralization vs decentralization is not a scale; intervention is selective and changes over time [P].
- Recursion: "We can apply exactly the same model at every level of recursion" (enterprise → industry → branch → economy); models "nest inside each other", linked by autonomy "guaranteed for each level of recursion by the one above" [P].
- Cybernet: telex network; within four months every enterprise could send critical variables to Santiago daily [P]. Coverage ~75% of nationalised industry by the coup [P].
- Information flow: enterprise-level reports "not available to anyone else. In this lay the devolution of power"; only raw data move up to quantify higher-level models; each level has its own critical variables [P].
- Algedonic channel: each critical variable gets a weight and a recovery-time clock agreed with workers' management; on a negative signal the clock starts; if no recovery before expiry, "an algedonic cry of pain would automatically pass up to the next higher level of recursion" — plant → industry → branch → President's committee [P].
- Workers could add any variable "they liked" without declaring it [P].
- Ops room: built and working, but "a prototype, and the economy of Chile was never actually commanded from there" [P].
- From memory: VSM's five systems (S1 operations, S2 anti-oscillation coordination, S3 internal control + S3* audit, S4 outside-and-future intelligence, S5 identity/policy) per *Brain of the Firm* 1972 / *Heart of Enterprise* 1979 [U]. Cybersyn ran 1971–73, ended by 11 Sep 1973 coup; used during Oct 1972 truckers' strike [U]; Medina, *Cybernetic Revolutionaries* (2011) is the standard history [S, not read].
- Mapping: orchestrator→subagent nesting = recursion, only if each subagent is a whole viable unit (does, coordinates, checks itself) rather than a bare function. Escalation should be clock-based, not every-error.

### Second-order cybernetics
- From memory: von Foerster's "cybernetics of observing systems"; Maturana/Varela autopoiesis; Pask conversation theory — observer included in the system [U]. Mapping: an LLM supervisor's rubric/prompt determines which variety it can perceive; supervisors need their own audit (who checks the checker). [inference]

## Top lessons for AI-era work

1. Budget supervision with Requisite Variety: N agents × output variety must not exceed reviewer bandwidth; if it does, cut agents or narrow specs before adding reviewers.
2. Shrink disturbance variety first: schemas, typed tool outputs, small diffs, fixed task templates are the cheapest variety reduction (Ashby S.13/5).
3. Orchestrator must hold an explicit model of subagent states (working/stuck/wrong/done/unsafe) and an action per state — else it cannot regulate them (Good Regulator).
4. Feedback-only review cannot be perfect; pair post-hoc checks with pre-declared expectations (acceptance criteria) the supervisor compares against.
5. Summaries = attenuators: report deviations on pre-agreed critical variables, not narrative; tune false-alarm rate deliberately (Cyberstride lesson).
6. Escalate by clock: each subagent task gets a weighted recovery time; escalate only if not recovered by expiry (algedonic channel).
7. Keep raw detail local; send up only what the next level's model consumes — preserves subagent autonomy and supervisor bandwidth.
8. Same role template at every nesting level (do / coordinate / check / scan / decide) so recursion stays legible.
9. Autonomy rule: supervisor removes the least subagent variety that keeps the whole coherent; constraints selective and revisable.
10. Two-loop agents: inner retry loop + outer strategy-change loop triggered by essential-variable breach (budget, tests, drift).
11. Let workers add their own monitored variables (Beer) — subagents may declare extra health checks the orchestrator watches.
12. Supervisor is inside the system: audit the reviewer's rubric/prompt, since it fixes what variety it can see.

## Related notes

- `../2026-10-03-classic-multi-agent/` — blackboard / contract-net coordination.
- `../2026-10-03-automation-human-factors/` — operator bandwidth, alert fatigue, out-of-loop problems.
- `../2026-10-03-proven-legacy-standards/` — ICS span of control (empirical cousin of requisite variety).

## Unverified / caveats

- [U] Wiener 1948 content beyond the definition quoted by Ashby/Beer (feedback examples, anti-aircraft work, 1943 teleology paper). Full text not downloadable from archive.org (lending item).
- [U] VSM five-system breakdown and *Brain of the Firm* (1972) specifics; Beer's 1974 lecture confirms recursion, autonomy, algedonics, Cyberstride, ops room only.
- [U] Cybersyn dates (1971–73), coup ending, truckers' strike use. Lecture confirms "less than two years" and prototype status.
- [U] Ultrastability mechanism as described in *Design for a Brain*; IntroCyb only confirms homeostat, essential variables, step-function parameters.
- [U] Second-order cybernetics attributions (von Foerster, Maturana/Varela, Pask).
- [U] Detailed argument of Ashby ch. 14 on amplifying intelligence (located, not re-read).
- Theorems are formal: discrete state sets, entropy over distributions, deterministic mappings. Conant & Ashby's "model" = homomorphism under stated assumptions; later critics argue the result is weaker than its title [U — not checked]. Mappings to LLM agents above are [inference], not results.
- "Variety" for open-ended LLM tasks is not measurable in practice; use as ordinal reasoning, not arithmetic.
- Beer's lecture is self-report by the project lead, 1974; no independent performance evidence read.
- Section numbers for Ashby (S.x/y) from extracted text; page numbers not cross-checked.
