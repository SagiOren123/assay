# How the catalog sync works

The catalog skill (name: `catalog`) syncs `~/.claude` and `~/.cursor` from the YAML catalog. Its description says to use it for: sync skills, sync catalog, catalog sync, update catalog, flipping installed, or fixing drift. It applies the personal YAML trackers to Claude and Cursor in one command.

The sync logic lives in a deterministic tool, so you should not re-derive it by hand. Run the tool and relay its output.

## The tool

```
bun run ~/gitClones/dotclaude/custom/skills/catalog/tooling/catalog.ts
```

- It works from any cwd, because the script resolves the checkout it lives in.
- `DOTCLAUDE_ROOT` overrides that root (testing only).
- If the resolved root has neither `config/skills` nor `config/rules`, that is a tracker-error (exit 1).
- The homes default to `~/.claude` and `~/.cursor`. Override them with `CLAUDE_HOME` / `CURSOR_HOME`.
- The `repos/` clones must be present when rows source from `repos/`.
- YAML is the source of truth.
- The tool always applies. It has no dry-run flag and no subcommands.

## What one run does

**Copy rows** come from these trackers:
- `config/skills/*.yaml` and `config/rules/*.yaml` (default home `claude`)
- `config/cursor/*.yaml` except `plugins.yaml` (default home `cursor`)

A row's `homes:` list overrides the default, so one row can land in both homes. Never file the same item in two trackers.

| `installed` | Action |
|---|---|
| `true` | Create or **overwrite** `<home>/<path>` from the row's `source` |
| `false` | If the target exists, **remove** it; if absent, skip |

Before any copy, every row is linted:
- The source must exist.
- The path must be accepted by its home.
- There must be no duplicate path in one home.

A failing row is reported and then neither installed nor removed. Unreadable trackers are skipped, and every other file still syncs.

**Claude plugins** (`config/claude/plugins.yaml`):
- The tool merges `installed` into the `enabledPlugins` key of `CLAUDE_HOME/settings.json`.
- Names not in the tracker are left alone.
- A missing `settings.json` is a tracker-error. The tool does not create it.

**Cursor plugins** (`config/cursor/plugins.yaml`):
- This is report only: a cache audit under `CURSOR_HOME/plugins/cache/cursor-public/<name>/`.
- The tool never writes plugin state. Toggle plugins in the Cursor UI.

Items on disk that are not listed in any copy tracker are left alone. To manage presence, edit YAML `installed`, then run sync.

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

- `unsafe=`, `lint=`, and `tracker-errors=` appear only when non-zero.
- The exit code is non-zero on any of these: source-missing, unsafe, lint failure, unreadable tracker, or a root with neither `config/skills` nor `config/rules`.

## How to change what is installed

1. Edit the relevant row in `config/skills/*.yaml`, `config/rules/*.yaml`, `config/cursor/*.yaml`, or `config/claude/plugins.yaml`.

The skill file ends after this first step, so any later steps (presumably running the sync) are not included.