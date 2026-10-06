# Mistake and repetition log: a negative feedback loop that gets read (2026-10-04)

Status: done
Reviewed by: sagi, 2026-10-06
Date: 2026-10-04 (run); sources accessed 2026-10-04
Run by: claude-opus-5-5 (subagent of a Claude Code session), effort default, plain prompt summarised in PROTOCOL.md (question verbatim there)
Contract: v0.1
Type: mixed

## Question

Verbatim in [`PROTOCOL.md`](PROTOCOL.md): how should this setup automatically record agent mistakes and repeatedly re-written commands/scripts, and turn repeats into a rule, script or hook, so the loop is read and acted on, not only written? Five sub-questions: capture, where the rule lives, promotion threshold, keeping it read, existing tools. Source task: `research/TASKS.md` P1 "Automatic mistake and repetition log".

## Verdict

**Capture with the harness, not the model; count repeats across sessions; make a short, scheduled human review the only manual step; put each promoted fix in its one home.** Confidence: **medium**.

- Capture: the transcripts in `~/.claude/projects/` already are an append-only event log of every tool call, error, denial and interruption [P: local schema, `scripts/mine_transcripts.out.md`]. Mining them costs nothing at run time and covers history back to 2026-08-26 [P: same]. A model told to "be aware and record" depends on noticing and on a low-priority side task, which is the NASA LLIS failure mode [P: IG-12-012 PDF p. 20].
- Promotion: rule of three [P: Fowler 1999 ch. 2], counted in **distinct sessions**, not calls.
- Kept read: the bottleneck is review, not capture [P: SRE ch. 15, "An unreviewed postmortem might as well never have existed"; P: IG-12-012 p. 5]. Locally, a single global rule line was followed almost at once: rg share of grep+rg went from 0.00 to 0.99 at the time `~/.claude/CLAUDE.md` last changed [P: `scripts/rg_switch.out.txt`; causation is inference, see caveats]. So enforcement is cheap once a fix lands; detection and the decision are the expensive part.

Why only medium:
- [P] support is strong for the mechanics (Claude Code docs) and for the failure mode (NASA OIG, SRE). It is weak for thresholds: the rule of three is a heuristic.
- There is no trial showing that this loop actually gets read. That is the real question, and only a few weeks of use can answer it.
- Correction detection here is a crude regex.

What would change it: if a 4-week trial shows the review step is skipped (no ledger entries), drop the review and keep only automatic surfacing. If the transcript schema changes (it is undocumented [U]), switch capture to a PostToolUseFailure hook.

## Recommendation (inference): the cheapest version that works

Not installed. Paths assume the user's dotclaude layout (scripts live in `dotclaude/config/…`, symlinked into `~/.claude`) [P: dotclaude README, `sources/dotclaude-skill-telemetry.sh`].

