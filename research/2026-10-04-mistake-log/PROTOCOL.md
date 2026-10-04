# Protocol: automatic mistake and repetition log

Written: 2026-10-04T14:11:46+03:00
<!-- Correction 2026-10-04T14:12+03:00 (only edit after first fetch): the line originally read "Written: 2026-10-04T14:12:00+03:00", a value typed by hand, not taken from `date -Iseconds`, and later than the first fetch (14:11:50). Replaced with the file's mtime from `stat` (14:11:46.58), which precedes the first fetch. No other text changed. See README Deviations. -->

Run by: claude-opus-5-5 (subagent, spawned by a parent Claude Code session), plain prompt from the parent (summarised below; the question is verbatim).
Contract: v0.1 (first trial run under it). Type: mixed (literature + local measurement; not an A/B trial, so Part C does not apply).

## Question (verbatim from the prompt)

How should this user's Claude Code setup automatically record agent mistakes and repeatedly re-written commands/scripts, and turn repeats into a rule, script or hook — a negative feedback loop that is actually read and acted on, not just written? Sub-questions:
1. Capture: by the model ("be aware and record") or by a hook/harness (PostToolUse/Stop hooks, mining transcripts in ~/.claude/projects/*.jsonl)? What does each catch and miss?
2. Where the rule lives: global rule (~/.claude/CLAUDE.md or the user's rules files, which come from /home/sagi/gitClones/dotclaude/config/rules/) vs a project's root CLAUDE.md — one home, per the user's single-source-of-truth rule (read /home/sagi/gitClones/dotclaude/config/rules/single-source-of-truth.md).
3. Promotion threshold: when does a repeated entry become a script/rule/hook (e.g. rule of three)?
4. Keeping it read: how to avoid the NASA LLIS failure (collected, not used) — e.g. surfacing at session start, periodic review, automatic promotion.
5. Existing tools to compare: the hookify plugin (find it under ~/.claude/plugins or similar; its conversation-analyzer agent and rule format), Claude Code's own memory features, and anything relevant in the user's dotclaude repo.

Source task: `research/TASKS.md`, P1 item "Automatic mistake and repetition log (a negative feedback loop)".

## Constraints from the prompt

- Write only inside this run folder. No edits to repo files outside it, Claude config, settings, hooks, rules, skills. No git commands. Design is proposed, not installed.
- Transcript mining reports aggregate counts only; no transcript content, secrets or personal text; at most short command shapes with paths/args redacted.

## Planned sources

Primary, fetched with `bin/fetch-url -o sources/`:
1. Claude Code docs: hooks reference (events incl. PostToolUse, PostToolUseFailure if present, Stop, SessionStart, UserPromptSubmit; input JSON incl. `transcript_path`; SessionStart `additionalContext`), memory page (CLAUDE.md loading order, imports, auto memory), settings page. URLs under https://code.claude.com/docs/en/ (fallback docs.anthropic.com/en/docs/claude-code/).
2. Google SRE book, ch. 15 "Postmortem Culture: Learning from Failure" (https://sre.google/sre-book/postmortem-culture/).
3. Fowler, "Event Sourcing" bliki/article (https://martinfowler.com/eaaDev/EventSourcing.html; bliki variant if it exists).
4. Local book: `programming_books/Refactoring Improving the Design of Existing Code.epub` — rule of three (ch. 2). Path + sha256 in fetch-log; short quotes only; not copied.
5. NASA OIG IG-12-012, read from `research/2026-10-03-proven-legacy-standards/sources/` (local, [P] with page).
6. Hookify plugin files under ~/.claude/plugins (local; primary for what it does).
7. User's dotclaude repo rules/hooks (local), user's ~/.claude/settings.json (read only, to know which hooks exist).

Secondary (cite [S] via run): sibling runs proven-legacy-standards, hidden-gems/{cybernetics, automation-human-factors, glp-lab-notebooks, double-entry-bookkeeping, knowledge-management}, 2026-09-29-context-decay, 2026-07-06-agent-orchestration/self-improvement.md.

## Search plan

- Prefer typed canonical URLs. If a URL fails, WebSearch for the page title + site, log the query verbatim.
- Local discovery with `fd`/`rg` (hookify path, dotclaude hooks), log paths read with mtime or sha256.

## Local measurement plan

- Inspect JSONL schema first (key names only, on a few lines).
- Script `scripts/mine_transcripts.py` (python stdlib): over ~/.claude/projects/*/*.jsonl, count sessions, projects, date range; tool calls by tool; tool errors (`is_error` tool_result); Bash commands normalised to a shape (first 1–2 tokens, paths/args redacted) and their repeat counts across sessions; failed-then-retried Bash (same shape within next N calls after an error); user interruptions ("[Request interrupted"), user correction markers (messages from the user starting with/containing no/don't/wrong/stop — counts only); permission denials if detectable.
- Output: aggregate JSON/markdown table, no raw content.

## Inclusion / exclusion

- Include: official Claude Code docs for hook/memory mechanics (only primary for harness behaviour); classic sources named above for the principles; local files for what the user's setup actually does.
- Exclude: blog posts / third-party "self-improving agent" repos unless needed to fill a gap (time budget); no A/B trial of designs in this run (proposal only).
- Claims about Claude Code behaviour not found in the saved docs are marked [U].
