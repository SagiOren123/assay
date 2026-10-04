# §20 history recall — synthetic (no real transcript read)

Planted five decisions under `synth/` and imported them into an isolated
`CTX_DATA_ROOT=~/gitClones/bench-corpus/trial-0929/hist-ctx-data`.

**Privacy note:** `ctx setup` still *auto-discovers* `~/.claude/projects` and
indexes it into that data root (search showed real sessions alongside the
synthetic ones). Retrieval grading below filters to
`--provider-key trial-agent --source-id trial-synth` so scores only credit the
planted corpus. The index on disk may still contain real-session metadata —
delete `hist-ctx-data/` at cleanup if you do not want that.

## Retrieval hit rate (paraphrased questions, no Claude)

Naive `rg` = OR of the first four content words of the question over
`synth/claude-style/*.jsonl`. `ctx` = natural-language search.

| id | rg hit | ctx hit |
|---|:---:|:---:|
| h1_codegraph | false | true |
| h2_rtk | false | true |
| h3_model | true | true |
| h4_budget | false | true |
| h5_vault | true | true |

**rg 2/5 · ctx 5/5**

Caveat: n=5 synthetic; paraphrases favour semantic search. Re-run with
`./run.sh`. Full agent Q&A (feed top hits to Claude and grade answers) still
needs the session limit to clear — optional add-on in `overnight.sh`.