| Part | Proposal | Size | Basis |
|---|---|---|---|
| Capture | No new capture hook. Transcripts are the event log; `cleanupPeriodDays` is already 365 (default 30) [P: `scripts/settings_extract.out.json`; P: hooks doc, retention sweep]. The miner reads them. | 0 lines | Event Sourcing: the log is the source, views are rebuilt from it [P: Fowler 2005] |
| Miner | `dotclaude/config/bin/feedback-mine`: this run's `scripts/mine_transcripts.py`, plus (a) `--since <ledger date>`, (b) output candidates over threshold as Markdown, (c) for each closed ledger item, count recurrences after its fix date. | ~250 lines Python | Script here runs in 6 s over 261 MB [P: local run] |
| Candidates file | `~/.claude/logs/feedback-candidates.md`: generated, never hand-edited, rebuildable. | generated | Single source of truth: a cache that points to its source [P: `sources/dotclaude-single-source-of-truth.md`] |
| Ledger (the only new facts) | `dotclaude/feedback/LEDGER.md`, append-only. One row per decision: date, key (shape / correction theme), sessions seen, decision (`script` / `rule` / `hook` / `dismiss: reason`), target path, recurrence check (count after fix, filled in by the miner). | ~10 lines header | LLIS fields incl. "Evidence of Recurrence Control Effectiveness" [S: proven-legacy-standards §5.2]; append-only correction [S: glp-lab-notebooks, double-entry-bookkeeping] |
| Promotion threshold | Candidate when the same key appears in **≥3 distinct sessions** (failing Bash shape, non-trivial pipeline shape, near-duplicate inline script). A user correction on the same theme in **≥2 sessions** is also a candidate, because a correction costs the user a turn. | in miner | Rule of three [P: Fowler ch. 2]; lower bar for corrections is inference |
| Promotion target ladder | (1) Repeated command or script → a script in the project's `bin/` (or dotclaude `bin/` if it spans projects). (2) A preference → one line in its one home (below). (3) A prohibition that recurs **after** its rule exists → a PreToolUse hook that blocks it. | — | Memory doc: CLAUDE.md is "context, not enforced configuration"; to block, use a PreToolUse hook [P: memory doc]. Prohibitions decay mid-session [S: context-decay] |
| Where rule text lives | Spans projects → a file in `dotclaude/config/rules/` (loaded into every project via `~/.claude/rules/`) [P: memory doc, user-level rules]. One project only → that project's root `CLAUDE.md`. The ledger links to the rule; it does not restate it. | — | single-source-of-truth rule [P]; user and project rules can conflict, "Claude may follow either one" [P: memory doc] |
| Surfacing | `dotclaude/config/hooks/feedback-surface.sh` on **SessionStart** (matcher `startup`): if the candidates file has open items, print ≤5 lines ("3 open candidates; review with /retro"). Stdout from SessionStart reaches Claude as context [P: hooks doc]. Refresh the candidates file in the same hook in the background, so startup isn't slowed. | ~15 lines shell + 1 settings entry | SessionStart stdout/`additionalContext` reach Claude; cap 10,000 chars [P: hooks doc] |
| Review | A weekly `/retro` command (~40 lines): read the candidates, decide each one with the user, append ledger rows, make the fix. Trigger rule fixed in advance: weekly, or as soon as ≥5 candidates are open. | ~40 lines Markdown | Pre-set triggers; regular review sessions [P: SRE ch. 15] |
| Optional, later | One async PostToolUseFailure hook appending `{ts, session, cwd, tool, shape, error[:120]}` to `~/.claude/logs/failures.jsonl`, in the style of `skill-telemetry.sh`. Only if the transcript format breaks the miner. | ~20 lines | PostToolUseFailure input has `tool_name`, `tool_input`, `error` [P: hooks doc]; async hooks don't block [P] |

Total: about 300 new lines and 2 settings entries.

Also recommended (inference):
- **Disable the hookify plugin** until a project needs one of its rules. It is enabled [P: settings extract] with 0 rule files on disk [P: `fd` in fetch-log]. While enabled it runs a python3 hook on every PreToolUse, PostToolUse, Stop and UserPromptSubmit [P: `sources/hookify-hooks.json`]. Cost per call not measured [U].
- **Give `skill-usage.jsonl` a reader or drop it.** It has 18 rows since 2026-09-29, and no file in dotclaude or assay reads it except earlier research notes [P: `rg` in this run]. A small instance of "collected, not used" (inference).
- **First candidate, already at three strikes:** text extraction from fetched sources is re-written per run. Examples: `2026-10-04-research-scheme/scripts/totext.sh`, this run's `scripts/totext.py`, and `pdftotext` called ad hoc in 23 subagent sessions [P: `scripts/mine_transcripts.out.md`, subagent shape table]. Candidate fix: a `bin/totext` in assay, or a `--text` option on `bin/fetch-url`. Add to TASKS.md; not done here (write scope).

## Comparison of capture options

