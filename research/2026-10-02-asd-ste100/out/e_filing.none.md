A custom skill's tracker row goes in the custom inventory (`custom.yaml`), and the `source` field decides that, not the skill's topic.

**The rule:** Every row whose source is `custom/` belongs in the custom inventory. That holds even when a topical tracker looks like a better fit. Topical trackers carry only `repos/` and `customRepos/` sources. That part is a convention, and no test covers it.

**Why:**
- Skills and rules live in `custom/` for one of three reasons: they were authored here, adopted after the upstream repo dropped them, or copied out of a repo so they could be modified. In every case `custom/` is the canonical source for their catalog installs. To change one, edit it under `custom/` and sync. Never edit the copy in `~/.claude/`.
- A custom skill with two plausible homes (the custom inventory and a topical tracker) is how the same row was once listed twice. Sync now reports such a pair as a duplicate and installs neither. The filing rule is what prevents the duplicate in the first place.
- [`custom/skills/catalog/tooling/catalog.test.ts`](custom/skills/catalog/tooling/catalog.test.ts) enforces the filing in both directions: `custom/` sources appear only in `custom.yaml`, and `custom.yaml` contains only `custom/` sources.