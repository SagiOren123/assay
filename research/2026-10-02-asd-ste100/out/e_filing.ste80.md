**The rule**

The `source` of a row decides its tracker. The topic of the skill does not decide it.

Put every row with a `source` in `custom/` in the custom inventory (`custom.yaml`). Do this even when a topical tracker looks like a better fit.

**Why the rule exists**

A custom skill can have two possible homes. Once, this caused the same row to appear twice. Sync now reports such a pair as a duplicate and installs neither row. The filing rule stops the duplicate from occurring at all.

**How the rule is enforced**

The test [`custom/skills/catalog/tooling/catalog.test.ts`](custom/skills/catalog/tooling/catalog.test.ts) checks the filing in both directions:

- Sources in `custom/` must appear only in `custom.yaml`.
- `custom.yaml` must contain only sources in `custom/`.

Topical trackers carry only `repos/` and `customRepos/` sources. This is a convention. The test does not check it.

**Background**

Skills and rules live in `custom/` for one of three reasons:

- The team wrote them here.
- The team adopted them after the upstream repo dropped them.
- The team copied them out of a repo to modify them.

The reason does not change the result. `custom/` is the canonical source for their catalog installs. To change one, edit it under `custom/` and run sync. Never edit the copy in `~/.claude/`.