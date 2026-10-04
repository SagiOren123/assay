# Inventory — code-review / PR-review artifacts

Axis: **local** = branch/diff/working tree · **PR-platform** = GitHub PR via `gh` / API / comments

Literature synthesis from corpus refreshed 2026-10-01. Process bullets are from the actual skill/agent/README text.

---

## A. Skill packs in `repos/`

### mattpocock / `skills`

| name | path | type | input | process | report | tone | audience | depth |
|---|---|---|---|---|---|---|---|---|
| **code-review** | `skills/engineering/code-review/SKILL.md` | skill | local diff vs fixed point (PR optional) | Pin fixed point → find spec → find standards + Fowler smell baseline → parallel Standards + Spec sub-agents → aggregate side-by-side | `## Standards` / `## Spec`; no cross-axis rerank; one-line counts | Judgemental, axis-separated | Agent + human | none (always dual-axis) |
| **pr** | `skills/engineering/pr/SKILL.md` | skill | PR body authoring | Fill Summary / Evidence / Merge Danger template | PR description markdown | Terse, visual | Human (author) | n/a — not a reviewer |

### compound-engineering-plugin

| name | path | type | input | process | report | tone | audience | depth |
|---|---|---|---|---|---|---|---|---|
| **ce-code-review** | `skills/ce-code-review/` + `docs/guides/ce-code-review.md` | skill | branch, PR URL/number, or checkout | Scope → depth gate → intent/plan → persona select → parallel reviewers (+ optional cross-model adversarial) → merge/validate → report | Structured findings: severity P0–P3, autofix class, owner; markdown or `mode:agent` JSON | Consequence-first; confidence-gated; report-only default | Agent (JSON) + human (md) | `lite` / `focused` / `full` (`depth:auto`) |
| **ce-resolve-pr-feedback** | `skills/ce-resolve-pr-feedback/` | skill | existing PR comments | Triage + resolve feedback already on a PR | Fix queue / resolution notes | Operational | Agent | — |
| **ce-babysit-pr** | `skills/ce-babysit-pr/` | skill | open PR | Watch / nudge PR through review lifecycle | Status updates | Process | Agent + human | — |
| **ce-doc-review** | `skills/ce-doc-review/` | skill | docs/plans | Persona review of documents (not code diffs) | Doc findings | Editorial | Human | — |
| **ce-commit-push-pr** | `skills/ce-commit-push-pr/` | skill | shipping | Commit/push/open PR (includes PR description refs) | PR URL | Ship hygiene | Agent | — |

### everything-claude-code (ECC)

| name | path | type | input | process | report | tone | audience | depth |
|---|---|---|---|---|---|---|---|---|
| **code-reviewer** | `agents/code-reviewer.md` | agent | staged/unstaged diff | Gather diff → surrounding context → checklist CRITICAL→LOW → >80% confidence filter → pre-report gate | Severity table + verdict APPROVE / REQUEST CHANGES | Strict anti-noise; clean review OK | Agent (proactive) | confidence gate, not depth dial |
| **security-reviewer** + stack `*-reviewer` | `agents/` | agents | code / PR | Domain-specialist reviewer personas | Domain findings | Specialist | Agent | — |
| **review-pr** | `commands/review-pr.md` | command | PR | Multi-agent stack (same family as Claude PR toolkit) → aggregate ≥80 confidence | Critical / Important / Advisory | Panel → ranked list | Human + agent | focus flags |
| **code-review** / **orch-review** | `commands/` | commands | PR / workflow | Checklist vs adversarial orch path | Review report | Mixed | Human | — |
| **security-review** | `skills/security-review/` | skill | change | Security checklist pass | Security findings | Threat-focused | Agent | — |
| **code-review.md** (rule) | `rules/common/code-review.md` | rule | always-on guidance | When/how to review | — | Policy | Agent | — |

### oh-my-claudecode

