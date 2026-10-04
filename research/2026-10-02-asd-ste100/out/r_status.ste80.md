The trial stopped before it finished. The user asked for the stop. The session limit was reached, and the user asked to kill all processes.

**Model:** The alias `sonnet` resolves to `claude-sonnet-5-5`. Do not compare these results with the Sonnet 5 numbers from 09-03.

**Harness:** The trial used an isolated harness under `cfg/`. The real `~/.claude/settings.json` was never modified.

**Corpora and binaries:** They are in `~/gitClones/bench-corpus/trial-0929/`.

**Cleanup:**
- All trial daemons are killed:
  - ollama
  - qdrant
  - grepai
  - headroom
  - cost-xray mitmdump
  - ctx daemon
  - overnight waiter
- The file `~/.local/share/rtk/history.db` is removed.