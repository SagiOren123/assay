---
name: top-repos
description: Refresh the list of GitHub repos with 10k+ stars, show the topic-matched discovery queue, and record review verdicts (skip/reference/trial) per repo.
disable-model-invocation: true
---

# Top repos

Script: `scripts/top_repos.py` (run `--help`). Data lives in `stars/`, and the render is `TOP_REPOS.md`, which is never hand-edited.

| File | Owner | Notes |
|---|---|---|
| `stars/top.tsv` | `fetch` | overwritten every fetch |
| `stars/reviews.tsv` | `review` | the source of truth for verdicts; `fetch` never touches it |
| `stars/topics.txt` | the user | seeded once by `seed-topics`; drives Discovery via `is_relevant()` |
| `stars/starred.tsv` | `/update-stars` | read-only here |

## Requests

- **"refresh" / "update the list"**: `fetch`, then `render`. Report the totals line `fetch` prints.
  Check that the slice sum and the collected count roughly match the reported total; star counts
  drift while paging, so a small gap is fine. A big gap is a bug: report it with the numbers and
  don't call the list complete.
- **"mark X trial: note"**, "skip X", or similar: `review <owner/repo> <skip|reference|trial> "<note>"`.
  Use the exact verdict words. If the user gives no note, ask for one line: a verdict without a
  reason loses why it was made.
- **"what should I look at"**: read the Discovery section of `TOP_REPOS.md` (unreviewed rows
  first) and pick candidates against what the user already stars (`stars/starred.tsv`).

## Gotchas (kept from the archived github-top-starred-repos-scan)

- GitHub search caps every query at **1,000 results without any error**. `fetch` bisects star ranges
  until each slice fits under the cap. Never page past 1,000 on a single query.
- **Star rank is a locator, not a ranking.** In the agent-tooling band, star counts run far out of
  line with a repo's age and scope. Say so when recommending from this list.
- The search API allows 30 requests/min. A full fetch takes a few minutes, so run it in the background.
