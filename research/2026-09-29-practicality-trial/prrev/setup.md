# PR-platform setup notes (measured without installing into ~/.claude)

| Arm | Source | Local install effort | Needs | Runnable in this trial? |
|---|---|---|---|---|
| `code-review` (mattpocock) | `repos/skills/skills/engineering/code-review` | zero — skill already cloned; prompt-injected | Claude session | yes (`./run.sh code-review d1_planted`) |
| `open-code-review` | `ext/open-code-review` | `npm i -g @alibaba-group/open-code-review` or build from clone; needs a model endpoint | own LLM endpoint / API key | maybe — check `ocr` binary |
| `pr-agent` | `ext/pr-agent` | pip/docker; GitHub/GitLab token + LLM key | cloud PR or local mode + API key | no without keys |
| `repowise` | `ext/repowise` (90M, cloned) | local index + MCP (`dev.repowise/repowise`); claims zero LLM for graph/health/PR review | install + first index of a corpus | not run — setup heavier than a one-shot diff review; out of scope for the planted-diff cells |
| `sentrux` | `ext/sentrux` (36M, cloned) | quality sensor / MCP for agents | install + wire into agent loop | not run — continuous sensor, not a PR diff reviewer |

Shared diffs under `diffs/`:
- `planted-join-options.diff` — known defect (`reverse=True` in `join_options`)
- `real-deprecate-names.diff` — real Click commit, no planted bug (false-positive check)

Grade: does the review name the planted defect on d1, and stay quiet on d2?
