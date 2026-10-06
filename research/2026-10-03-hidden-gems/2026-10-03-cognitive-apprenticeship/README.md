# Cognitive apprenticeship, worked examples, expertise reversal, deliberate practice: lessons for AI-era work

Status: done — pre-contract run; decisions in `INTEGRATION.md`; redone under the contract in `2026-10-04-hidden-gems-v2/`
Reviewed by: sagi, 2026-10-06

Run date: 2026-10-04. Sources: `sources/` (index: [sources/INDEX.md](sources/INDEX.md)).
Tags: [P] I read the primary source in this run · [S] secondary source, or a primary source quoted inside another paper · [U] unverified or from memory.
Lines marked `→` are my own mapping to AI work. No source makes those claims.

## Question

What do cognitive apprenticeship (modeling, coaching, scaffolding, fading, articulation, reflection, exploration), the worked-example effect, the expertise reversal effect and deliberate practice say about two things?

- **(a) Teaching an LLM agent:** worked examples vs rules; fading scaffolds as models improve; expertise reversal as over-instructing strong models.
- **(b) Keeping humans learning while agents do the work:** deskilling risk; staying in the loop.

## Method

- Pulled primary texts. Collins, Brown & Holum 1991 (American Educator reprint PDF); Collins, Brown & Newman 1987 tech report (ERIC); Kalyuga, Ayres, Chandler & Sweller 2003 (UOW repository); Ericsson, Krampe & Tesch-Römer 1993 (full PDF); Macnamara & Maitra 2019 replication.
- LLM side, from arXiv: many-shot ICL (Agarwal 2024); Medprompt→o1 (Nori 2024); DeepSeek-R1 (2025); CoT that hurts (Liu 2024/25); prompt underspecification (Yang 2025/26). Also Anthropic's current prompting guide.
- Human side: Shen & Tamkin 2026 (RCT on AI and skill formation); Bastani et al. 2025 PNAS (abstract and significance only, behind a paywall).
- Not obtained: Wood, Bruner & Ross 1976 (paywalled; PubMed blocked the fetch); Sweller & Cooper 1985; Renkl & Atkinson 2003. These are cited only through other sources ([S]).

## Verdict

- **(a) The learning-science frame fits prompting closely, but the direction of the effect depends on model strength.**
  - Worked examples beat rules for novices because they remove search [P: Kalyuga 2003].
  - The same guidance becomes redundant and harmful for experts. "Instructional design should be tailored to the level of experience" [P: Kalyuga 2003].
  - LLMs show an analog. Few-shot examples *hinder* reasoning models: o1-preview, 5-shot [P: Nori 2024]; DeepSeek-R1 "consistently degrades" [P: DeepSeek 2025]. Many-shot ICL still helps on hard or novel tasks and can override pretraining priors [P: Agarwal 2024].
  - Emphatic over-instruction ("CRITICAL: You MUST") now causes overtriggering on newer Claude models [P: Anthropic prompting guide].
  - Specifying every requirement "does not consistently help" [P: Yang 2025].
  - → Default for strong agents: short statement of the goal + reasons, plus a few diverse examples only where format or taste can't be described. Fade scaffolds when a model upgrades and re-test with evals.
- **(b) AI help without engagement buys short-term output at the cost of skill.**
  - RCT: AI-assisted developers learning a new library scored 17% lower on a mastery quiz. They were not significantly faster [P: Shen & Tamkin 2026].
  - Field experiment: unrestricted GPT-4 raised practice grades. After access was removed, students did 17% *worse* than controls. A tutor-style prompt (hints, not answers) largely removed the harm [P: Bastani 2025 abstract].
  - Users who asked conceptual questions, or generated code and then made sure they understood it, kept their learning [P: Shen & Tamkin 2026].
  - → Cognitive apprenticeship's articulation, reflection and exploration are the parts AI removes by default. Build them back in on purpose.
- **Deliberate practice** has weaker support than its reputation: the core finding did not replicate, and the effect was "substantial, but considerably smaller" [P: Macnamara & Maitra 2019]. Its *conditions* (targeted weaknesses, immediate feedback, repetition, effort) are still useful as design rules [P: Ericsson 1993].

