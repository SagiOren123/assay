# Role and persona prompts (2026-10-04)

Status: done
Reviewed by: sagi, 2026-10-06
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: grok-4.7 (Cursor session), via the research skill at `~/.claude/skills/research/SKILL.md` (sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878)
Contract: v0.1
Type: literature

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md). Short form: do role and persona prompts ("You are a senior engineer…") change accuracy, and can a weaker model be made to perform like a stronger one by being given that model's persona, process, plan, or chain of thought? Then: which dotclaude skills, rules, and subagent prompts actually use a persona, and should they?

The user's note, quoted in the task, said Zheng et al. (2023/24) found persona system prompts don't reliably improve accuracy. That sentence was [U] until this run. It matches v3 of the paper and contradicts v1. See Evidence.

## Verdict

**A role line does not reliably raise accuracy. Giving a weaker model a stronger model's persona, plan, or reasoning trace does not make it perform like the stronger model.** Confidence: **medium**.

| Question | Answer | Confidence | Basis |
|---|---|---|---|
| Does "You are a senior engineer" raise accuracy? | No, not as a standing system persona. On factual questions the effect is about zero, and on some models it is negative. An in-domain role helps by a fraction of a point | medium-high | Zheng v3, 162 roles, no-persona control [P] |
| When does a "role" prompt change the answer? | When it is really a reasoning prompt (an immersive dialogue that makes the model work step by step), or when it specifies style. A mismatched role can lower accuracy. A one-line role is a small move | medium | Kong [P]; Deshpande for style [P]; ExpertPrompting is a preference score [P] |
| Can a weaker model imitate a stronger one at prompt time? | Partway, and then it stops. A stronger model's plan lifts a weaker executor and leaves most of the gap. Continuing the stronger model's chain of thought works better inside one model family and still finishes below the author of the chain. A harness of code and checks, written by the stronger model, can move the score a lot because the reasoning leaves the weaker model | medium | COPE [P]; Reasoning Relay [P]; Qian et al. harnesses [P] |
| Does training close that gap? | On the trained task, sometimes. A small model trained on a large model's rationales can beat the large model there. Fine-tuning on the large model's ordinary answers copies the style, and benchmark accuracy stays near the base model | medium | Hsieh [P]; Gudibande [P]. This is weights, not a prompt |
| The config | `delegation.md` has no persona. Two files assign a role, each bundled with real constraints. Keep the constraints. Do not add a persona to make an executor act like the advisor | medium | local files [P]; the table above |

Why medium overall: the persona result is a large controlled study, and the same authors' earlier draft said the opposite, so the version matters. The handoff result is three papers that agree the weaker model does not become the stronger one, on math, code, and theory-of-mind tasks, not on this repo's work. Assumption, named: "perform like" means accuracy on a checkable task, not a match of tone.

What would change it: the open Opus-vs-Sonnet trial, if a pasted plan closed most of the gap on real tasks, or if a one-line role moved those tasks. This run did not call a model.

## Method

PROTOCOL.md written 2026-10-04T21:21:57+03:00, before any fetch. Sixteen arXiv PDFs via `bin/fetch-url`, two web searches, `bin/totext` for grepping. Log: [`fetch-log.md`](fetch-log.md). Copies: [`sources/INDEX.md`](sources/INDEX.md).

Judged as the protocol fixed in advance. Three persona kinds kept apart: generic assistant, domain expert, demographic or character. Three imitation mechanisms kept apart: a prompt-time handoff, few-shot chain-of-thought, and weight distillation. A win in the third is not evidence for the first.

**Selection.** Kept every fetched paper; each one is cited above. Dropped, after the search and without fetching: an ICLR 2026 paper on latent guidance, because it trains both models, and a blog restating Zheng. Magister et al. and Orca 2 were in the protocol as optional distillation papers and were not fetched; Hsieh covers that mechanism. The local inventory is the `rg` in the fetch log, plus the files hashed there.

## Evidence

### Personas

**The paper named in the task, current version.** Zheng, Pei, Logeswaran, Lee, and Jurgens, arXiv:2311.10054v3 (9 Oct 2024), put 162 personas (interpersonal roles and occupations) into the system prompt and scored 2,410 MMLU questions on nine instruction-tuned models from four families, against a control with no persona [P: `2311.10054.pdf` p. 1, 4]. Adding a persona "does not improve model performance" against that control [P: p. 1]. Most personas have no statistically significant effect; Qwen2.5-7B and Qwen2.5-72B are insensitive to all 162; on Llama-3-70B more personas are negative [P: p. 5]. An in-domain role (a software engineer on a computer-science item) has coefficient 0.004, p < 0.01: detectable, and "relatively small" [P: p. 6–7]. The single best persona for each question, chosen with the answer in hand, does better, and every automatic way of picking that persona lands near picking at random [P: p. 9]. The conclusion: a persona "does not necessarily improve" accuracy and "might actually hurt" [P: p. 9]. They did not run closed models, and the only benchmark is MMLU [P: p. 9, limitations].

