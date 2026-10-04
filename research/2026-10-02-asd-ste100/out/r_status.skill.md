The trial stopped early at the request of the user. Cause: the session limit and a kill-all.

- The `sonnet` alias resolves to `claude-sonnet-5-5`.
- Do not compare these results with the 09-03 Sonnet 5 numbers.
- The harness is isolated and is under `cfg/`.
- No process modified the real `~/.claude/settings.json`.
- The corpora and binaries are in `~/gitClones/bench-corpus/trial-0929/`.
- All trial daemons are killed: ollama, qdrant, grepai, headroom, cost-xray mitmdump, ctx daemon, and overnight waiter.
- The file `~/.local/share/rtk/history.db` is removed.