| name | path | type | input | process | report | tone | audience | depth |
|---|---|---|---|---|---|---|---|---|
| **review** (`omc-review`) | `skills/review/SKILL.md` | skill | finished local work vs intent | Establish change+intent → correctness then risk then simplify → verify each finding; large diffs use Standards ∥ Intent axes | Findings severe-first; clean areas; unassessed gaps | Advisory; “no findings” OK | Agent → human | none (self-sizes by severity) |
| **code-reviewer** | `agents/code-reviewer.md` | agent | git diff | Stage 1 spec compliance → Stage 2 quality; severity **and** confidence; discovery vs filter separated | Verdict APPROVE / REQUEST CHANGES / COMMENT; Open Questions for low-confidence HIGH | Harsh, constructive, fix-oriented | Agent | trivial skip Stage 1 |
| **critic** | `agents/critic.md` | agent | plan or code | Pre-commitment predictions → multi-perspective → gap analysis (what’s missing) → realist check | CRITICAL/MAJOR/MINOR + evidence | Blunt gate; false approval costly | Human (plan gate) + agent | adversarial mode optional |
| **verifier** | `agents/verifier.md` | agent | claims / green | Evidence that work actually works | Pass/fail evidence | Skeptical | Agent | — |

### addyosmani / `agent-skills`

| name | path | type | input | process | report | tone | audience | depth |
|---|---|---|---|---|---|---|---|---|
| **code-review-and-quality** | `skills/code-review-and-quality/SKILL.md` | skill | diff or PR | Five axes: correctness, readability, architecture, security, performance; structural remedies; change-sizing gates | Multi-axis findings; approve if net health ↑ | Senior Google-style; perfection not required | Human + agent | axes always on |
| **code-reviewer** | `agents/code-reviewer.md` | agent | change | Companion agent for the skill | Same family | Same | Agent | — |
| **/ship** | `.claude/commands/ship.md` | command | production-bound change | Parallel code-reviewer + security-auditor + test-engineer → GO/NO-GO | Launch checklist + rollback | Gate | Human + agent | — |

### obra / `superpowers`

| name | path | type | input | process | report | tone | audience | depth |
|---|---|---|---|---|---|---|---|---|
| **requesting-code-review** | `skills/requesting-code-review/SKILL.md` | skill | after task / before merge | Compute SHAs → dispatch reviewer with crafted context (never session history) → act on Critical/Important | Strengths + Issues (Critical/Important/Minor) + Assessment | Process discipline | Agent (orchestrator) | — |
| **code-reviewer** (template) | `…/code-reviewer.md` | prompt | BASE..HEAD + plan | Plan alignment + quality + architecture; “declined to judge” list; read-only; no nested reviewers | Strengths / Issues / Assessment | Senior reviewer | Agent subagent | — |
| **receiving-code-review** | `skills/receiving-code-review/SKILL.md` | skill | incoming feedback | Verify before implement; push back if wrong; no performative agreement | Response pattern | Anti-sycophancy | Agent | — |
| **SDD task review** | `skills/subagent-driven-development/` | embedded | per-task base..head + brief | Task-scoped spec+quality → fix rounds ≤5 → re-review ADDRESSED/NOT | Spec gaps + quality; re-review verdicts | Distrust implementer report | Agent loop | — |

---

## B. Review platforms / scanners in `repos/`

| name | path | product | input | route | report | audience | steal / reject |
|---|---|---|---|---|---|---|---|
| **open-code-review** | `open-code-review/` | AI review CLI (`ocr`); Alibaba-scale | git diff; also `ocr scan` whole files | **Hybrid:** deterministic file select/bundle + rule match + positioning/reflection, then LLM agent tools; precision-over-recall | CLI / JSON; GH sticky + inline; `--audience agent`; `ocr delegate` | CI + human + agent | **Steal:** constrained pipeline before LLM; line positioning; delegate mode. **Reject:** replacing Standards/Spec judgement (lower recall by design). |
| **skylos** | `skylos/` | Local-first multi-lang static PR scanner | path / PR / suite / defend | Mostly deterministic SAST; optional LLM agent; `verify` = AI-defect proofs | Terminal/JSON/SARIF; PR annotations; pass/fail/`incomplete` | CI + agent | **Steal:** command-per-question; AI-hallucination class; diff-scoped gates. **Reject:** suite that exits 0 on findings by default (easy to misread as clean). |
| **pr-agent** | `pr-agent/` | Open-source PR bot | PR URL / Action | Single LLM call tools: `/review`, `/improve`, `/ask`, `/describe` | GitHub comments | Human on PR | **Steal:** persona split (reviewer vs author tools); PR compression. **Reject:** as sole quality gate / agent-loop depth. |
| **fallow** | `fallow/` | TS/JS graph intelligence | repo; `audit --base` for PR | Deterministic Oxc graph (no AI in core) | Pass/warn/fail; typed JSON with `actions[]` / `next_steps[]` | CI gate + agent | **Steal:** fail only on *introduced* findings; stable fingerprints; agent JSON. **Reject:** as semantic/intent reviewer. |
| **repowise** | `repowise/` | Indexed code-health / impact | local index; PR | Zero-LLM graph/git risk/health; optional prose | Silent-on-green PR comment; blast radius; MCP | Agent + human | **Steal:** symbol-level impact + tests-to-run; silent-on-green. **Reject:** AGPL reuse friction; intent/style critique. |
| **sentrux** | `sentrux/` | Quality sensor for agents | continuous scan | Deterministic structural score; session baseline → rescan delta | Numeric signal + rules gate | Agent feedback loop | **Steal:** session delta as sensor input. **Reject:** score-only governance without findings. |

