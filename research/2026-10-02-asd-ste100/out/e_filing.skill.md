A custom skill's tracker row goes in the custom inventory. The row's `source` decides this. The topic does not decide it.

**The rule**
- Put every row with a `source` in `custom/` in the custom inventory.
- Do this even when a topical tracker looks like a better fit.

**Why**
- A custom skill can have two plausible homes. This once caused the same row to appear twice.
- Sync now reports such a pair as a duplicate and installs neither.
- The filing rule is what prevents the duplicate.

**Enforcement**
- The test [`custom/skills/catalog/tooling/catalog.test.ts`](custom/skills/catalog/tooling/catalog.test.ts) enforces the filing in both directions.
  - `custom/` sources go only in `custom.yaml`.
  - `custom.yaml` holds only `custom/` sources.
- Topical trackers carry only `repos/` and `customRepos/` sources. This is a convention. The test does not cover it.

**Background**
- Skills and rules live in `custom/` for one of three reasons.
  1. The team authored them here.
  2. The team adopted them after the upstream repo dropped them.
  3. The team copied them out of a repo so they could be modified.
- For all three reasons, `custom/` is the canonical source for their catalog installs.
- To change one, edit it under `custom/` and sync. Never edit the copy in `~/.claude/`.