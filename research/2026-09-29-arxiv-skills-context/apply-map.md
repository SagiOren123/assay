# Apply map (recommendations only — not applied)

Surfaces in this workspace that the kept papers support changing. No catalog YAML, skill, or hook edits were made in this research pass.

## Catalog / skill index

| Recommendation | Backing | Notes |
|---|---|---|
| Keep progressive disclosure (short always-on `description`, body on demand) | 2609.35692, 2609.32339 | Eager loading collapses retrieval as N grows; tokens explode. |
| Treat `installed: false` as activation abstinence *and* index removal | 2609.26863, 2609.35568 | Retrieval ≠ activation; unused tips should not stay always-on. |
| Put when-not-to-use guidance in skill bodies | 2609.26863 | LOAD/ABSTAIN is a separate decision after retrieval. |
| Don’t grow the catalog to fix long-horizon failure alone | 2609.34649 | Evolve context policy / hooks, not only add skills. |
| Re-test before promoting evolved/LLM-authored skills to installed | 2609.34135, context-decay SkillAxe | Transfer/deployment check required. |

## `custom/skills/writing-amazing-skills/` (+ CRAFT)

| Recommendation | Backing |
|---|---|
| Capability checklist when revising a skill (not only last transcript) | 2609.34397 SkillFocus |
| Explicit assumption checkpoints (fewer hidden assumptions) | 2609.34886 |
| Spec/evidence before irreversible commit (already stance; strengthen examples) | 2609.29921 SpecHarness |
| Post-run retrospection before writing new rules | 2609.35741, writing-amazing-skills “rules from transcripts” |

## Always-on rules (e.g. `information-report`)

| Recommendation | Backing |
|---|---|
| After tool failure: structured evidence contract (what failed / observed / unknown) | 2609.35732 FTA (22.8%→0.8% false-success) |
| Prefer commission-style requirements; re-assert mid-session | context-decay + 2609.31980 goal persistence |
| Semantic validity of tool calls, not only schema | 2609.35088 |

## Hooks / harness / context

| Recommendation | Backing |
|---|---|
| Reversible tool-output compression (stash + restore), not lossy-only | 2609.26121 DTOC |
| Continuous context policy / re-injection (already partly native) | 2609.34649, 2609.35540, context-decay |
| Failed attempts → durable certificates/restrictions | 2609.34069 CDES |
| Invest in scaffold (tools/verifiers/skills) over re-sample loops | 2609.34924 |
| Provenance-unit memory if adding session memory | 2609.25913 |

## Agents / orchestration / parallel coding

| Recommendation | Backing |
|---|---|
| Parallel sessions need coordination cockpit/checklist | 2609.33113 ParallelPilot (+63% throughput) |
| Same-family best-of-k won’t raise capability ceiling | 2609.34924 |
| Role-scope high-blast tools (don’t flat-inject everything) | 2609.28693 Skilder |
| Runtime metrics for multi-agent health | 2609.34701 |

## Do not apply here (training / infra / domain)

| Item | Why |
|---|---|
| ROFT / ARISE / EvoIn weight training | Requires fine-tuning; catalog is harness-side |
| ActKV serving kernels | Infra, not catalog |
| OSFoundry SysSpec for Linux | Valuable pattern, not a default install |
| Enterprise MCP Skilder product | Pattern yes; full platform no |
| Domain science case-study skills as always-on | Keep as optional/custom only |

## Suggested next implementation order

1. Draft evidence-contract language for failure reporting (FTA) against `information-report`.
2. Add “when not to load” + capability-checklist notes to `writing-amazing-skills` / CRAFT.
3. Document progressive-disclosure + retrieval-vs-activation in catalog skill docs (pointers only; don’t restate sync semantics elsewhere).
4. Prototype reversible tool-output stash only if long sessions show context pain (DTOC).

## Added from batch deep-read follow-up

| Recommendation | Backing |
|---|---|
| Contract checks at handoffs (warn before hard intervene); expect false alarms | 2609.34017 Maat |
| Retrieved memory ≠ admissible memory; invalidate + obligation coverage | 2609.33517 TRACE, 2609.33260 CORTEX |
| Don’t replay residual tool approvals across rebinding contexts | 2609.33910 |
| Kernel/external kill switch for rogue agent loops (prompt policy insufficient) | 2609.29808 Hard Stop |
| Tool JSON schema shape biases success wildly — test schema variants | 2609.34971 |
| Behavior-specific assertions for skill/harness QA (not only aggregate scores) | 2609.32092 |
| Multi-agent synthesis needs provenance gate against fabricated consensus | 2609.31422 |
| Structured analytical state with validity-gated repair | 2609.34134 StateGuard |

## Added from batch 01 follow-up

| Recommendation | Backing |
|---|---|
| Durable experiment ledger on disk/git; only condensed metrics re-enter context | 2609.07204 AAE |
| Precompute hard invariants and load as a skill (token cut, same solve) | 2609.28724 CPF |
| Treat decoding/tool constraints as contracts with differential validation | 2609.35425 |
| LLM drafts short contracts; human certifies; deterministic code does the rest | 2609.31687 |
