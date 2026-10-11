# How the catalog sync works

The catalog skill applies the personal YAML trackers to Claude and Cursor in one command. The sync logic lives in a deterministic tool. Do not re-derive it by hand. Run the tool and relay its output.

## The command

```
bun run ~/gitClones/dotclaude/custom/skills/catalog/tooling/catalog.ts
```

- The command works from any working directory. The script resolves the checkout where it lives.
- `DOTCLAUDE_ROOT` overrides that root. Use it for testing only.
- If the resolved root has neither `config/skills` nor `config/rules`, the tool reports a tracker-error (exit 1).
- The Claude home is `~/.claude` by default. The Cursor home is `~/.cursor` by default.
- `CLAUDE_HOME` and `CURSOR_HOME` override these homes.
- The `repos/` clones must be present when rows use `repos/` as their source.
- YAML is the source of truth.
- The tool always applies changes. It has no dry-run flag. It has no subcommands.

## What one run does

### Copy rows

Copy rows come from these files:

- `config/skills/*.yaml` and `config/rules/*.yaml`. The default home is `claude`.
- `config/cursor/*.yaml`, except `plugins.yaml`. The default home is `cursor`.

A row's `homes:` list overrides the default home. One row can land in both homes. Never file the same item in two trackers.

| `installed` | Action |
|---|---|
| `true` | Create or **overwrite** `<home>/<path>` from the row's `source`. |
| `false` | If the target exists, **remove** it. If the target is absent, skip it. |

Before any copy, the tool lints every row. It checks three things:

1. The source exists.
2. The home accepts the path.
3. The home has no duplicate path.

The tool reports a failing row. It neither installs nor removes that row. The tool skips unreadable trackers. Every other file still syncs.

### Claude plugins

The tracker is `config/claude/plugins.yaml`. The tool merges `installed` into `enabledPlugins` in `CLAUDE_HOME/settings.json`. The tool leaves alone any name that is not in the tracker. A missing `settings.json` is a tracker-error. The tool does not create the file.

### Cursor plugins

The tracker is `config/cursor/plugins.yaml`. The tool only reports. It audits the cache under `CURSOR_HOME/plugins/cache/cursor-public/<name>/`. The tool never writes plugin state. Toggle plugins in the Cursor UI.

### Items outside the trackers

The tool leaves alone any item on disk that no copy tracker lists. To manage presence, edit `installed` in the YAML. Then run the sync.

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

The summary line shows `unsafe=`, `lint=`, and `tracker-errors=` only when the value is not zero.

## Exit code

The exit code is not zero in these cases:

- A source is missing.
- A path or source is unsafe.
- A row fails lint.
- A tracker is unreadable.
- The root has neither `config/skills` nor `config/rules`.

## How to change what is installed

1. Edit the relevant row in `config/skills/*.yaml`, `config/rules/*.yaml`, `config/cursor/*.yaml`, or `config/claude/plugins.yaml`.