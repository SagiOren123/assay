# Transcript mining (aggregate only)

root: `/home/sagi/.claude/projects`; main files: 247; subagent files: 128; until: 2026-10-04; file-list sha256[:16]: 0f49259e049a39df

## Main sessions

- sessions: 236; projects: 102; dates: 2026-08-26 .. 2026-10-04
- human prompts: 825; prompts starting with a correction marker: 20 (2.4%); interruptions: 45
- tool calls: 8362; tool results with is_error: 339 (4.1%)
- permission denials by kind: {'user-rejected': 37, 'automode-unavailable': 23, 'automode-blocked': 17, 'permission-rule': 2}
- Bash: failed-then-retried with identical shape within 3 calls: 24
- inline scripts in Bash (python -c / heredoc etc.): 1128; script files written: 169 (to /tmp or scratchpad: 0)
- near-duplicate scripts (Jaccard>=0.6 on identifier sets, >=15 tokens): 1266 considered; clusters spanning >=2 sessions: 83 (181 scripts); >=3 sessions: 0
- largest near-duplicate script clusters (distinct sessions): [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]

| Day | grep | rg | find | fd |
|---|---|---|---|---|
| 2026-08-26 | 13 | 0 | 8 | 0 |
| 2026-08-31 | 231 | 0 | 21 | 0 |
| 2026-09-01 | 34 | 0 | 4 | 0 |
| 2026-09-02 | 172 | 0 | 107 | 0 |
| 2026-09-03 | 113 | 2 | 18 | 0 |
| 2026-09-04 | 378 | 0 | 35 | 0 |
| 2026-09-05 | 96 | 0 | 34 | 0 |
| 2026-09-07 | 436 | 5 | 75 | 0 |
| 2026-09-29 | 369 | 0 | 17 | 0 |
| 2026-09-30 | 554 | 3 | 28 | 0 |
| 2026-10-01 | 903 | 5 | 9 | 0 |
| 2026-10-02 | 662 | 561 | 3 | 11 |
| 2026-10-03 | 2 | 286 | 10 | 41 |
| 2026-10-04 | 3 | 229 | 0 | 7 |

| Non-trivial pipeline shape (redacted) | distinct sessions |
|---|---|
| `python | tail` | 23 |
| `cat | python3` | 10 |
| `python3 | grep` | 8 |
| `python3 | sed` | 8 |
| `uvx | tail` | 8 |
| `python3 | echo` | 7 |
| `python3 | tail` | 7 |
| `python3 | grep | head` | 6 |
| `python3 | rg` | 5 |
| `mkdir | cat | echo` | 5 |
| `bun run | tail` | 4 |
| `cat | node` | 4 |
| `npm install | tail` | 4 |
| `uv run | tail` | 4 |
| `python3 | git diff` | 3 |

| Tool | calls | is_error | error % |
|---|---|---|---|
| Bash | 6293 | 280 | 4.4 |
| Edit | 717 | 17 | 2.4 |
| Read | 514 | 1 | 0.2 |
| Write | 277 | 12 | 4.3 |
| Agent | 110 | 2 | 1.8 |
| mcp__* | 90 | 8 | 8.9 |
| Grep | 81 | 2 | 2.5 |
| ToolSearch | 56 | 0 | 0.0 |
| AskUserQuestion | 47 | 5 | 10.6 |
| Skill | 35 | 2 | 5.7 |
| ExitPlanMode | 24 | 7 | 29.2 |
| WebFetch | 19 | 0 | 0.0 |
| ScheduleWakeup | 17 | 0 | 0.0 |
| Monitor | 15 | 0 | 0.0 |
| WebSearch | 12 | 0 | 0.0 |

| Bash command shape (redacted) | calls | distinct sessions |
|---|---|---|
| `head` | 2607 | 165 |
| `grep` | 2364 | 150 |
| `sed` | 1601 | 141 |
| `ls` | 1203 | 139 |
| `echo` | 2114 | 130 |
| `wc` | 485 | 87 |
| `tail` | 1096 | 86 |
| `cat` | 962 | 82 |
| `find` | 290 | 64 |
| `python3` | 831 | 53 |
| `sort` | 280 | 46 |
| `awk` | 235 | 42 |
| `which` | 89 | 39 |
| `mkdir` | 211 | 34 |
| `rm` | 324 | 34 |

