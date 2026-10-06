# QA: 2026-10-06-software-factories

QA by: Cursor, Grok 4.7, 2026-10-06 15:46 IDT
README sha256: f5e44006b3086f10
Checked: 22 claims on README lines 18, 21, 22, 23, 24, 25, 50, 65, 110, 129, 168, 185

| ID | Claim (short, ≤ 15 words) | Cited source | Verdict | Quote from source (verbatim) | Location |
|---|---|---|---|---|---|
| 18.1 | 2003 factory innovates by integrating existing ideas | sources/greenfield-short-2003-oopsla-companion.pdf p. 12 | ok | "The innovation lies in integrating these ideas into" | sources/greenfield-short-2003-oopsla-companion.txt:830 |
| 18.2 | Evolutionary Coding Tasks have an automatically measurable objective | sources/pavlenko-2026-ai-software-factory-data-systems-2609.36323v1.pdf p. 1 | ok | "coding problems for which we can define an automatically mea-" | sources/pavlenko-2026-ai-software-factory-data-systems-2609.36323v1.txt:73 |
| 21.1 | Spotify: next constraint is ability to verify change | sources/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity.txt l.31 | ok | "AI increased the capacity to produce change. The next constraint became our ability to verify it." | sources/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity.txt:31 |
| 22.1 | Microsoft: 10× coding gain is modest; review is a bottleneck | sources/pavlenko-2026-ai-software-factory-data-systems-2609.36323v1.pdf p. 1–2 | ok | "Reviewing remains a critical and increasingly costly bottleneck" | sources/pavlenko-2026-ai-software-factory-data-systems-2609.36323v1.txt:130 |
| 23.1 | Stripe: developer attention constrained, and human review kept | sources/minions-stripes-one-shot-end-to-end-coding-agents.body.txt l.10 | overstated | "one of our most constrained resources is developer attention" | sources/minions-stripes-one-shot-end-to-end-coding-agents.body.txt:10 |
| 24.1 | StrongDM: no human code review; human moves to intent and harness | sources/factory.strongdm.ai.txt l.5–6; sources/the-strongdm-software-factory-building-software-with-ai.txt l.45 | overstated | "Humans define intent: what the system should do, the scenarios it needs to handle" | sources/the-strongdm-software-factory-building-software-with-ai.txt:45 |
| 25.1 | DORA: instability still increases while throughput rises | sources/dora-2025-state-of-ai-assisted-software-development.pdf p. 4 | ok | "AI adoption now improves" | sources/dora-2025-state-of-ai-assisted-software-development.txt:83 |
| 25.2 | DORA: more change without guardrails could raise verification cost | sources/dora-2025-state-of-ai-assisted-software-development.pdf p. 40 | ok | "could increase verification" | sources/dora-2025-state-of-ai-assisted-software-development.txt:2133 |
| 50.1 | Hitachi Software Works (1969) was the first software factory | sources/cusumano-1991-software-factory-encyclopedia-JP-WP-91-10.pdf PDF p. 6 | ok | "By founding its Software Works in 1969, Hitachi was the first company in the" | sources/cusumano-1991-software-factory-encyclopedia-JP-WP-91-10.txt:250 |
| 50.2 | Hitachi reuse system failed; reviews independent; tools came later | sources/cusumano-1991-software-factory-encyclopedia-JP-WP-91-10.pdf PDF p. 7 | ok | "control system\" for reusability failed, because of the lack of knowledge about how to" | sources/cusumano-1991-software-factory-encyclopedia-JP-WP-91-10.txt:283 |
| 65.1 | Factory captures family knowledge and has a product-line cost trade-off | sources/greenfield-short-2003-oopsla-companion.pdf p. 2 | ok | "exhibit the classical cost-benefit trade-off seen in product lines" | sources/greenfield-short-2003-oopsla-companion.txt:113 |
| 110.1 | Stripe bottleneck as stated: developer attention | sources/minions-stripes-one-shot-end-to-end-coding-agents.body.txt l.10 | ok | "one of our most constrained resources is developer attention" | sources/minions-stripes-one-shot-end-to-end-coding-agents.body.txt:10 |
| 110.2 | Jun 2026: 76% more PRs; bottleneck moves to decision-making | sources/code-with-claude-coding-is-no-longer-the-constraint.txt l.51 | ok | "the bottleneck moves from coding to decision-making" | sources/code-with-claude-coding-is-no-longer-the-constraint.txt:51 |
| 110.3 | Sep 2026: next constraint became ability to verify | sources/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity.txt l.31 | ok | "The next constraint became our ability to verify it." | sources/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity.txt:31 |
| 110.4 | Honk 2: prompt writing still flying mostly by intuition | sources/context-engineering-background-coding-agents-part-2.txt l.74 | ok | "still flying mostly by intuition" | sources/context-engineering-background-coding-agents-part-2.txt:74 |
| 110.5 | StrongDM: tokens are the fuel; $1,000 per engineer | sources/factory.strongdm.ai.txt l.8; sources/principles.md l.7 | ok | "$1,000 on tokens today per human engineer" | sources/factory.strongdm.ai.txt:8 |
| 129.1 | DORA p. 4: throughput up, instability up, systems not adapted | sources/dora-2025-state-of-ai-assisted-software-development.pdf p. 4 | ok | "However, it still increases" | sources/dora-2025-state-of-ai-assisted-software-development.txt:86 |
| 129.2 | DORA p. 39 and p. 41 repeat the instability increase | sources/dora-2025-state-of-ai-assisted-software-development.pdf p. 39, p. 41 | ok | "not only fails to fix instability," | sources/dora-2025-state-of-ai-assisted-software-development.txt:2209 |
| 129.3 | DORA p. 42: product performance improves | sources/dora-2025-state-of-ai-assisted-software-development.pdf p. 42 | overstated | "improved product performance." | sources/dora-2025-state-of-ai-assisted-software-development.txt:2229 |
| 168.1 | At af568be, 40 runs + 1 group in review, 19 done | scripts/review-queue.out.txt | ok | "40 review" | scripts/review-queue.out.txt:3 |
| 168.2 | TASKS.md: 15 runs in review, none with a QA statement | af568be:research/TASKS.md | ok | "15 runs in `review`, none with a QA statement" | af568be:research/TASKS.md:76 |
| 185.1 | Sep 2026: an automated dependency upgrade failed in production | sources/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity.txt l.12 | ok | "an automated dependency upgrade passed our checks, but still failed in production" | sources/ai-changed-how-spotify-builds-what-we-learned-and-fixed-about-quality-at-higher-velocity.txt:12 |