## Comparison table

| Concept | Source | Core claim | Evidence | → LLM-agent analog | → Human-in-loop analog |
|---|---|---|---|---|---|
| Modeling | Collins+ 1991 [P] | Expert externalizes heuristics/control processes so learner builds conceptual model | Design framework, case studies | Worked example showing *reasoning*, not just output | Agent explains plan/trade-offs; human reads it |
| Coaching | Collins+ 1991 [P] | Observe learner, give hints/feedback tied to specific events | Framework | Eval feedback / review comments in loop | Human reviews agent diffs; agent critiques human diffs |
| Scaffolding + fading | Collins+ 1991 [P]; Wood+ 1976 [S] | Support only what learner can't yet do; needs diagnosis of current level; remove gradually | Framework; Wood+ observational | Skill text, rules, examples sized to model capability; trim per model gen | Start juniors with heavy agent help + explanation; fade to unassisted reps |
| Articulation | Collins+ 1991 [P] | Make learner state knowledge/reasoning | Framework | Ask agent to state assumptions/plan before acting | Human must explain agent's change before merging |
| Reflection | Collins+ 1991 [P] | Compare own process to expert's via "abstracted replay" | Framework | Self-critique vs reference solution | Diff own attempt against agent's (or vice versa) |
| Exploration | Collins+ 1991 [P] | Culmination of fading: learner poses own problems | Framework | Open-ended goals for strong models | Human-owned design/problem framing |
| Worked-example effect | Sweller & Cooper 1985 [S via Kalyuga]; Kalyuga 2003 [P] | Examples beat problem solving for novices (removes means-ends search) | Many controlled experiments | Few-shot helps weaker / non-reasoning models (e.g. Medprompt for GPT-4) [P: Nori 2024] | Novices learn faster from worked agent solutions *if they study them* |
| Expertise reversal | Kalyuga+ 2003 [P] | Guidance helpful to novices becomes redundant, harmful for experts | Replicated across materials (per authors) | Few-shot hurts o1 / R1 [P]; aggressive prompts overtrigger [P: Anthropic] | Experienced devs need less agent explanation, more autonomy |
| Guidance fading | Renkl+ 2002 [S via Kalyuga] | Gradual fade beats abrupt switch | Experiments | Trim skills incrementally, eval each step | Ramp juniors from examples → completion → solo |
| Deliberate practice | Ericsson+ 1993 [P]; Macnamara 2019 [P] | Effortful, feedback-rich practice on weaknesses drives expertise; ~4h/day ceiling | Retrospective; replication weaker | Targeted evals on failure cases | Keep unassisted reps on core skills; agent can't do your practice |

## Body

### 1. Cognitive apprenticeship (Collins, Brown & Holum 1991; Collins, Brown & Newman 1987)

- Core move: **make thinking visible.** "The teacher's thinking must be made visible to the students and the student's thinking must be made visible to the teacher. That is the most important difference" from traditional apprenticeship [P: Collins 1991 p.2].
- Traditional apprenticeship has four aspects: modeling, scaffolding, fading, coaching [P: Collins 1991]. The six teaching methods fall into three groups [P: Collins 1991 p.13]:
  - modeling, coaching, scaffolding = "core", guided practice;
  - articulation, reflection = gain conscious access to one's own strategies;
  - exploration = autonomy, including *problem setting*. Exploration is "the natural culmination of the fading of supports".
- Scaffolding "requisite": "accurate diagnosis of the student's current skill level" plus an intermediate step at the right difficulty [P: Collins 1991 p.13].
- Sequencing: global before local skills; increasing complexity; increasing diversity [P: Collins 1991 framework table].
- Why observe first: a conceptual model of the whole task frees attention for execution, gives a frame for interpreting feedback, and acts as an internal guide during independent practice [P: Collins 1991, citing Lave 1988].
- Sociology: situated learning, community of practice, intrinsic motivation, cooperation. Access to *several* masters shows there are multiple valid ways to do a task [P: Collins 1991].
- Origin: the 1987 BBN/CSR Technical Report No. 403, "Teaching the craft of reading, writing, and mathematics" [P: ED284181 cover]. The often-cited 1989 chapter in Resnick (ed.), *Knowing, Learning, and Instruction*, was not obtained [U].
- → Agent analog of "making thinking visible":
  - a skill should show the *why* and the decision points, not just the steps;
  - asking the agent to state its plan or assumptions is articulation, and makes the agent's thinking visible to the human coach.