**The same paper, first version, says the opposite.** v1 (16 Nov 2023), three authors, title "Is 'A Helpful Assistant' the Best Role for Large Language Models?", reports that adding interpersonal roles "consistently improves" performance, on three models and 2,457 questions [P: `2311.10054v1.pdf` p. 1]. The user's note matches v3. A citation that only says "Zheng et al. 2023" can mean v1. The Prompt Report does that: role prompting "in some cases may improve accuracy on benchmarks (Zheng et al., 2023d)" [P: `2406.06608.pdf` p. 12]. That sentence describes v1, not v3.

**The positive reasoning paper is a different intervention.** Kong et al. build a two-round dialogue in which the model agrees to be, for example, a math teacher, and then answers. Against plain zero-shot, ChatGPT goes from 53.5% to 63.8% on AQuA and from 23.8% to 84.2% on Last Letter [P: `2308.07702.pdf` p. 1, 6]. Against an explicit "let's think step by step", the role-play wins on 9 of 12 datasets and loses some, including GSM8K (78.2% vs 79.6% for the step-by-step prompt, both above the 76.0% zero-shot) [P: p. 6–7]. They describe the method as an implicit chain-of-thought trigger [P: p. 7]. The bare line "From now on, you are a math teacher" scores 57.1 on AQuA, a few points over the 53.5 zero-shot, and the immersive two-round prompt is what reaches 63.8 [P: p. 7, Table 4]. A role with no advantage on the task falls below the zero-shot baseline [P: p. 8]. So the user's one-line "senior engineer" is the small condition, and a wrong role is a loss.

**Expert text and impersonation move other things.** ExpertPrompting writes a long expert biography and then asks for the answer. A GPT-4 judge prefers those answers 48.5% to 23% for the plain answer [P: `2305.14688.pdf` p. 5]. The "96% of ChatGPT" figure is a LLaMA fine-tuned on those answers, scored by preference on Vicuna80 [P: p. 1]. That is a preference score on a trained model. Gudibande et al. show why that kind of score misleads: imitation models get high human ratings while benchmark accuracy does not rise [P: `2305.15717.pdf` p. 1, 6]. Salewski et al. find that impersonating a domain expert beats impersonating a non-expert on their reasoning task, and that impersonating a gender or a race changes visual descriptions in biased ways [P: `2305.14930.pdf` p. 1]. Their comparison is expert against non-expert. The dashed line in the figures is a random baseline [P: `2305.14930.pdf` p. 7], and this run did not find an empty-prompt control in the abstract or the result sections read. Hu and Collier, on subjective annotation rather than facts, find persona variables explain under 10% of the variance, and that persona prompting "cannot reliably simulate different perspectives" on the datasets where that share is low [P: `2402.10811.pdf` p. 1, 8]. Deshpande et al. set ChatGPT's system parameter to "Speak exactly like P" and measure toxicity up to six times the default [P: `2304.05335.pdf` p. 2]. A persona is a real lever for style and for harm. It is a weak lever for knowing the answer.

### Imitating a stronger model

The user's setup is mechanism 1 in the protocol: at inference, hand a weaker model the stronger model's persona, plan, or reasoning. No weight update.

**A plan from a stronger model helps, and leaves most of the gap.** COPE (TMLR, August 2026) has one model write a short plan and another carry it out [P: `2506.11578.pdf` p. 1, 4]. Llama-3.2-3B-Instruct scores 42.8% with no plan and 53.0% with plans from GPT-4o-mini. Llama-3.2-1B goes from 25.2% to 36.4% with plans from the 3B. GPT-4o-mini alone scores 73.8%, and plans from the smaller models pull it down, to 70.6% and 69.6%. The 1B model's own plan scores 23.2%, below its no-plan baseline [P: p. 4]. The headline that matches GPT-4o (MATH-500 75.8% vs 75.2%, at about 45% lower API cost) is the full cascade, which still calls the large model when confidence is low [P: p. 2]. Parity there is the strong model remaining in the loop.

