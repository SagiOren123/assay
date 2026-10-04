# Catalog sync

## Purpose
The catalog skill syncs `~/.claude` and `~/.cursor` from the YAML catalog. Use it when you must sync skills, sync the catalog, update the catalog, flip `installed`, or fix drift.

The skill applies the personal YAML trackers to Claude and Cursor in one command. The sync logic is in a deterministic tool. Do not derive the logic by hand. Run the tool and relay its output.

## The tool
```
bun run ~/gitClones/dotclaude/custom/skills/catalog/tooling/catalog.ts
```

- The tool works from any current working directory. The script finds the checkout that contains it.
- `DOTCLAUDE_ROOT` overrides that checkout. Use it for testing only.
- If `config/skills` and `config/rules` are both missing at the resolved root, this is a tracker-error (exit 1).
- The homes default to `~/.claude` and `~/.cursor`. Override them with `CLAUDE_HOME` and `CURSOR_HOME`.
- If rows take their source from `repos/`, the `repos/` clones must be present.
- YAML is the source of truth.
- The tool always applies changes. It has no dry-run flag. It has no subcommands.

## What one run does

### Copy rows
The tool reads these trackers:
- `config/skills/*.yaml` and `config/rules/*.yaml`. The default home is `claude`.
- `config/cursor/*.yaml`, except `plugins.yaml`. The default home is `cursor`.

A row can have a `homes:` list. This list overrides the default home. Thus one row can go to both homes. Never put the same item in two trackers.

| `installed` | Action |
|---|---|
| `true` | Create `<home>/<path>` from the `source` of the row. If it exists, overwrite it. |
| `false` | If the target exists, remove it. If the target is absent, skip it. |

Before the tool copies anything, it lints every row. The lint checks that:
- the source exists
- the home accepts the path
- no duplicate path exists in one home

If a row fails the lint, the tool reports it. The tool then does not install the row and does not remove it. If a tracker is unreadable, the tool skips that file. Every other file still syncs.

### Claude plugins
The tracker is `config/claude/plugins.yaml`. The tool merges `installed` into `enabledPlugins` in `CLAUDE_HOME/settings.json`. The tool does not change names that are not in the tracker. If `settings.json` is missing, this is a tracker-error. The tool does not create the file.

### Cursor plugins
The tracker is `config/cursor/plugins.yaml`. The tool only reports. It audits the cache at `CURSOR_HOME/plugins/cache/cursor-public/<name>/`. The tool never writes plugin state. Toggle plugins in the Cursor UI.

### Items outside the trackers
The tool does not change items on disk that no copy tracker lists. To manage presence, edit `installed` in the YAML. Then run the sync.

## Output lines
```
+ skills/foo          # installed/overwritten in ~/.claude
+ cursor:agents/foo.md # same, in ~/.cursor (non-Claude homes are prefixed)
- skills/bar          # removed
! skills/baz (source missing: …)                    # fix or delete the row
! skills/../qux (unsafe path)                       # path escapes the home
! skills/quux (unsafe source)                       # source escapes the repo
! skills/dup (claimed by a, b)                      # two rows, one path, one home
! cursor:skills/x (path not accepted by this home)  # cursor: agents/ or hooks.json
! config/skills/x.yaml (unreadable: …)              # whole file skipped
installed=N  removed=M  missing=K  unsafe=K  lint=K  tracker-errors=K
enabledPlugins: updated N rows (M true)
cursor plugins (report only — toggle in Cursor UI):
plugin slack: ok (cached)
! plugin figma: wanted — enable in Cursor UI
```

The counters `unsafe=`, `lint=`, and `tracker-errors=` show only when they are not zero.

The exit code is not zero in these cases:
- a source is missing
- a path or source is unsafe
- a lint fails
- a tracker is unreadable
- the root has neither `config/skills` nor `config/rules`

## How to change what is installed
1. Edit the applicable row in `config/skills/*.yaml`, `config/rules/*.yaml`, `config/cursor/*.yaml`, or `config/claude/plugins.yaml`.