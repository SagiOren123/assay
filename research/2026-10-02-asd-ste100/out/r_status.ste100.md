**Status: the trial stopped early.**

The user asked to stop the trial. The reasons were the session limit and the kill-all.

**Model**
- The alias `sonnet` maps to `claude-sonnet-5-5`.
- The 09-03 numbers are for Sonnet 5, a different model. Do not compare them with the numbers from this trial.

**Harness**
- The trial used an isolated harness. It is in the `cfg/` directory.
- The real `~/.claude/settings.json` file was never modified.

**Corpora and binaries**
- They are in `~/gitClones/bench-corpus/trial-0929/`.

**Processes**
- All trial daemons are killed. They are:
  - ollama
  - qdrant
  - grepai
  - headroom
  - cost-xray mitmdump
  - ctx daemon
  - overnight waiter

**Removed file**
- The file `~/.local/share/rtk/history.db` was removed.