**A reasoning trace transfers inside a family, and not across one.** Reasoning Relay truncates a chain of thought and asks another model to finish it. Gemma-3-1B continuing Gemma-3-4B rises from 41.76% at a 25% prefix to 55.26% at 75%, still under the 4B model's own 68.06%. LLaMA-3.1-70B continued by Gemma-3-1B falls to 36.16% against the 70B's own 60.80% [P: `2512.20647.pdf` p. 7–8]. The abstract's claim is the same shape: a same-family handoff often holds, and cross-family continuation is unreliable [P: p. 1].

**A harness can move the score because the work moves out of the weaker model.** Qian et al. have a stronger model write an inference scaffold (routing, prompts, deterministic solvers, checks, format) for a frozen weaker model, on four Theory-of-Mind benchmarks. The best scaffold takes GPT-5.4-mini from 0.49 to 0.91 [P: `2608.12307.pdf` p. 1–2]. They attribute the gain to "offloading unstable model reasoning into deterministic code, benchmark-specific routing, and strict answer-format enforcement", and they say the best BigToM scaffolds turn that benchmark into compiled rules [P: p. 1–2]. On the other benchmarks in the suite they describe the gain as a real reduction of the reasoning load [P: p. 2]. This is the stronger model building tools around the weaker one. It is the closest paper to "hand over the work process", and the process that works is code and checks.

**Same-model planning, and the scale limit on chain-of-thought.** Plan-and-Solve asks the same model to plan, then solve, and that beats appending "Let's think step by step" across their datasets [P: `2305.04091.pdf` p. 2]. Wei et al. find chain-of-thought prompting "does not positively impact performance for small models" and starts to help around 100 billion parameters; below that, the chains are fluent and illogical and the score falls below ordinary prompting [P: `2201.11903.pdf` p. 4]. A trace is useful to a model that can already follow it. COPE's 1B result is the same fact at the other end: its own plan made it worse [P: `2506.11578.pdf` p. 4].

**Training is a different result, and it splits.** Distilling step-by-step trains a 770M T5 on a large model's rationales, and that small model outperforms few-shot 540B PaLM on a benchmark [P: `2305.02301.pdf` p. 1]. Gudibande et al. train on ChatGPT's answers and call broad imitation "a false promise": the outputs sound like ChatGPT, crowdworkers rate them highly, and accuracy on benchmarks that were not the imitation data does not rise over the base model [P: `2305.15717.pdf` p. 1, 6]. Imitation aimed at one task does improve on that task [P: p. 7]. Weak-to-strong generalization is the reverse direction, also by finetuning: a strong model trained on a weak model's labels recovers more than 20% of the gap in the setting where the student has orders of magnitude more compute than the smallest supervisor [P: `2312.09390.pdf` p. 7]. It is recorded so it is not mistaken for the user's setup.

### The config

`rg -i 'you are'` over `~/gitClones/dotclaude/config` at 21:22:28, plus `act as`, `your role`, and `persona`. Role assignments found:

| File | What the line is |
|---|---|
| `config/rules/delegation.md` | No persona. The brief is the goal, scope, output format, budget, when to stop, a readback, a `Result:` line, and a re-check before relaying [P: the file] |
| `config/skills/if-i-could-start-over/SKILL.md` 107–111 | "You are Skeptic — a greenfield reviewer with no loyalty to the current codebase." The next lines are read-only and "rebuilding from scratch" [P: the file] |
| `config/skills/decision-review/SKILL.md` 16 | "Write as a senior engineer who will maintain the result." The same paragraph says to judge the decision, be direct, and skip praise and hedges [P: the file] |
| `config/rules/engineering-discipline.md` 48 | "Would a senior engineer say this is overcomplicated?" A question the agent asks itself [P: the file] |
| `config/agents/minimalist.md`, `sniff-detective.md` | Heading "You are not the others", then a table of what that agent does and does not do [P: the files] |

The other `you are` hits are ordinary English ("the rule you are departing from", "when you are working"). No file says "you are a senior engineer" as a capability claim. `delegation.md` is already a constraint brief.

## Lessons (inference)

Each one applies the [P] results above. Nothing here is installed.

