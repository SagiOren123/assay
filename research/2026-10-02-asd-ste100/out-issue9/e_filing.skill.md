The tracker for a row is decided by the row's `source`. The topic of the skill does not decide it.

Every row with a `custom/` source goes in the custom inventory. This is true even when a topical tracker looks like a better fit.

**Why:** A custom skill with two possible trackers once had the same row listed twice. Sync now reports such a pair as a duplicate and installs neither. The filing rule is what prevents the duplicate from happening.

A test enforces the filing in both directions: [`catalog.test.ts`](custom/skills/catalog/tooling/catalog.test.ts).
- Only `custom/` sources go in `custom.yaml`.
- `custom.yaml` holds only `custom/` sources.

Topical trackers carry only `repos/` and `customRepos/` sources. This is a convention, and the test does not cover it.

**Background:** A skill or rule lives in `custom/` for one of three reasons:
- It was authored here.
- It was adopted after the upstream repo dropped it.
- It was copied from a repo so it could be modified.

The reason does not change the outcome. `custom/` is the canonical source for the catalog installs of these items. To change one, edit it under `custom/` and sync. Never edit the copy in `~/.claude/`.