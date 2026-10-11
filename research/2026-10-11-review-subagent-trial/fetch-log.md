# Fetch log

No web fetches or searches.

## Local inputs read

| Time | Input | Pin |
|---|---|---|
| 2026-10-11T15:58+03:00 | dotclaude commits reviewed, `71747d8` and `2f5b895`, and their fix commits `5fc7568`, `42e2724` (messages only, by the parent) | commit hashes |
| 2026-10-11T15:58+03:00 | dotclaude `config/skills/decision-review/SKILL.md` | commit `746e62e`, clean |

## Harness runs

One row per review; per-call times in [`calls.log`](calls.log).

| Input | Script | Result |
|---|---|---|
| 1 `71747d8` | `scripts/run-review.sh 1` | `out/1.json`, `out/1.md`; 2026-10-11T15:58:51+03:00 → 16:03:11+03:00 |
| 2 `2f5b895` | `scripts/run-review.sh 2` | `out/2.json`, `out/2.md`; 2026-10-11T15:58:51+03:00 → 16:02:02+03:00 |
