**Status: the run stopped early**

The user asked to stop the run early. The reasons were the session limit and the kill-all.

**Model**
- The model alias is `sonnet`. It resolves to `claude-sonnet-5-5`.
- Do not compare these results with the Sonnet 5 numbers from 09-03.

**Harness**
- The harness is isolated. It is under `cfg/`.
- The real `~/.claude/settings.json` was never modified.

**Files**
- The corpora and binaries are in `~/gitClones/bench-corpus/trial-0929/`.

**Cleanup**
- All trial daemons are killed:
  - ollama
  - qdrant
  - grepai
  - headroom
  - cost-xray mitmdump
  - ctx daemon
  - overnight waiter
- The file `~/.local/share/rtk/history.db` is removed.