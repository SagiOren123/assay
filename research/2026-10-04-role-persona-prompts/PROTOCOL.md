# Protocol: role and persona prompts, and imitating a stronger model

Written: 2026-10-04T21:21:57+03:00

Run by: grok-4.7 (Cursor session), via the research skill at `/home/sagi/.claude/skills/research/SKILL.md` (sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878). Question verbatim below, from `research/TASKS.md`.
Contract: v0.1. Type: literature (local config inventory included; not an A/B trial). Part C does not apply.

## Question (verbatim from the task)

Role and persona prompts: do they help, and can a weaker model imitate a stronger one? From the user's note, 2026-10-04: "Research on role prompts points the same way. Zheng et al. (2023/24), 'When \"A Helpful Assistant\" Is Not Really Helpful', found persona system prompts don't reliably improve accuracy." [U until a run reads the paper.] Questions:
- **Persona prompts:** read Zheng et al. as the primary source, plus other papers and discussions on role/persona prompting (for and against). When does a role ("You are a senior engineer…") change accuracy, and when is it noise?
- **Imitating a stronger model:** does giving a weaker model the persona, work process or chain-of-thought of a stronger one (e.g. Opus's plan or reasoning handed to Sonnet or a Cursor model) make it perform like the stronger one? Look at the literature on distillation via prompts, CoT transfer and plan-then-execute setups.
- **Fit with the config:** which skills, rules and subagent prompts in dotclaude use personas (`rg -i 'you are'` over `config/`), and should they? Feeds the advisor/executor part of "Opus vs Sonnet" (P3) and the delegation brief in `config/rules/delegation.md`.
Related: `2026-10-04-scaffold-fading-py-rules` (most single sections of guidance didn't change the output on Opus).

Source task: `research/TASKS.md`, P3 item "[research] Role and persona prompts: do they help, and can a weaker model imitate a stronger one?".

## Constraints

- Write only inside this run folder, plus the task's checkbox and `research/RUNS.md` via `bin/run-index` when the run is done. Recommendations proposed, not installed. No git commit. No model calls, no A/B.
- Judge the config only from files actually found. Do not invent personas.

## Planned sources

Primary, fetched with `bin/fetch-url -o <run>/sources/`. arXiv ids below are planned from memory until the PDF title page confirms them; a wrong id is a deviation, logged, not silently swapped.

Persona / role prompting (for and against):
1. Zheng, Pei & Jurgens, "When \"A Helpful Assistant\" Is Not Really Helpful" — planned https://arxiv.org/pdf/2311.10054 (named in the task; mandatory).
2. A paper that reports role-play or expert-persona *helps* accuracy: planned Kong et al., "Better Zero-Shot Reasoning with Role-Play Prompting", https://arxiv.org/pdf/2308.07702 ; and/or Xu et al., "ExpertPrompting", https://arxiv.org/pdf/2305.14688.
3. Salewski et al., "In-Context Impersonation Reveals Large Language Models' Strengths and Biases", planned https://arxiv.org/pdf/2305.14930.
4. A null, negative, or "persona effect is small / task-dependent" paper besides Zheng: planned Hu & Collier, "Quantifying the Persona Effect in LLM Simulations", https://arxiv.org/pdf/2402.10811 ; Deshpande et al. on persona-assigned toxicity, https://arxiv.org/pdf/2304.05335, only if it measures a behavior change rather than accuracy.
5. One survey or systematic review that locates role prompting among other techniques, read for its citations and its own empirical claims only: planned Schulhoff et al., "The Prompt Report", https://arxiv.org/pdf/2406.06608. Use it to find primaries; do not treat its summary as [P] for another paper's result.

Imitating a stronger model (keep the three mechanisms separate: prompt-only handoff, in-context CoT exemplars, weight distillation):
6. Gudibande et al., "The False Promise of Imitating Proprietary LLMs", planned https://arxiv.org/pdf/2305.15717.
7. Wei et al., "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", planned https://arxiv.org/pdf/2201.11903 (scale: who benefits from CoT).
8. One training-time distillation paper: planned Hsieh et al., "Distilling Step-by-Step", https://arxiv.org/pdf/2305.02301, or Magister et al., "Teaching Small Language Models to Reason", https://arxiv.org/pdf/2212.08410, or Mitra et al., "Orca 2", https://arxiv.org/pdf/2311.11045. One is enough if it states what transferred and what did not; fetch a second only to cover a gap.
9. Burns et al., "Weak-to-Strong Generalization", planned https://arxiv.org/pdf/2312.09390 (the opposite direction: weak supervisor, strong student). Include only to mark the boundary; it is not the user's setup.
10. Plan-then-execute: Wang et al., "Plan-and-Solve Prompting", planned https://arxiv.org/pdf/2305.04091. Same-model planning unless the paper also tests a plan written by a different model.
11. Gap search (after the known set): a paper that gives a *weaker* model a plan or reasoning trace *written by a stronger model* at inference time, with no weight update, and measures whether the gap closes. If none is found, the verdict says the user's advisor/executor setup is untested, and names the nearest studied setups.

Local, read-only, hashed in the fetch log (not copied):
- `~/gitClones/dotclaude/config/` — `rg -i 'you are'` plus close variants (`act as`, `your role`, `persona`) over rules, skills, and any `agents/` prompts. Read `config/rules/delegation.md` in full.
- Sibling run `research/2026-10-04-scaffold-fading-py-rules/README.md` for the related finding, cited as that run's verdict [S], not re-derived.

## Search plan

- Fetch the planned PDFs first (direct arXiv). On block or wrong document: `bin/fetch-url` fallbacks, then a web search for an alternative copy. Log every query verbatim with the tool.
- Then search, and fetch only what the known set does not answer:
  - `Zheng "When a Helpful Assistant" persona system prompt accuracy`
  - `role-play prompting expert persona improves accuracy LLM ablation 2024`
  - `weaker model execute plan written by stronger model chain-of-thought transfer`
  - `"false promise of imitating" proprietary LLMs`
- Stop when both questions have a for-source and an against-source, or when a planned search returns no closer primary.

## Judging method (fixed before results)

Persona. A role prompt "helps" only if a study shows an accuracy gain on a task with a checkable answer, against a no-persona or neutral control, and the gain is consistent across more than one model or more than one task family. It is "noise" if effects flip sign across models, sit inside the study's own variance, or are smaller than ordinary prompt-format changes reported in the same literature. Split three kinds of prompt and do not average them: (a) generic assistant ("you are a helpful assistant"), (b) domain expert ("you are a senior engineer"), (c) demographic or character persona. Style match and "staying in character" are not accuracy.

Imitation. "Performs like the stronger model" means closing most of the accuracy gap on the same tasks, not matching tone or winning a preference vote. Judge three mechanisms separately:
1. Prompt-only handoff: the weaker model is given the stronger model's persona, process, plan, or reasoning trace in its context. No weight update. This is the user's advisor/executor setup.
2. In-context CoT: few-shot reasoning exemplars, still no weight update. The exemplar author (human vs stronger model) is recorded.
3. Distillation: the weaker model's weights are trained on the stronger model's traces.
A positive result in (3) is not evidence for (1). If no paper tests (1), say so; do not promote (2) or (3) into a yes.

Config. List each persona hit with path and the line. Inference, labelled as such: keep a persona line only when the literature says that kind of persona changes the outcome that file is trying to get; otherwise it is a candidate to cut. Do not edit the files. The delegation brief is judged on whether a persona helps the handoff, separate from whether the brief's other content (intent, readback) does.

Confidence follows the contract: number and quality of [P] sources, and what is missing. Applying a finding to this config is inference.

## Inclusion / exclusion

- Include: the Zheng paper; empirical papers with a control that measure task accuracy or capability under a role/persona or under a stronger-model trace; one survey used as a map; local config files as primary for what they say.
- Exclude: role-play benchmarks that score only character fidelity; jailbreak papers, except one sentence if a persona changes refusal rather than accuracy; vendor blogs as [P]; any trial run in this session.
- A claim about a paper is [P] only from the saved copy (page or section). A sibling-run verdict is [S]. An arXiv id or author list not yet checked against the PDF is [U] until it is.