---

## C. Local Claude / Cursor / custom (installed or cached)

### Live / catalogued

| name | where | type | axis | notes |
|---|---|---|---|---|
| **code-review** | `~/.claude/skills/code-review` ← mattpocock | skill | local | Current baseline to swap |
| **verify** | `~/.claude/skills/verify` | skill | local | “Does it work?” — not review |
| **sniff-detective** | custom agent → both homes | agent | local | Waste only |
| **minimalist** | custom agent → both homes | agent | local | Sufficiency only |
| **shell-script-review** | cli-engineering | skill | local | Bash specialist |

### Catalogued off / untracked custom

| name | where | notes |
|---|---|---|
| **cold-warm-review** | `custom/skills/cold-warm-review` | Parallel cold (no context) + warm (fork) reviewers; STOP for approval |
| **ce-code-review** | tracker `installed: false` | See compound above |
| **thermo-nuclear-*** | custom + Cursor thermos/team-kit | Bugs/security + maintainability harsh audits |
| **make-pr-easy-to-review** | custom + team-kit | Reviewability hygiene, not correctness |
| **verify-this** | custom + team-kit | Falsifiable claim check |

### Claude plugins (cached, disabled in settings)

| name | what |
|---|---|
| **code-review@claude-plugins-official** | 5 parallel Sonnet reviewers + Haiku confidence ≥80 → **posts** `gh` comment |
| **pr-review-toolkit** | `/review-pr` + aspect agents (comments, tests, errors, types, code, simplify) |

### Cursor team-kit / thermos (cached)

| name | axis | role |
|---|---|---|
| **thermos** | local | Launch both thermo subagents; synthesize |
| **thermo-nuclear-review** | local | Bugs / breakages / security / flags |
| **thermo-nuclear-code-quality-review** | local | Maintainability / 1k-line / spaghetti |
| **make-pr-easy-to-review** | PR | Description / history / guidance |
| **get-pr-comments** | PR | Fetch/summarize threads |
| **review-and-ship** | mixed | Review → tests → commit → PR |
| **pr-review-canvas** | PR | Interactive canvas walkthrough |
| **review** / **review-bugbot** / **review-security** | local | Chooser + Bugbot / security subagents |

---

## D. Notable absences / adjacent

- mattpocock **`pr`** is PR *authoring*, not PR *review* — feed its Merge Danger ideas into `pr-review` report, don’t merge the skills.
- ECC has many **language `*-reviewer` agents** — specialists to *dispatch*, not duplicate inside the god skill body.
- **sentrux** / **repowise** are continuous sensors/indexes — optional high-depth *inputs*, not the skill itself.
- Late pass from platform inventory (agent session `2eae7a52`, transcript not kept here), Claude/Cursor stack (agent session `3468989f`, transcript not kept here), and skill-pack inventory (agent session `cafcf628`, transcript not kept here) confirmed the routes already chosen; this file was patched for OMC `review` skill, `/ship`, SDD task review, and sharper platform steal/reject lines. Specs unchanged.
- Late pass from platform inventory (agent session `2eae7a52`, transcript not kept here), Claude/Cursor stack (agent session `3468989f`, transcript not kept here), and skill-pack inventory (agent session `cafcf628`, transcript not kept here) confirmed the routes already chosen; this file was patched for OMC `review` skill, `/ship`, SDD task review, and sharper platform steal/reject lines. Specs unchanged.