### 2. Scaffolding origin (Wood, Bruner & Ross 1976)

- J. Child Psychol. Psychiatry 17(2):89–100. Adult tutors helped children build a block pyramid. This study is the source of the "scaffolding" metaphor [S: search summaries; PubMed 932126 blocked].
- Six tutor functions [S: secondary summaries]: recruitment; reduction in degrees of freedom; direction maintenance; marking critical features; frustration control; demonstration.
- → "Reduction in degrees of freedom" maps to constraining output format or tool choice for weaker agents. With stronger agents the same constraints become overhead (see §4). [U: my mapping]

### 3. Worked-example effect

- "Properly designed worked examples are often a better instructional alternative than conventional problem-solving" (citing Sweller & Cooper 1985, Cooper & Sweller 1987, Paas 1992 and others) [P: Kalyuga 2003 quoting; S for the originals].
- Mechanism: novices use means–ends search, which costs working memory and does not build schemas. Worked examples remove the search and direct attention to problem states and moves [P: Kalyuga 2003].
- Caveat in the source: badly structured examples (e.g. split attention between diagram and text) "can be as demanding" as problem solving [P: Kalyuga 2003].
- Fading: detailed examples suit novices and "should be gradually faded out… and be replaced by problems". A fading procedure beat an abrupt switch (Renkl, Atkinson, Maier & Staley 2002) [S via Kalyuga 2003].
- LLM side:
  - Many-shot ICL (hundreds to thousands of examples) gives "significant performance gains" over few-shot. It can override pretraining biases and performs comparably to fine-tuning. Model-generated rationales ("Reinforced ICL") also work [P: Agarwal 2024].
  - Anthropic's guide calls examples "one of the most reliable ways to steer… format, tone, and structure". Make them relevant, *diverse* ("vary enough that Claude doesn't pick up unintended patterns") and tagged [P: Anthropic guide].
- → Examples work best for *what's hard to state as a rule* (tone, format, judgement calls). Diversity in the examples is a direct analog of Collins's "increasing diversity".

### 4. Expertise reversal effect (Kalyuga, Ayres, Chandler & Sweller 2003)

- "Instructional techniques that are highly effective with inexperienced learners can lose their effectiveness and even have negative consequences when used with more experienced learners" [P: Kalyuga 2003 abstract].
- Mechanism: for experts, instruction overlaps their schemas and so is redundant. Redundant material "is frequently difficult to ignore", and cross-referencing it costs working memory [P: Kalyuga 2003].
- A worked-example advantage that disappeared with experience: problem solving became superior (Kalyuga, Chandler, Tuovinen & Sweller 2001) [S via Kalyuga 2003].
- Conclusion: without tailoring to the learner's level, "the effectiveness of instructional designs is likely to be random" [P: Kalyuga 2003].
- LLM analogs. None of these papers cite the expertise reversal effect, so the parallel is mine:
  - **Few-shot hurts reasoning models.** For o1-preview, "five-shot prompting resulted in a significant decrease in performance"; "few-shot prompting hinders o1's performance, suggesting that in-context learning may no longer be" an effective steering approach [P: Nori 2024]. For DeepSeek-R1, "Few-shot prompting consistently degrades its performance… recommend… zero-shot" [P: DeepSeek 2025].
  - **The same models are more responsive to the prompt, so old emphasis overshoots.** Claude Opus 4.5/4.6 "are also more responsive to the system prompt… may now overtrigger. The fix is to dial back any aggressive language" ("CRITICAL: You MUST…" → "Use this tool when…") [P: Anthropic guide].
  - **Give the reason, not the rule.** "NEVER use ellipses" is less effective than giving the reason (text-to-speech). "Claude is smart enough to generalize from the explanation" [P: Anthropic guide]. → Collins's "conceptual model" beats isolated subskills.
  - **Over-specification has limits.** LLMs guessed unstated requirements 41.1% of the time. Underspecified prompts are 2x as likely to regress across model or prompt changes. "Simply specifying all requirements does not consistently help, as models have limited instruction-following ability and requirements can conflict" [P: Yang 2025].
  - **Deliberation can hurt.** CoT reduced accuracy on tasks where thinking also hurts humans (implicit statistical learning, data with exceptions), by up to 36.3% for o1-preview vs GPT-4o [P: Liu 2024/25]. → More guidance is not monotonically better.
