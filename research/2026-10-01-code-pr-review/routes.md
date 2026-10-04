# Named routes + comparison

A **route** is a distinct approach to “review this change,” not a product name. Products below are exemplars.

---

## Routes

### R1 — Dual-axis judgement (Standards ⊕ Spec)

Keep two questions separate so one cannot mask the other. Parallel sub-agents; aggregate side-by-side; **no** cross-axis severity merge.

- **Exemplar:** mattpocock `code-review`
- **Steal:** axis separation, fixed-point pin, smell baseline as fallback standards, silence when no spec
- **Reject:** no depth dial; no CI/PR social surface; weak on security/performance alone

### R2 — Risk-selected persona panel

Orchestrator reads the diff, picks personas that match touched risk, dispatches in parallel, merges with confidence / autofix class. Depth self-sizes (lite → full).

- **Exemplars:** compound `ce-code-review`; Claude `pr-review-toolkit` / ECC `review-pr`
- **Steal:** persona selection by surface, depth gate, report-only vs apply authority split, `mode:agent` JSON
- **Reject:** enormous spine / harness coupling; “quick” defer-to-native short-circuit (opaque)

### R3 — Confidence-filtered multi-scout + post

Many cheap parallel scouts, then a second model scores each finding; only high-confidence issues ship — often as a GitHub comment.

- **Exemplar:** Claude official `code-review` plugin
- **Steal:** explicit false-positive rubric (0–100), skip linter/typechecker issues, brief posted comment
- **Reject:** always-post behavior for our human-primary PR skill; Haiku eligibility dance as mandatory ceremony

### R4 — Harsh single-seat (or dual thermo) auditor

One (or two) severe reviewers with fixed rubrics: bugs/security vs maintainability. Read-only; findings-first synthesize.

- **Exemplars:** OMC `code-reviewer` / `critic`; Cursor **thermos** / thermo-nuclear pair; addyosmani five-axis skill
- **Steal:** severity×confidence split, discovery-before-filter, gap analysis (“what’s missing”), structural remedies
- **Reject:** mega-checklist stuffed into one always-on prompt; praise padding

### R5 — Review-request protocol (orchestrator ≠ reviewer)

Authoring agent never reviews its own work in the same context. Dispatch a fresh reviewer with crafted SHAs + plan; act on Critical/Important; push back on bad feedback.

- **Exemplar:** superpowers `requesting-code-review` + `receiving-code-review`
- **Steal:** separate seat, “declined to judge” list, anti-sycophancy reception
- **Reject:** as the whole product (it’s process around a reviewer, not the reviewer)

### R6 — Cold / warm dual context

Cold = empty context + spec + diff; warm = full conversation fork. Merge; **stop for human approval** before apply.

- **Exemplar:** custom `cold-warm-review`
- **Steal:** bias split; explicit STOP gate
- **Reject:** always requiring two full passes at `low` depth

### R7 — Deterministic + LLM hybrid scanner

Static / graph / rule engines find candidates; optional LLM for precision or AI-mistake classes. Line-precise, CI-gateable, precision-biased. Best exemplar of *constrained* LLM review is OCR (deterministic bundling/positioning before the model).

- **Exemplars:** open-code-review, skylos, fallow `audit`, repowise (zero-LLM PR risk)
- **Steal:** measurement under judgement; fail only on introduced findings; AI-slop defect class; agent-oriented JSON (`next_steps`); silent-on-green bots
- **Reject:** replacing Standards/Spec judgement; score-only governance; treating scanner output as merge verdict alone

### R8 — PR-platform bot commands

Hosted/CLI tools that comment on the PR: `/review`, `/improve`, `/ask`. Single-shot, cheap, social.

- **Exemplar:** pr-agent
- **Steal:** thin command surface mapped to human reviewer habits
- **Reject:** as agent-loop depth (too shallow for `high`)

### R9 — Waste / sufficiency specialist lenses

Not general reviewers. Waste (delete) vs enough-for-goal (minimalist). Invoked when in scope.

- **Exemplars:** sniff-detective, minimalist
- **Steal:** hard non-overlap contracts; read-only report of cuts
- **Reject:** folding them into every low-depth review

### R10 — Reviewability / ship hygiene

Make the PR readable (description, history, entry points, mechanical vs logic). Does not judge correctness.

- **Exemplars:** `make-pr-easy-to-review`, mattpocock `pr` body template, `review-and-ship`
- **Steal:** TL;DR, risk callouts, merge danger / blast radius
- **Reject:** conflating with code-review findings

### R11 — Continuous sensor / index (adjacent)

Ongoing health score or indexed impact — feeds agents, not a one-shot skill.

- **Exemplars:** sentrux, repowise
- **Steal:** optional high-depth *input* (“blast radius from index”)
- **Reject:** requiring install for the skill to work

---

## Matrix

| Route | Process core | Report shape | Tone | Primary audience | Into our specs |
|---|---|---|---|---|---|
| R1 Dual-axis | Parallel Standards + Spec | Side-by-side axes | Separating | Agent | **code-review always-on core** |
| R2 Persona panel | Select → dispatch → merge | Severity + autofix/owner | Pipeline | Agent/human | **depth mid/high lanes** (inspired by ce; thinner) |
| R3 Confidence + post | Scout → score ≥80 → comment | Brief GH comment | Anti-noise | Human on PR | **filter bar**; optional post only on ask |
| R4 Harsh auditor | Rubric pass / dual thermo | Findings-first | Blunt | Agent | **mid** = thermo-bugs; **high** += quality |
| R5 Request protocol | Fresh seat + SHAs | Strengths/Issues/Assessment | Procedural | Agent | **non-goal:** skill *is* the reviewer seat |
| R6 Cold/warm | Dual context merge + STOP | Merged severity list | Dual-bias | Human gate | optional **high** technique; not default |
| R7 Hybrid scanner | Deterministic ± LLM | CI gate / line comments | Precision | CI | **optional input** at high; never sole verdict |
| R8 PR bot | `/review` comment | Platform thread | Social | Human | **pr-review** may draft; post optional |
| R9 Waste/sufficiency | Specialist hunt | Cuts / enough-list | Narrow | Agent | **high** optional dispatch |
| R10 Reviewability | Description/history | Guidance notes | Editorial | Human | **pr-review always-on core** |
| R11 Sensor/index | Continuous score | Health / impact | Numeric | Agent | optional **high** enrichment |

---

What “god” means here

Not “run every route from the corpus.” It means:

1. One **orchestrator** skill per job (`code-review` / `pr-review`).
2. A **full** lane pass each run (Standards∥Spec + Correctness + Maintainability + Security; triggered Waste/Sufficiency) — no depth dial.
3. A **subsume map** so specialists remain specialists beside it, not required.
4. A **report contract** agents can triage and humans can trust.
