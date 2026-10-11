A custom skill's tracker row goes in the custom inventory (`custom.yaml`), and the deciding factor is the row's `source`, not its topic. Any row sourced from `custom/` belongs in the custom inventory, even when a topical tracker looks like a better fit.

**Background:** Skills and rules live in `custom/` for any of three reasons: they were authored here, adopted after the upstream repo dropped them, or copied out of a repo so they could be modified. Whatever the reason, `custom/` is the canonical source for their catalog installs. To change one, edit it under `custom/` and sync. Never edit the copy in `~/.claude/`.

**Why the rule exists:** A custom skill can have two plausible homes (the custom inventory and a topical tracker). That ambiguity once caused the same row to be listed twice. Sync now reports such a pair as a duplicate and installs neither, but the filing rule is what prevents the duplication in the first place.

**Enforcement:** [`custom/skills/catalog/tooling/catalog.test.ts`](custom/skills/catalog/tooling/catalog.test.ts) checks the filing in both directions: `custom/` sources appear only in `custom.yaml`, and `custom.yaml` contains only `custom/` sources.

**What the test doesn't cover:** Topical trackers carry only `repos/` and `customRepos/` sources. That is a convention, and the test doesn't check it.