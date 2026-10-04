## Purpose

The catalog skill syncs `~/.claude` and `~/.cursor` from the YAML catalog. It applies the personal YAML trackers to Claude and Cursor in one command. Use it for these requests: sync skills, sync catalog, catalog sync, update catalog, flipping installed, or fixing drift.

The sync logic lives in a deterministic tool. Do not derive the logic by hand. Run the tool and relay its output.

## The tool

```
bun run ~/gitClones/dotclaude/custom/skills/catalog/tooling/catalog.ts
```

- The tool works from any cwd. The script finds the checkout that contains it.
- `DOTCLAUDE_ROOT` overrides the checkout. Use it for testing only.
- If the found root has neither `config/skills` nor `config/rules`, the tool reports a tracker-error and exits with code 1.
- The homes default to `~/.claude` and `~/.cursor`. `CLAUDE_HOME` and `CURSOR_HOME` override them.
- The `repos/` clones must be present when rows use `repos/` as their source.
- YAML is the source of truth.
- The tool always applies changes. It has no dry-run flag and no subcommands.

## What one run does

### Copy rows

The tool reads these trackers:

- `config/skills/*.yaml` and `config/rules/*.yaml`. The default home is `claude`.
- `config/cursor/*.yaml`, except `plugins.yaml`. The default home is `cursor`.

A row's `homes:` list overrides the default home. One row can then land in both homes. Never file the same item in two trackers.

| `installed` | Action |
|---|---|
| `true` | Create or **overwrite** `<home>/<path>` from the row's `source` |
| `false` | If the target exists, **remove** it. If the target is absent, skip it. |

Before any copy, the tool lints every row. The lint checks three things:

- The source exists.
- The home accepts the path.
- No duplicate path exists in one home.

The tool reports a failing row. It neither installs nor removes that row. The tool skips unreadable trackers. It still syncs every other file.

### Claude plugins

The tracker is `config/claude/plugins.yaml`. The tool merges `installed` into `enabledPlugins` in `CLAUDE_HOME/settings.json`. It leaves alone the names that are not in the tracker. A missing `settings.json` is a tracker-error. The tool does not create the file.

### Cursor plugins

The tracker is `config/cursor/plugins.yaml`. The tool only reports. It audits the cache under `CURSOR_HOME/plugins/cache/cursor-public/<name>/`. It never writes plugin state. Toggle plugins in the Cursor UI.

### Items outside the trackers

The tool leaves alone items on disk that no copy tracker lists. To manage presence, edit `installed` in the YAML, then run the sync.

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

The counters `unsafe=`, `lint=`, and `tracker-errors=` appear only when they are non-zero.

The exit code is non-zero in these cases:

- A source is missing.
- A path or source is unsafe.
- A lint check fails.
- A tracker is unreadable.
- The root has neither `config/skills` nor `config/rules`.

## How to change what is installed

1. Edit the relevant row in `config/skills/*.yaml`, `config/rules/*.yaml`, `config/cursor/*.yaml`, or `config/claude/plugins.yaml`.