| Option | Catches | Misses | Cost | Evidence |
|---|---|---|---|---|
| Model records ("be aware and record"), incl. built-in auto memory | Intent and "why"; wrong approaches that didn't error; user preferences | Whatever it doesn't notice. Auto memory skips "debugging fixes" by design [P: memory doc]. Instructions decay within a session [S: context-decay]. A side task with no deadline gets low priority [P: IG-12-012 p. 20, analogous]. Auto memory is off here [P: settings extract]; 3 of 52 memory dirs are non-empty [P: local count]. | Tokens every session; no run-time hook | memory doc [P] |
| Hook capture (PostToolUseFailure / Stop / UserPromptSubmit) | Each tool failure in real time, with structured `error`; can regex user prompts as they arrive | Validation rejections fire neither PreToolUse nor PostToolUseFailure [P: hooks doc]. Successful but wrong actions. History before install. | A process per event; a second log that duplicates the transcript | hooks doc [P] |
| Transcript mining (proposed) | Everything recorded: tool errors, `is_error`, denials by kind, interruptions, all commands, user prompts; full history from day one | Real-time reaction. "Why". Its format is undocumented and may change [U]. Transcripts are deleted after `cleanupPeriodDays` (default 30) [P: hooks doc]. Lags the live turn [P: hooks doc, `transcript_path` written asynchronously]. | 6 s per full scan [P: local run]; 0 at run time | this run |
| hookify `/hookify` + conversation-analyzer | Corrections and frustration in the **current** conversation only [P: `sources/hookify-hookify.md`, `sources/hookify-conversation-analyzer.md`]; outputs warn/block regex rules | Anything across sessions; no counting, no log, no review. Rules are per-project only: `.claude/hookify.*.local.md` relative to cwd [P: `sources/hookify-config_loader.py`]. Manual trigger. | Hooks on every tool call while enabled [P: `sources/hookify-hooks.json`] | plugin files [P] |

Inference: hookify is a **promotion target** (a format for warn/block rules), not a feedback loop. Its analyzer could serve as the `/retro` reviewer's prompt for user corrections, if it read the miner's output instead of the current conversation.

## Measured local data

From `scripts/mine_transcripts.py --until 2026-10-04` [P: `scripts/mine_transcripts.out.md`]. Aggregates only. Main sessions = top-level `~/.claude/projects/*/*.jsonl`; subagent files are counted separately.

| Metric | Main sessions | Subagent sidechains |
|---|---|---|
| Sessions / projects / dates | 236 / 102 / 2026-08-26 .. 2026-10-04 (no data 09-08 .. 09-28) | 128 / 8 / 2026-08-31 .. 2026-10-04 |
| Human prompts; prompts starting with a correction marker | 825; 20 (2.4%) | 127; 0 |
| Interruptions (`[Request interrupted`) | 45 | 6 |
| Permission denials | user-rejected 37, automode-unavailable 23, automode-blocked 17, permission-rule 2 | 0 |
| Tool calls; tool results with `is_error` | 8,362; 339 (4.1%) | 2,311; 74 (3.2%) |
| Bash errors | 280 of 6,293 (4.4%) | 40 of 1,319 (3.0%) |
| Highest error rate, tools with ≥10 calls | ExitPlanMode 7/24, AskUserQuestion 5/47, mcp tools 8/90 | WebFetch 24/158 (15.2%) |
| Failed Bash retried with the same shape within 3 calls | 24 | 12 (9 of them `node`) |
| Inline scripts (heredoc / `-c`) in Bash; script files written | 1,128; 169 | 126; 2 |
| Near-duplicate scripts (identifier-set Jaccard ≥0.6) in ≥2 sessions; in ≥3 sessions | 83 clusters; 0 | 2; 1 |
| Most frequent non-trivial pipeline shapes | `python \| tail` (23 sessions), `cat \| python3` (10), `uvx \| tail` (8) | `ls \| mkdir \| cat \| head` (6), `graphify \| head` (5), `fetch-url \| tail \| ls \| file` (4) |

grep→rg switch [P: `scripts/rg_switch.out.txt`], split at the mtime of `~/.claude/CLAUDE.md` (2026-10-02T10:56:48+03:00), which contains "Prefer `rg` over `grep`" and "Prefer `fd` over `find`" [P: `sources/dotclaude-CLAUDE.md`]:

| | Bash calls | grep | rg | find | fd |
|---|---|---|---|---|---|
| Before | 5,192 | 3,953 | 15 | 359 | 0 |
| After | 1,101 | 13 | 1,076 | 10 | 59 |

What the numbers say (inference):
- Errors are rare (about 4% of calls), and most failing shapes occur once or twice, so a per-error log would be mostly noise. Counting across sessions is the filter.
- Repetition shows up at the level of intent and shape (run, then `tail`; fetch, then `pdftotext`, then `rg`), not as identical script bodies across ≥3 sessions (0 such clusters in main sessions). An automated pass can rank candidates; a reviewer has to name the intent. That is the case for a short human or model review step, not fully automatic promotion.
- User corrections are few (≤2.4% of prompts by this regex; a lower bound). Each one is a high-value signal, which supports the lower threshold of 2.
- Positively phrased global rules seem to take effect at once (grep→rg). A rule is a cheap, effective promotion target for preferences. Hooks are for prohibitions and for rules shown not to hold.

