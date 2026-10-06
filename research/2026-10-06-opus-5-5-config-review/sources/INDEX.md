# Sources

All web sources accessed 2026-10-06 (times in `../fetch-log.md`). Docs pages were fetched as Markdown (`<url>.md`). Local config is frozen by commit: dotclaude `87e7a3cd42e459a19775565eb9eb99004f025829` (`git status` clean at the time of the scan).

## Anthropic docs and posts (primary)

| File | URL | Accessed | What it is | Main points | Backs |
|---|---|---|---|---|---|
| `prompting-claude-opus-5-5.md` | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 | 2026-10-06 | Prompting guide for Opus 5.5 (current) | Opus 5 prompts still a reasonable start (l.9); effort is the main thinking control, default `medium` (l.38–44); unattended runs stop to report, name the stops (l.57–75); remove "think carefully" lines (l.123–125); progress updates (l.87–101) | rows S1, S2, K3, K4, K5 |
| `prompting-claude-opus-5.md` | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 | 2026-10-06 | Prompting guide for Opus 5, which the 5.5 guide says still applies | Longer responses, prompt for conciseness (l.23–39); longer written files (l.51–57); remove verification instructions, scope prompt (l.59–67); subagent damping + caps (l.69–77); "only report high-severity" lowers recall (l.16); 1M context, consistent instruction following (l.19); no re-check instructions (l.79–81); no reasoning-in-response (l.105–107) | rows S1, S2, S4, S5, S6, S7, S8 |
| `claude-prompting-best-practices.md` | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | 2026-10-06 | General prompting guide, all current models | Give the reason behind an instruction (l.60–78); give a role (l.103); dial back aggressive "CRITICAL: You MUST" language (l.490); remove "If in doubt, use [tool]" (l.529); subagent overuse for exploration (l.917–934); overeagerness sample (l.953–977); tune anti-laziness prompting (l.1083) | rows S4, S9, S10, K-rows |
| `migration-guide.md` | https://platform.claude.com/docs/en/models/opus-5-5/migration-guide | 2026-10-06 | Migration guide to Opus 5.5 | API-side changes; prompt side defers to the prompting guide (l.1157–1160: "Re-evaluate model-specific prompt instructions"); remove forced progress scaffolding (l.1520) | Method (scope of the guide) |
| `whats-new-opus-5-5.md` | https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5 | 2026-10-06 | What's new page | Thinking always on; default effort `medium` (l.15, l.81); more thinking per turn at a level (l.82) | row K4 |
| `effort.md` | https://platform.claude.com/docs/en/build-with-claude/effort | 2026-10-06 | Effort parameter page | Effort levels and recommendations per model | row K4 (context only) |
| `memory.md` | https://code.claude.com/docs/en/memory | 2026-10-06 | Claude Code docs: CLAUDE.md and rules | Instructions are context, not enforced config; specific + concise → followed more consistently (l.24); target under 200 lines per CLAUDE.md (l.88); rules load every session (l.171) | row K6 |
| `cc-best-practices.md` | https://code.claude.com/docs/en/best-practices | 2026-10-06 | Claude Code best practices | "Would removing this cause Claude to make mistakes?" (l.174); emphasis on one line only (l.188); prune, test by observing behavior (l.186, l.562–563); performance degrades as context fills (l.23) | rows S5, S9, K6 |
| `skills.md` | https://code.claude.com/docs/en/skills | 2026-10-06 | Claude Code docs: skills | Body is a recurring token cost; "State what to do rather than narrating how or why" (l.355); SKILL.md under 500 lines (l.518) | row S10 |
| `skill-authoring-best-practices.md` | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | 2026-10-06 | Skill authoring best practices | Concise is key (l.13–59); match specificity to fragility (l.63–131) | row S10 (context) |
| `sub-agents.md` | https://code.claude.com/docs/en/sub-agents | 2026-10-06 | Claude Code docs: subagents | Use a subagent when a side task would flood context (l.9); descriptions cost context (l.27); example description "Use proactively after code changes" (l.191) | row S8 |
| `output-styles.md` | https://code.claude.com/docs/en/output-styles | 2026-10-06 | Claude Code docs: output styles | Built-in Proactive, Concise, Explanatory, Learning styles (l.32–75); Concise: first sentence states the result, no lead-in, narration or recap (l.51–53); Learning adds Insight blocks and asks the user to write code (l.75) | row S3 |
| `getting-the-most-out-of-opus-5-5.html` (+ `.txt` extract) | https://claude.dev/blog/getting-the-most-out-of-opus-5-5/ | 2026-10-06 | claude.dev playbook, Addy Osmani, published 2026-09-22, reviewed by Molly Vorwerck. First-party developer post; the source the video draws on | Say what done looks like; delete "think carefully"; CLAUDE.md stop/keep-going rule (FIG B); split big audits across subagents and check each one's evidence (FIG C); task list in a file; read "needs from you" first, optional "Blocked on me, Changed, Found"; review prompt "List only problems you'd block the merge for"; mark what couldn't be confirmed | rows S1, S2, S5, S6, K1–K3, K5, K7 |

