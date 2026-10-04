**Status: trial STOPPED EARLY. It did not run to completion.**

The user ended it because of the session limit and a kill-all. Treat any results as partial.

**Model**
- The trial used the alias `sonnet`, which resolved to `claude-sonnet-5-5`.
- Do NOT compare these results with the 2026-09-03 Sonnet 5 numbers. They come from a different model version.

**Isolation**
- The trial ran in an isolated harness under `cfg/`.
- The real `~/.claude/settings.json` was never modified.

**Locations**
- Corpora and binaries are in `~/gitClones/bench-corpus/trial-0929/`.

**Current state: nothing from the trial is running**
- All trial daemons were killed: ollama, qdrant, grepai, headroom, the cost-xray mitmdump, the ctx daemon, and the overnight waiter.
- `~/.local/share/rtk/history.db` was removed (deleted, not just emptied). Any data it held is gone.
- To continue the trial, you must restart these daemons yourself. Do not assume any are still running.