## Feeds other TASKS.md items (inference)

`research/TASKS.md` says one logging setup could feed ~~five~~ four items [P: TASKS.md line 19 at commit e940722] (amended 2026-10-06, see Amendments). The miner covers:
- **Approval-prompt budget:** `toolDenialKind` counts are already in the transcript (79 denials in main sessions). Approvals are not logged as a field; they would need the PermissionRequest hook event or a heuristic [U].
- **Model comparison:** `cost-state` entries carry `modelUsage`, `totalCostUSD` and durations, and assistant entries carry `effort` [P: schema keys, local]. Corrective turns per task can be counted the same way corrections are here.
- **Estimates / fan-out sizing:** timestamps and `Agent` tool calls give durations and fan-out per session [P: schema keys]. Not computed here.

One miner with several report modes, not ~~five~~ four loggers (amended 2026-10-06): that fits the single-source rule (inference).

## Method (as run)

- PROTOCOL.md written first, then 6 web fetches with `bin/fetch-url`, all succeeded (`fetch-log.md`). No web searches.
- Local primaries read: hookify plugin (installed version `d182ca456ca0`), dotclaude rules, hook and CLAUDE.md, the extracted keys of `~/.claude/settings.json`, NASA OIG IG-12-012 from the sibling run's `sources/`, and *Refactoring* (1999 epub, ch. 2). Paths and hashes are in fetch-log.md.
- Transcript schema inspected (key names only), then `scripts/mine_transcripts.py` and `scripts/rg_switch.py` written and run. The shape normaliser was revised twice during the run so that quoted arguments, heredoc bodies and redirect targets don't leak into the output. Only the final output is kept.
- Secondary: sibling runs listed under "Relation to earlier runs", cited [S].
- **Selection:** kept official docs for harness mechanics, the SRE chapter and the NASA OIG report for the review failure mode, Fowler for the threshold and the log model. Dropped: third-party "self-improving agent" posts (time budget; the 2026-07 self-improvement note covers them [S]). No A/B trial of designs.

## Lessons (inference)

1. **The transcript is the log; don't build a second one.** Basis: the transcript holds every event [P: local schema]; event sourcing rebuilds views from the log [P: Fowler 2005]. Build a projection (candidates) and a ledger of decisions only.
2. **Count sessions, not calls.** Retries within a session are the agent's own inner loop (24 same-shape retries). The outer loop starts at repetition across sessions [P: measured; rule of three, P: Fowler].
3. **Writing is free; reading is the product.** NASA's managers didn't use LLIS: 12 of 28 never used it, only 6 found it useful [P: IG-12-012 p. 20]. Google treats an unreviewed postmortem as nonexistent [P: SRE ch. 15]. So the design spends its few lines on surfacing and review, not on capture.
4. **Close an item only on evidence.** Count recurrences after the fix date (as the grep→rg table does). Basis: LLIS "Evidence of Recurrence Control Effectiveness" [S]; SRE review asks whether "resulting bug fixes [are] at appropriate priority" [P: SRE ch. 15].
5. **Fix systems, not the agent's attention.** "You can't 'fix' people, but you can fix systems and processes" [P: SRE ch. 15]. Applied: prefer a script or hook to an extra "be careful" line.
6. **Escalate by evidence.** Rule first; hook only if the behaviour recurs after the rule exists. Basis: the rule took effect at once for a preference [P: measured; causation inference]; prohibitions decay [S: context-decay].

## Unverified / caveats