## Secondary

| File | URL | Accessed | What it is | Main points | Backs |
|---|---|---|---|---|---|
| `video-5TNXByrtHc4.en.vtt` (+ `video-5TNXByrtHc4.transcript.txt`, deduplicated text) | https://youtu.be/5TNXByrtHc4 | 2026-10-06 | Better Stack, "You're Prompting Opus 5.5 Wrong (Anthropic's Guide to Mastering Opus 5.5)", YouTube auto-subtitles (en) | Walks through the claude.dev playbook; adds two presenter opinions (separate context makes subagents "a bit smarter"; prefers a reviewer from another model family) | Method: claim tracing table |

## Local (frozen by commit)

| File | URL | Accessed | What it is | Main points | Backs |
|---|---|---|---|---|---|
| dotclaude rules | `87e7a3cd42e459a19775565eb9eb99004f025829:config/rules/engineering-discipline.md` | 2026-10-06 | Global rule, always loaded | §1 "If uncertain, ask", "If something is unclear, stop", readback "wait for go"; §4 success criteria "Loop until verified" | rows S1, K1 |
| | `87e7a3cd42e459a19775565eb9eb99004f025829:config/rules/information-report.md` | 2026-10-06 | Global rule, always loaded | "Cut the wrap-up — no closing summary"; governs chat only | rows S2, S3 |
| | `87e7a3cd42e459a19775565eb9eb99004f025829:config/rules/delegation.md` | 2026-10-06 | Global rule, always loaded | Brief with budget; readback; `Result:` hand-back; relaunch limit; check before relaying | rows K2, K3 |
| dotclaude CLAUDE.md | `87e7a3cd42e459a19775565eb9eb99004f025829:config/CLAUDE.md` | 2026-10-06 | Global CLAUDE.md (symlinked as `~/.claude/CLAUDE.md`) | codegraph block: "reach for it BEFORE grep/find" | row S9 |
| dotclaude skills | `87e7a3cd42e459a19775565eb9eb99004f025829:config/skills/` (`verify`, `decision-review`, `improve-codebase-architecture`, `grilling`, `static-performance`, `thermo-nuclear-code-quality-review`, `to-spec`, `ask-matt`, `clean-code`) | 2026-10-06 | Skill files cited in the table | quoted per row | rows S4–S8, S11–S12 |
| scan output | `../scripts/scan-output.tsv` | 2026-10-06 | Output of `scripts/scan-config.sh` over the commit above | 71 lexical hits by guidance pattern | Evidence: scan counts |
| skill telemetry | `../scripts/skill-counts.out` (from `~/.claude/logs/skill-usage.jsonl`, sha256 prefix c2538c6bde023cbb) | 2026-10-06 | Skill invocation log, 2026-09-29 to 2026-10-06 | `verify` 7 of 30 calls; args: 3 commit/uncommitted, 1 staged, 3 neither (amended A2) | row S4 |
