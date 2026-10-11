# Grades

Grader: the parent session (not blind; see README caveats). Source tags are the review's own (`out/N.md`). Only findings unique to one arm are graded, plus the known bugs. Grade basis: code at the reviewed commit (`git show <commit>:<path>`), or the later fix commit.

## Known bugs

| Input | Known bug | Caught by | Basis |
|---|---|---|---|
| 1 | `session.message.list` does not exist, swallowed by bare `catch {}` | both | out/1.md Blocker 1; fix `5fc7568` |
| 1 | wrong message shape (`msg.data`) | both | out/1.md Blocker 1; fix `5fc7568` |
| 1 | `.replace()` fills only the first `{{TIME}}`/`{{BRANCH}}` | **subagent only** | out/1.md Blocker 2 sub-bullet; fix `5fc7568` ("Now replaceAll") |
| 2 | `git … --output=<file>` writes any file past the allowlist | both | out/2.md Blocker 1; fix `42e2724` |

## Unique findings

| Input | Arm | Finding (out/N.md) | Grade | Basis |
|---|---|---|---|---|
| 1 | subagent | Should 6: errors swallowed throughout, `logs/` never written | real | fix `5fc7568` adds `logs/errors.log` |
| 1 | subagent | Should 10: no tests | real | fix `5fc7568` adds `tests/remember.test.js` |
| 1 | subagent | Should 8: `small_model` seeded only into new installs | ungraded | not checked |
| 1 | subagent | Nit: `||` turns `save_seconds: 0` / `min_messages: 0` back into defaults | nit | `71747d8:lib.js` l.461, l.467 |
| 1 | subagent | Nit: `USER_CONFIG` ignores `OPENCODE_CONFIG_DIR` | ungraded | l.35 hard-codes `~/.config/opencode`; installers not checked |
| 1 | subagent | Nit: `shell.env` injects `PROJECT_DIR` for scripts not shipped | nit | l.583–585 |
| 1 | subagent | Open question: `worktree = "/"` outside git | ungraded | question, not a claim |
| 1 | main | Should 2: `lastSave` advanced before the cooldown check, so a delta is consumed with no save | real | l.574–577 set `lastSave` before `saveSession`, whose cooldown return is at l.461 |
| 1 | main | Should 7 part: `data_dir` in per-project `config.json` ignored | ungraded | not checked |
| 1 | main | Nit: commit body describes a previous port | ungraded | not checked |
| 2 | subagent | Should 1: `~/` in plan path resolves under the project, so the guard blocks plan++'s own save | real | `2f5b895:guard.js` l.88 `resolve(projectDir, String(filePath))`, no `~` expansion; main also probed it |
| 2 | subagent | Should 2: unknown session / object-shaped `agent` fails open | ungraded | not checked |
| 2 | subagent | Should 4: indentation-dependent frontmatter parser in tests; missing cases | ungraded | not checked |
| 2 | subagent | 2 open questions (`scout`, `agent` shape) | ungraded | questions |
| 2 | main | Should 6: HOW-TO-USE drops the self-ignore fact | ungraded | not checked |

## Per-input result against the decision rule

- Input 1: subagent adds a known-bug catch the main arm missed (`.replace` first-only) and 2 more real findings. **Yes.**
- Input 2: subagent adds 1 real finding the main arm missed (`~/` path). **Yes.**
