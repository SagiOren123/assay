## Custom items

Skills and rules are in `custom/` for one of three reasons:
- Someone wrote them here.
- The upstream repo removed them, and this repo adopted them.
- Someone copied them out of a repo so that they could change them.

The reason does not change the result. `custom/` is the canonical source for their catalog installs. To change one, edit it in `custom/` and run sync. Do not edit the copy in `~/.claude/`.

**The `source` of a row decides its tracker. The topic does not.** Put each row with a source in `custom/` in the custom inventory (`custom.yaml`). Do this even when a topical tracker seems a better fit.

Why this rule exists: a custom skill can have two possible trackers. In the past, this caused the same row to be listed twice. Sync now reports such a pair as a duplicate and installs neither row. The filing rule stops the duplicate from occurring.

The test [`custom/skills/catalog/tooling/catalog.test.ts`](custom/skills/catalog/tooling/catalog.test.ts) enforces the filing in both directions:
- Sources in `custom/` are allowed only in `custom.yaml`.
- `custom.yaml` is allowed to contain only sources in `custom/`.

Topical trackers contain only sources in `repos/` and `customRepos/`. This is a convention. The test does not check it.