1. Do not add "You are a senior X" to a skill or a subagent prompt in order to raise accuracy. Zheng v3 is the study of that sentence, and the effect is ~0. Kong's one-line role is a few points; the large Kong gains are an immersive reasoning dialogue, which is a chain-of-thought prompt wearing a role.
2. Leave `delegation.md` as a constraint brief. Do not put the advisor's persona into the executor's prompt. COPE says a plan from the stronger model is worth passing, and that it will not turn the executor into the advisor. A plan from the weaker model can make the stronger one worse, so the direction of the handoff matters.
3. The Skeptic prompt and the decision-review voice line can stay. The part the literature supports is the constraint next to the name: read-only, no loyalty to the current structure, judge the decision, no hedges. The names "Skeptic" and "senior engineer" are the part Zheng finds inert for accuracy. Optional, if a later edit touches those files: delete the name and keep the constraint. Not proposed as a change on its own.
4. For the open Opus-vs-Sonnet item, the literature says what to measure and what not to expect. A pasted plan is a real arm. A persona arm is a weak one. Matching the stronger model in COPE required still calling it when the executor was unsure, which is a cascade, and the cost has to include those calls. Qian et al. say the large gains came from code, routing, and format checks written by the stronger model. That is closer to handing over a checker than to handing over a voice.

## Unverified / caveats

- No trial on the user's tasks, models, or repo. The papers use MMLU, math, code contests, theory-of-mind, and preference judges.
- Zheng v3 did not include closed models [P: p. 9]. Kong's main table is one ChatGPT-era model.
- Salewski's expert-versus-non-expert result is real [P: p. 1]. This run did not establish a no-persona control in that paper. Do not read it as "a persona beats no persona."
- The Prompt Report's sentence about Zheng is about the 2023 version [P: `2406.06608.pdf` p. 12]. Citing the survey as if it confirmed v3 would be wrong.
- COPE's parity with GPT-4o is the cascade, which still uses the large model [P: p. 2]. The plan-only numbers are the 42.8 → 53.0 line [P: p. 4].
- The harness paper's 0.49 → 0.91 is four Theory-of-Mind benchmarks, and on one of them the scaffold compiles the task into rules [P: `2608.12307.pdf` p. 1–2]. It is not a coding-agent result.
- Hsieh's small-model win is after training, on the benchmark they distilled [P: p. 1]. It does not say a prompt containing those rationales would do the same.
- Web searches were logged when recorded, not at the call second. See Deviations.
- No QA statement. The author does not write one (contract A4).

## Reproduce

1. Read `PROTOCOL.md`. The question and the judging rules are fixed there.
2. Re-fetch the sixteen URLs in `sources/INDEX.md` with `bin/fetch-url`. The saved PDFs are gitignored. Compare title, version date, and the page cites in this README. `bin/totext` on each PDF if you want to grep.
3. Re-run `rg -n -i 'you are'` and `rg -n -i -e 'act as' -e 'your role' -e 'persona'` in `~/gitClones/dotclaude/config`. The role assignments should still be the Skeptic prompt, the decision-review voice line, and the two "You are not the others" headings, with `delegation.md` containing none. Hashes in `fetch-log.md` will have moved if those files changed.
4. Same result means: the verdict table still says a role line does not reliably raise accuracy, and a prompt-time handoff does not make the weaker model perform like the stronger one. Wording can differ (ACM: differences should not change the main claims). A new paper with a no-persona control and a large, consistent accuracy gain from a one-line expert role, or a prompt-only handoff that closes most of the gap on coding work, is a different result. Record it as an amendment.

Model and effort: grok-4.7, Cursor, this session. No model calls inside the run. Skill file as hashed in the header.

## Deviations

- 2026-10-04. The research skill says to spawn a background agent. This session did the reading and the writing. The protocol, the log, and the sources are in this folder either way.
- 2026-10-04. The two WebSearch calls were stamped at 21:26:44, when the log line was written, after they had returned. They were issued after fetch row 12 (21:22:57). Queries are verbatim in `fetch-log.md`.
- 2026-10-04, 21:23:54. Rows 1–12 were renamed from a bare arXiv id to `*.pdf` so `bin/totext` would read them. Bytes unchanged.
- 2026-10-04. Fetched beyond the protocol's first URL list, as the gap search allowed: Zheng v1 (because v3 and the survey disagree), COPE, Reasoning Relay, and the harness paper. Magister, Orca 2, and the ICLR latent-guidance paper were not fetched. Reason in Method.

## Amendments

None.

## Relation to earlier runs

New coverage. The sibling trial `2026-10-04-scaffold-fading-py-rules` found that the whole `py-rules` skill changes Opus's code and that almost no single section does on its own [S: that run's README, Verdict]. This run is about a role line and a cross-model handoff, which that trial did not test. The two agree that an extra instruction on a strong model is often inert, and they part where a stronger model's plan or harness is given to a weaker model: that is a real, partial effect, measured by other people on other tasks. The open task this feeds is `research/TASKS.md`, "Opus vs Sonnet on your own work."
