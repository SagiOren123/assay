---
name: update-stars
description: Sync stars/starred.tsv with the user's live GitHub stars, file new stars under categories, and re-render MY_STARRED_REPOS.md.
disable-model-invocation: true
---

# Update stars

`stars/starred.tsv` (`category, subcategory, repo, description`) is the source of truth.
`MY_STARRED_REPOS.md` is a render: never edit it by hand.

1. Run `scripts/stars-diff`. It prints `+` (new star) and `-` (unstarred) rows; stderr has the counts.
   Empty stdout → say "in sync" and stop.
2. **`+` rows**: append each to the TSV under an existing `category`/`subcategory` pair, copied
   verbatim from the TSV. Read the repo's description (and README via `gh repo view` only when the
   description is empty or vague) to decide. If nothing fits, propose a new subcategory and wait
   for a yes before using it. Keep the description from the diff; for an empty one write a short
   factual line from the README.
3. **`-` rows**: list them and **ask** before deleting. Never delete silently.
4. Never move, re-sort, or re-describe existing rows — their placement is the user's curation.
5. Run `scripts/render-stars`, then run `scripts/stars-diff` again: done only when stdout is empty.
   Report: added N (repo → category / subcategory), removed M.