- [U] The transcript JSONL format is not documented on the pages fetched. The miner depends on observed keys (`type`, `message.content[].tool_use / tool_result.is_error`, `toolDenialKind`) and may break on a Claude Code update.
- [U] Causation of the grep→rg switch: the split time is the file's **mtime** (the last change to `~/.claude/CLAUDE.md`), not proven to be when the rg/fd lines were added. git history was not checked (no git commands allowed in this run). Other changes on 2026-10-02 (e.g. hooks, model) could contribute.
- [U] Whether `async: true` works on SessionStart; the proposal avoids depending on it (background refresh inside a sync hook).
- [U] hookify's per-call overhead was not measured.
- Correction detection is a start-of-prompt regex (no/don't/stop/wrong/…). It misses corrections mid-message and counts some non-corrections. Treat 20 as a rough lower bound.
- Near-duplicate script detection (greedy clustering, Jaccard ≥0.6 on identifier sets) is crude; 0 clusters at ≥3 sessions may be an artefact of the method.
- "Interruptions" counts human-turn entries whose text starts with `[Request interrupted`. A first version also counted list-form entries a second time; fixed before the final run (90 → 45 in main sessions).
- No data for 2026-09-08 .. 09-28 (no sessions recorded). Unknown whether that is a usage gap or deleted files [U].
- The scan includes this run's own session up to the time of running.
- The settings docs page rendered without the `cleanupPeriodDays` row; the 30-day default is from the hooks page.
- Thresholds (3 sessions; 2 for corrections; weekly review; ≥5 open) are design choices, not measured optima.

## Reproduce

1. Same model (claude-opus-5-5) or any capable agent. Read `research/CONTRACT.md` and this PROTOCOL.md.
2. Fetch: `bin/fetch-url -o <run>/sources <URL>` for the 6 URLs in fetch-log.md; `python3 scripts/totext.py <run>/sources`.
3. Local: read the hookify files at the paths in INDEX.md (check `~/.claude/plugins/installed_plugins.json` for the active version), the dotclaude files, and `IG-12-012.pdf` (`pdftotext -layout`, PDF pp. 5, 19, 20).
4. Measure:
   - `python3 scripts/mine_transcripts.py --until 2026-10-04 --top 15 > out.md`, then compare with `scripts/mine_transcripts.out.md`. Counts will grow if new sessions exist; `--until` excludes later days but not later files' earlier entries, and transcripts older than `cleanupPeriodDays` may be gone.
   - `python3 scripts/rg_switch.py 2026-10-02T10:56:48+03:00 --until 2026-10-04`, compare with `scripts/rg_switch.out.txt`.
   - `python3 scripts/settings_extract.py`.
5. Same result means: (a) harness capture (mining) is preferred over model capture; (b) the review/surfacing step is the crux; (c) rule of three counted across sessions; (d) one home per rule as stated; (e) measured error rate in the low single-digit percent and few cross-session script duplicates. Exact counts may differ.

## Contract overhead (for the v0.1 trial review)

Run wall clock 14:11 → 14:21 (+03:00), about 10–11 min of tool time; model thinking time between calls not separable. Contract-specific work, estimated: PROTOCOL.md ~1.5 min, fetch-log.md ~2 min (incl. hashing local inputs, one command), sources/INDEX.md ~2 min, the Written-timestamp correction ~0.5 min, check-run <0.1 min: about 6 min, roughly half the run. The lint caught nothing; the one real gap (a hand-typed `Written:` later than the first fetch) was caught by checking mtimes by hand. check-run would have caught it too, but only at the end of the run.

## Deviations

- 2026-10-04T14:12+03:00, PROTOCOL `Written:` timestamp. Planned: the timestamp from `date -Iseconds`. Done: a value was typed by hand (14:12:00), later than the first fetch (14:11:50). Fixed after the first fetch by replacing it with the file's mtime (14:11:46) and an inline correction note in PROTOCOL.md; nothing else in PROTOCOL.md changed. Lesson for the contract: write `Written:` with `$(date -Iseconds)` in the same command that creates the file.
- Planned "settings page" facts came from the hooks/memory pages instead (settings page render lacked the row).
- Planned transcript-mining metric "user corrections" kept, but as a regex lower bound. Added `rg_switch.py` (not planned), because the daily grep/rg table showed a step change.

## Amendments

- **2026-10-06, line 97 count corrected (QA finding).** Was: "one logging setup could feed five items [P: TASKS.md line 19]". Every TASKS.md version on record (commits e940722 and a9d45b6) says "Four open items need logs of real sessions", and the bullets below list four (approval-prompt budget, model comparison, estimates, fan-out sizing). The version this run read was not saved, so "five" can't be checked; the citation now names a commit. The "not five loggers" line below it changed the same way. The verdict is unchanged. Changed by the parent session at the user's request; reviewed by the user the same day.

## Relation to earlier runs

- **Extends** `2026-10-03-proven-legacy-standards` §5.2 (LLIS fields, NPR 7120.6 infusion, `lessons.yaml` idea) [S]. Adds a concrete capture mechanism, a threshold and local data. Agrees that a lesson closes only when the fix lands.
- **Agrees with** `hidden-gems/knowledge-management` ("Measure reuse, not capture") [S] and `hidden-gems/automation-human-factors` (logging doesn't create attention: "people can write down numbers without noticing what they are") [S]. That is why the review is a short scheduled event, not continuous monitoring.
- **Uses** `hidden-gems/cybernetics` (error-controlled regulation needs a model plus feedback) [S], `glp-lab-notebooks` and `double-entry-bookkeeping` (append-only ledger) [S], and `2026-09-29-context-decay` (prohibitions decay; rules re-injected after compaction) [S].
- **Narrows** `2026-07-06-agent-orchestration/self-improvement.md`, which named auto memory as the built-in self-improvement path [S]. Here auto memory is off, and the docs say it skips debugging fixes [P], so it is not the mechanism for this loop.
- **2026-10-04, the user confirmed** that the grep→rg and find→fd lines in `~/.claude/CLAUDE.md` were added deliberately, which fits the 2026-10-02 split in the table. Causation is still unproven, since the date is the file's mtime and not the date the line was added, but a deliberate one-line change followed by a near-total switch is now the most likely reading.
- **2026-10-04, implemented with the user's approval** (in dotclaude, uncommitted). Two deviations from the proposal:
  1. The miner lives in `config/skills/retro/scripts/feedback-mine` (261 lines, `mypy --strict` and ruff clean), not `config/bin/`. dotclaude has no `bin/`, and a skill's `scripts/` folder is the existing pattern (as in `top-repos`).
  2. Pipeline keys use only the stages that do work. Viewers such as tail, head, grep and sleep are dropped, and a pipeline needs at least 2 substantive stages to count. A first pass on the raw shapes gave 42 open candidates, mostly `X | tail` noise; this rule cut them to 26 and surfaced real repeats such as `uvx ruff -> uvx mypy` and `shellcheck -> shfmt`.

  Also built: `feedback/LEDGER.md`, the `/retro` skill (user-invoked only), `config/hooks/feedback-surface.sh` (SessionStart `startup`; about 60 tokens when candidates are open, 0 otherwise), and a `settings.json` SessionStart entry. Everything is linked by `sync.sh`. The user disabled hookify separately.

## QA statement
QA by: claude-opus-5-5 (QA subagent of a Claude Code session), 2026-10-06. Checked: 12 [P] claims (all 7 in Verdict + random 5 others) against sources/.
Result: 11 ok / 0 wrong / 1 not found. Reproduce section followed: no.

- Random 5 picked with `shuf -n 5` (seeded `--random-source=<(yes 20261006)`) from the 49 [P] tags outside the Verdict: lines 35, 44, 49, 82, 97.
- Not found, line 97: "`research/TASKS.md` says one logging setup could feed five items [P: TASKS.md line 19]". TASKS.md has no copy in `sources/`. The live file and both commits (e940722, a9d45b6, 2026-10-04) say at lines 19–20: "Four open items need logs of real sessions: the model comparison, the approval-prompt budget, the fan-out sizing and the estimates". There is no "five" anywhere. The run-time version (before the first commit) can't be recovered, so the claim may have been true then.
- Scope notes (ok, with caveats): lines 18 and 20 cite the run's own `scripts/*.out.*`, not `sources/`. I checked them there: dates 2026-08-26..2026-10-04 and rg_share 0.00 → 0.99 match. Line 18 calls transcripts "append-only"; `mine_transcripts.out.md` shows that tool calls, `is_error`, denials and interruptions are recorded, but nothing in it shows append-only. Line 19 (Fowler ch. 2) was checked in `programming_books/Refactoring Improving the Design of Existing Code.epub`, `ch02.html`, "The Rule of Three", because INDEX.md says the book was not copied. IG-12-012 pp. 5 and 20 were checked in the proven-legacy-standards run's `sources/IG-12-012.pdf`.
