The trial was stopped early at the user's request, because of the session limit and a kill-all.

- **Model:** the alias `sonnet` resolves to `claude-sonnet-5-5`. Do not compare these results with the 09-03 Sonnet 5 numbers.
- **Harness:** it is isolated under `cfg/`. The real `~/.claude/settings.json` was never modified.
- **Corpora and binaries:** they are in `~/gitClones/bench-corpus/trial-0929/`.
- **Daemons:** all trial daemons have been killed. They were ollama, qdrant, grepai, headroom, the cost-xray mitmdump, the ctx daemon, and the overnight waiter.
- **Removed file:** `~/.local/share/rtk/history.db` has been removed.