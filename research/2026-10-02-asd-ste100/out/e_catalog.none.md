# How the catalog sync works

**Purpose.** The catalog skill (name: `catalog`) syncs `~/.claude` and `~/.cursor` from the personal YAML trackers in one command. Use it for: sync skills, sync catalog, catalog sync, update catalog, flipping installed, or fixing drift. The sync logic lives in a deterministic tool. Do not re-derive it by hand; run the tool and relay its output.

## Running the tool

```
bun run ~/gitClones/dotclaude/custom/skills/catalog/tooling/catalog.ts
```

- It works from any cwd, because the script resolves the checkout it lives in.
- `DOTCLAUDE_ROOT` overrides that resolution (testing only).
- If `config/skills` and `config/rules` are both missing at the resolved root, that is a tracker-error (exit 1).
- Homes default to `~/.claude` and `~/.cursor`. Override them with `CLAUDE_HOME` / `CURSOR_HOME`.
- The `repos/` clones must be present when rows source from `repos/`.
- YAML is the source of truth.
- The tool always applies changes. There is no dry-run flag and there are no subcommands.

## What one run does

### Copy rows

Copy rows come from these trackers:
- `config/skills/*.yaml` and `config/rules/*.yaml` (default home `claude`)
- `config/cursor/*.yaml`, except `plugins.yaml` (default home `cursor`)

A row's `homes:` list overrides the default, so one row can land in both homes. Never file the same item in two trackers.

| `installed` | Action |
|---|---|
| `true` | Create or **overwrite** `<home>/<path>` from the row's `source` |
| `false` | If the target exists, **remove** it; if absent, skip |

**Linting.** Before any copy, every row is linted:
- the source must exist
- the path must be accepted by its home
- there must be no duplicate path in one home

A failing row is reported, and then it is neither installed nor removed. Unreadable trackers are skipped, and every other file still syncs.

### Claude plugins

The tracker is `config/claude/plugins.yaml`. The tool merges `installed` into the `enabledPlugins` key of `CLAUDE_HOME/settings.json`. Names not in the tracker are left alone. A missing `settings.json` is a tracker-error, because the tool does not create it.

### Cursor plugins

The tracker is `config/cursor/plugins.yaml`. This is report only: a cache audit under `CURSOR_HOME/plugins/cache/cursor-public/<name>/`. The tool never writes plugin state, so toggle plugins in the Cursor UI.

### Untracked items

Items on disk that are not listed in any copy tracker are left alone. To manage presence, edit the YAML `installed` value, then run the sync.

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

- The `unsafe=`, `lint=`, and `tracker-errors=` counters appear only when non-zero.
- The exit code is non-zero on any of these: source-missing, unsafe, lint failure, unreadable tracker, or a root with neither `config/skills` nor `config/rules`.

## How to change what is installed

1. Edit the relevant row in `config/skills/*.yaml`, `config/rules/*.yaml`, `config/cursor/*.yaml`, or `config/claude/plugins.yaml`.

The file ends after this first step. Judging from the rest of the skill, the next step is to run the tool.