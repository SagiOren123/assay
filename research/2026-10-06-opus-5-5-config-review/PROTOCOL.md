Written: 2026-10-06T12:14:49+03:00

# PROTOCOL: Opus 5.5 config review

Contract: v0.2. Type: literature (plus a local scan of the config). Run by: claude-opus-5-5, plain prompt (this file), inline, no subagents.

## Question (verbatim, research/TASKS.md P2, 2026-10-05)

> **[research] Review the dotclaude config for Opus 5.5.** Question: now that the main model is Opus 5.5, which rules, skills and CLAUDE.md lines in `~/gitClones/dotclaude/config/` (`CLAUDE.md`, `rules/*.md`, `skills/*/SKILL.md`, `agents/`, `hooks/`) should change, and how? Instructions that made up for weaker models may now be dead weight or may backfire (e.g. heavy-handed MUSTs, step-by-step hand-holding, over-eager tool or subagent prompts).

User's start prompt, 2026-10-06: `start @research/TASKS.md p2 "[research] Review the dotclaude config for Opus 5.5."`, then "go" after the readback.

## Planned sources, in this order

1. Anthropic official docs: the Opus 5.5 prompting guide / prompting best practices for the current models, any migration guide to Opus 5.5; Claude Code docs on memory (CLAUDE.md), skills, subagents, settings, output styles.
2. First-party dev posts: Anthropic engineering blog (agent skills, context engineering, Claude Code best practices); Claude Code release notes / changelog.
3. Video (secondary, [S] at best): Better Stack, "You're Prompting Opus 5.5 Wrong (Anthropic's Guide to Mastering Opus 5.5)", https://youtu.be/5TNXByrtHc4. Used only to find claims; each traced to (1) or marked [U].
4. Earlier runs in this repo (reuse): `2026-10-04-scaffold-fading-py-rules`, `2026-10-04-role-persona-prompts`, `2026-10-03-hidden-gems/INTEGRATION.md` row 2.1.
5. Local: dotclaude `config/CLAUDE.md`, `config/rules/*.md`, every `config/skills/*/SKILL.md`, `config/agents/*.md`, `config/hooks/*`; `references/` files only where a scan hit lands. Frozen by commit + path (or copy when uncommitted).

## Search plan

- WebSearch (standard, then extended if thin): "Opus 5.5 prompting best practices site:docs.claude.com OR site:platform.claude.com OR site:anthropic.com"; "Claude Opus 5.5 migration guide"; "Claude Code memory CLAUDE.md docs"; "Claude Code skills best practices"; "Anthropic engineering blog Claude Code best practices"; "Claude Code changelog".
- WebFetch / bin/fetch-url the hits; save copies to `sources/`.
- Video: try a transcript fetch (youtube page / transcript tools); if blocked, log and mark claims [U].
- Local scan with `rg` for guidance-relevant patterns: capitalised MUST/NEVER/ALWAYS/IMPORTANT/CRITICAL, "you must", step lists, "always use"/"proactively"/"use PROACTIVELY", subagent/tool push wording, role lines ("You are", "senior engineer", "expert"), emphasis (bold caps, "!!").

## Inclusion / exclusion

- Include: guidance from Anthropic about prompting Opus 5.5 (or "Claude 5 models" / current models where it names Opus 5.5 or applies to it), about Claude Code config files, and about over-instruction / emphasis / tool-eagerness. Include config lines that match a guidance point.
- Exclude: third-party prompting blogs other than the named video; guidance only for older models unless the current guide restates it; skills that are plugin-owned (not in dotclaude) — noted, not reviewed.
- A suggested change counts only if it names a guidance point with its source tier and the exact config line (file + quote).

## Output

README with verdict, a table in the `2026-10-03-hidden-gems/INTEGRATION.md` format (guidance + source, config line now, suggested change, check, decision column left empty). Nothing applied to dotclaude.