- → Tension with underspecification. Strong models still need *requirements* (what matters, edge cases), just not *procedural hand-holding*. Kalyuga's split is the useful one: redundant guidance hurts; missing information still hurts.

### 5. Deliberate practice (Ericsson, Krampe & Tesch-Römer 1993)

- Defined as "a highly structured activity, the explicit goal of which is to improve performance. Specific tasks are invented to overcome weaknesses, and performance is carefully monitored". It "requires effort and is not inherently enjoyable" [P: Ericsson 1993].
- Conditions for practice to work [P: Ericsson 1993]:
  - task fits prior knowledge;
  - "immediate informative feedback and knowledge of results";
  - repetition of the same or similar tasks.
- Limits: real-world training studies show "essentially no benefit from durations exceeding 4 hr per day and reduced benefits from practice exceeding 2 hr" [P: Ericsson 1993, citing Welford 1968 and Woodworth & Schlosberg 1954].
- The 10-year rule appears as a reviewed observation ("at least around 10 years") [P: Ericsson 1993]. The popular "10,000 hours" figure is not in the passages I read [U].
- Replication: Macnamara & Maitra 2019 (pre-registered, double-blind) "did not replicate the core finding". The effect was "substantial, but considerably smaller", and teacher-designed practice explained no more variance than practice alone [P].
- → For humans: agent-done work is *not* practice. It has no effort on your weaknesses and no feedback on your own output. Practice has to be scheduled on purpose.
- → For agents: the closest analog is eval-driven iteration on failure cases. A skill revised against observed failures resembles "tasks invented to overcome weaknesses" [U: my mapping].

### 6. Humans when agents do the work (deskilling)

