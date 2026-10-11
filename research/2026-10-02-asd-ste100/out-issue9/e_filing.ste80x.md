**Rule:** The `source` of a row decides its tracker. The topic does not decide it. Put every row with a `custom/` source in the custom inventory (`custom.yaml`). Do this even when a topical tracker looks like a better fit.

**Why:** A custom skill can have two possible homes. This once caused the same row to appear twice. Sync now reports such a pair as a duplicate and installs neither row. The filing rule stops the duplicate from happening.

**Enforcement:** The test [`custom/skills/catalog/tooling/catalog.test.ts`](custom/skills/catalog/tooling/catalog.test.ts) enforces the filing in both directions:
- Sources from `custom/` can go only in `custom.yaml`.
- `custom.yaml` can hold only sources from `custom/`.

Topical trackers carry only `repos/` and `customRepos/` sources. This is a convention. The test does not cover it.

**Background:** Skills and rules live in `custom/` for one of three reasons:
- The team authored them here.
- The team adopted them after the upstream repo dropped them.
- The team copied them out of a repo so that they could be modified.

In all three cases, `custom/` is the canonical source for their catalog installs. To change one, edit it under `custom/` and sync. Never edit the copy in `~/.claude/`.