Totals: ok 19 · overstated 3 · wrong 0 · not found 0 · not checkable 0

Scope: yes — (a) answered: mostly reassembly, new part is the worker. (b) answered: worker is cheap, parallel, natural-language, variable, and games checks; effort moves to hidden verification and to intent. (c) answered: bottleneck moves to verification capacity and specifying intent; human review named in 2 of 4 cases.

Notes: 23.1 — "keeps human review" is not on cited l.10; same file l.8 says "while they're human-reviewed". 24.1 — "Code must not be reviewed by humans" is home l.6, and blog l.45 has "Humans define intent"; "validation harness" is not in either cited passage (agents validate; principles.md:7 has the harness phrase). 129.3 — p. 42 finding is "performance has shifted from" / "neutral to positive" (txt:2233, txt:2235); "improved product performance." sits in a "may" sentence (txt:2224–2229). 18.2 — "measurable" is hyphenated "mea-" / "surable objective" (txt:73–74). 168.2 is the commit-cited quote required by the QA brief, not a separate [P] marker.

## Draft A4 statement
QA by: Cursor, Grok 4.7, 2026-10-06. Checked: 22 [P] claims (all in Verdict + 6 others) against sources/.
Result: 19 ok / 3 wrong / 0 not found (overstated counted as wrong). Reproduce section followed: no (run outside a group folder; reproduction not required), outcome: —.
Scope: the verdict answers the PROTOCOL.md question as asked: yes — (a) reassembly vs new paradigm, (b) what changes with an agent worker, and (c) where the bottleneck moves are all answered in the Verdict.