| Failing Bash shape | is_error count | retried same shape |
|---|---|---|
| `python3` | 8 | 4 |
| `grep | head` | 4 | 1 |
| `python3 | grep` | 4 | 1 |
| `tail | echo | du` | 4 | 2 |
| `sed | echo | grep | head` | 3 | 2 |
| `python` | 3 | 0 |
| `cat | python3` | 2 | 0 |
| `cat | sed` | 2 | 0 |
| `ls | ls` | 2 | 0 |
| `rg | head | ls` | 2 | 0 |
| `ls | rg | head | rg | sed | ls` | 2 | 0 |
| `git stash | head | ls` | 2 | 0 |
| `export | ls | head | cat | node | rg | rm | node | node | rg | cmp | echo` | 2 | 0 |
| `cat | ls | echo | grep | sed | grep | grep` | 2 | 0 |
| `sed | python3` | 2 | 0 |

## Subagent sidechains

- sessions: 128; projects: 8; dates: 2026-08-31 .. 2026-10-04
- human prompts: 127; prompts starting with a correction marker: 0 (0.0%); interruptions: 6
- tool calls: 2311; tool results with is_error: 74 (3.2%)
- permission denials by kind: {}
- Bash: failed-then-retried with identical shape within 3 calls: 12
- inline scripts in Bash (python -c / heredoc etc.): 126; script files written: 2 (to /tmp or scratchpad: 0)
- near-duplicate scripts (Jaccard>=0.6 on identifier sets, >=15 tokens): 108 considered; clusters spanning >=2 sessions: 2 (5 scripts); >=3 sessions: 1
- largest near-duplicate script clusters (distinct sessions): [3, 2, 1, 1, 1, 1, 1, 1, 1, 1]

| Day | grep | rg | find | fd |
|---|---|---|---|---|
| 2026-08-31 | 22 | 0 | 6 | 0 |
| 2026-09-01 | 22 | 0 | 8 | 0 |
| 2026-09-02 | 152 | 0 | 19 | 0 |
| 2026-09-07 | 24 | 0 | 1 | 0 |
| 2026-09-30 | 146 | 0 | 10 | 0 |
| 2026-10-01 | 57 | 0 | 0 | 0 |
| 2026-10-02 | 0 | 106 | 0 | 1 |
| 2026-10-03 | 7 | 82 | 4 | 1 |
| 2026-10-04 | 3 | 461 | 1 | 12 |

| Non-trivial pipeline shape (redacted) | distinct sessions |
|---|---|
| `ls | mkdir | cat | head` | 6 |
| `graphify | head` | 5 |
| `fetch-url | tail | ls | file` | 4 |
| `python3 | python3` | 3 |
| `git diff | tail | wc` | 3 |
| `git diff | git diff | head` | 3 |
| `pdftotext | rg | head` | 2 |
| `cat | python3` | 2 |
| `fetch-url | tail | pdftotext | rg | head` | 2 |
| `mkdir | fetch-url | tail | ls` | 2 |
| `ls | rg | mkdir | head` | 2 |
| `mkdir | fetch-url | tail | ls | file` | 2 |
| `git diff | git diff | wc` | 2 |
| `cat | git diff` | 2 |
| `mkdir | echo` | 2 |

| Tool | calls | is_error | error % |
|---|---|---|---|
| Bash | 1333 | 40 | 3.0 |
| Read | 250 | 2 | 0.8 |
| WebSearch | 226 | 6 | 2.7 |
| WebFetch | 158 | 24 | 15.2 |
| Edit | 97 | 1 | 1.0 |
| Write | 95 | 1 | 1.1 |
| SubagentHandback | 47 | 0 | 0.0 |
| ToolSearch | 42 | 0 | 0.0 |
| Monitor | 30 | 0 | 0.0 |
| Agent | 21 | 0 | 0.0 |
| Skill | 12 | 0 | 0.0 |

| Bash command shape (redacted) | calls | distinct sessions |
|---|---|---|
| `head` | 680 | 97 |
| `ls` | 277 | 83 |
| `sed` | 343 | 70 |
| `echo` | 365 | 69 |
| `cat` | 266 | 62 |
| `wc` | 121 | 57 |
| `grep` | 252 | 53 |
| `tail` | 138 | 47 |
| `rg` | 371 | 36 |
| `mkdir` | 44 | 35 |
| `python3` | 111 | 31 |
| `sort` | 45 | 28 |
| `find` | 40 | 25 |
| `pdftotext` | 110 | 23 |
| `git diff` | 56 | 23 |

| Failing Bash shape | is_error count | retried same shape |
|---|---|---|
| `node` | 12 | 9 |
| `curl | file | pdftotext | rg | head` | 2 | 1 |
| `curl | file | head | echo | pdftotext | rg | head` | 2 | 0 |
| `sleep | ls` | 2 | 0 |
| `which | python3` | 2 | 0 |