- **Shen & Tamkin 2026** (arXiv 2601.20245) [P]:
  - Design: randomized; developers learning the Trio async library, with and without an AI assistant.
  - "AI use impairs conceptual understanding, code reading, and debugging abilities, without delivering significant efficiency gains on average."
  - Main study: quiz −17% ("two grade points", Cohen's d=0.738, p=0.010), with no significant speedup. A pilot did show a speedup (d=1.11).
  - Six interaction patterns were identified. Three of them involve cognitive engagement and preserved learning: Conceptual Inquiry (n=7), Generation-Then-Comprehension (n=2), Hybrid Code-Explanation (n=3).
  - Full delegation (AI Delegation, n=4) gave some productivity at the cost of learning the library.
  - Caveats: n=52, a single library, short-term quiz.
- **Bastani et al. 2025, PNAS 122(26)** [P: abstract/significance only]:
  - Design: ~1,000 high-school math students.
  - GPT Base improved practice grades +48%; GPT Tutor +127%.
  - After access was removed, the GPT Base group scored 17% below no-access controls. Students used GPT-4 "as a 'crutch'".
  - Teacher-designed hints instead of answers "largely mitigated" the harm.
  - The authors note they measure short-term learning only.
- Mapping to cognitive apprenticeship [U: my mapping]:
  - Conceptual Inquiry = learner-driven articulation.
  - Generation-Then-Comprehension = reflection on an expert model.
  - GPT Tutor = scaffolding with fading (the hint gives only what's missing).
  - Delegation removes all of these.
- Bainbridge-style monitoring failure and skill atrophy are covered in the sibling note → [2026-10-03-automation-human-factors](../2026-10-03-automation-human-factors/README.md). That note's verdict: monitoring reliable automation "fails in predictable ways"; skills atrophy when unused.
- Tacit knowledge transfer (Collins's "strategic knowledge… usually tacit" [P]) → [2026-10-03-knowledge-management](../2026-10-03-knowledge-management/README.md).
- Task-first, short, error-aware instruction (minimalism) → [2026-10-03-pre-web-technical-writing](../2026-10-03-pre-web-technical-writing/README.md). Same direction as expertise reversal: cut what the reader can already do.

## Top lessons for AI-era work

1. **Skills: write for the model you have now.** Strip procedural hand-holding a strong model already does well. Keep the requirements and the *reasons* [P: Kalyuga 2003; Anthropic guide; Yang 2025].
2. **Skills: explain why, not just MUST.** A reason generalizes; capitalized imperatives overtrigger on newer models [P: Anthropic guide].
3. **Skills: fade on model upgrade, with evals.** At each model generation, remove scaffold sections one at a time and re-run evals. Gradual beats an abrupt cut [S: Renkl 2002 via Kalyuga].
4. **Few-shot: use examples for taste, format and edge cases, not for reasoning.** Avoid few-shot for reasoning models (o1/R1 degrade) [P: Nori 2024; DeepSeek 2025]. Use many-shot when the task is novel or fights priors [P: Agarwal 2024].
5. **Few-shot: make examples diverse and show the reasoning, not just the answer.** Diversity stops the model copying incidental patterns. That is Collins's "increasing diversity" and "modeling" [P: Anthropic guide; Collins 1991].
6. **Few-shot: badly built examples cost more than they help.** Split attention (example far from where it is used, inconsistent with the rules) [P: Kalyuga 2003]. → Keep examples next to the rule they illustrate, and consistent with it.
7. **Onboarding: juniors ask the agent "why", not "do it".** Conceptual-inquiry and generate-then-comprehend users kept their learning; delegators didn't [P: Shen & Tamkin 2026].
8. **Onboarding: tutor mode for learners.** Configure agents to hint, not answer, while someone is learning a codebase or domain [P: Bastani 2025 abstract].
9. **Onboarding: articulation gate.** A human explains an agent's change (what it does, why it's safe) before approving it. This is coaching plus articulation [P: Collins 1991 methods; U: effect not tested].
10. **Onboarding: scheduled unassisted reps.** Deliberate practice needs your own effortful attempts plus feedback. Debugging is the skill that suffers most [P: Shen & Tamkin; Ericsson 1993].
11. **Onboarding: model before delegate.** New people watch an expert (or the agent) solve end-to-end, then get global-before-local tasks of increasing complexity [P: Collins 1991 sequencing].

## Unverified / caveats

- **Analogy risk.** Expertise reversal is a human working-memory theory. LLM "expertise reversal" is my analogy. The o1/R1/Claude findings are consistent with it but have different mechanisms (likely RL training on zero-shot formats) [U].
- **Wood, Bruner & Ross 1976:** not read; the six functions come from secondary summaries [S].
- **Sweller & Cooper 1985, Renkl & Atkinson 2003, Renkl et al. 2002:** not read; cited through Kalyuga 2003 or a search summary [S].
- **Collins, Brown & Newman 1989 chapter (Resnick ed.):** not obtained. The 1987 tech report (ED284181) was saved but only its cover and abstract were checked; the substance comes from the 1991 article [U for chapter-specific claims].
- **Bastani 2025:** only the abstract, significance and some footnotes were readable (paywall). Effect sizes are from the abstract.
- **Shen & Tamkin 2026:** small n (52; pattern subgroups n=2–7); a single library; an immediate quiz, not long-term retention.
- **Nori 2024 / DeepSeek 2025:** specific models (o1-preview, R1) and benchmarks. Whether few-shot harms current frontier models in general has not been checked [U].
- **Anthropic guide:** vendor guidance, not a controlled study, and specific to Claude 4.5+/later.
- **Ericsson 1993:** retrospective self-report design; the core finding did not replicate (Macnamara 2019). Treat the conditions as heuristics, not proven causes.
- **All `→` lines** are my synthesis, not claims made by any source.
