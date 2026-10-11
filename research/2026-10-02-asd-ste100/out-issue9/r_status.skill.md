The user asked to stop the trial early. The reasons were the session limit and the kill-all.

Model: the alias `sonnet` maps to `claude-sonnet-5-5`. Do not compare these results with the 09-03 Sonnet 5 numbers.

The harness is isolated under `cfg/`. The trial never modified the real `~/.claude/settings.json`.

The corpora and binaries are in `~/gitClones/bench-corpus/trial-0929/`.

All trial daemons are killed:
- ollama
- qdrant
- grepai
- headroom
- cost-xray mitmdump
- ctx daemon
- overnight waiter

The file `~/.local/share/rtk/history.db` was removed.