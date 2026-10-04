# google-research/envharness

- **What it is**: Research code for the paper "EnvHarness: Awakening Static Worlds for Agent Learning" (arXiv 2608.19880). Wraps a *frozen* benchmark environment (ALFWorld, WebArena, SWE-bench Verified, OfficeQA, SpreadsheetBench) with plug-in Setup / Rule / Link components at the `reset`/`step` interface. An LLM "designer agent" reads policy trajectories, diagnoses weaknesses, writes Python `_Rules` subclasses to reshape the env, and the resulting envs are used to induce skills (embedding-retrieved "bank") or for GRPO RL. Python, litellm, 610 stars, no GitHub description.
- **Adds to / replaces**: nothing. Nothing installable into Claude Code (no skill, plugin, hook, rule, MCP). It is a training/eval pipeline for agents, not a harness a user runs. Closest idea-level neighbour: skill-induction / self-improvement rows in `config/skills/agent-orchestration.yaml`, but those are in-session skills, not benchmark pipelines.
- **Verdict**: skip (reference at most) — academic RL/skill-induction framework; needs benchmark docker envs + API keys; no Claude Code surface. Result worth remembering: skills distilled from targeted, reshaped environments beat skills distilled from the original env (up to +9 pts OOD ALFWorld, -5.4 agent steps on SWE-verified).
- **Proposed changes**:
  - `research/github-repo-scan/already-starred.md` row for envharness: replace description "Environment harness from Google Research" with "Research: LLM reshapes frozen benchmark envs to induce skills / RL (paper code)" and mark reviewed — skip.
  - No config/, custom/, REPOS.md, TOOLS.md change.
- **Trial matchup**: n/a
- **Sources**:
  - https://github.com/google-research/envharness (README via `gh api repos/google-research/envharness/readme`)
  - https://arxiv.org/abs/2608.19880
  - Not cloned (README-level).
