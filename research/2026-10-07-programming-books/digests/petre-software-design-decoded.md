# Digest: Petre & van der Hoek, Software Design Decoded

- **Identity:** Marian Petre and André van der Hoek, illustrations by Yen Quach, *Software Design Decoded: 66 Ways Experts Think*, The MIT Press, © 2016, ISBN 978-0-262-03518-7 [P] (pdf p4–5). File `sources/petre-software-design-decoded.pdf`, 185 PDF pages.
- **Pages read:** pdf p1–185, all.
- **Citation note:** the book has 66 numbered one-paragraph items, each on its own page with an illustration. Cited by item number + pdf page.
- **Evidence type overall:** distilled from empirical research. The preface says each item "can be traced back to academic literature that documents expert behavior and ... has been confirmed to us time and again by those working in the field" [P] (pdf p8–9). The book itself prints no per-item citations. The only sources are for the illustrations (pdf p14–16), including van der Hoek & Petre (eds.), *Software Designers in Action* (2013) [S via book]. So the items are research-backed claims whose evidence is not in this book (Inference). Items are observations of what experts do, not prescriptions.

## Patterns and guidelines

| # | Item | What it says | Where | Evidence type |
|---|---|---|---|---|
| D1 | Simple solutions; simpler problems first (1, 2) | Keep searching for simpler solutions "even after they have a solution in hand"; solve a simpler problem with the same core issue first [P]. | items 1–2, pdf p20, p22 | research-derived observation |
| D2 | Don't overgeneralize (4) | Generalize for reuse only when the practical constraints of the context call for it [P]. | item 4, pdf p26 | observation |
| D3 | Reach out sooner (8, 9) | Contact outside experts early: "sooner is better"; check with collaborators continually to spot divergence [P]. | items 8–9, pdf p36, p38 | observation |
| D4 | Users' needs over requests (10) | "Experts look beyond what users ask for, to what users actually need." [P] | item 10, pdf p40 | observation |
| D5 | Agree to disagree and proceed (12) | Prolonged haggling is counterproductive; more design work will settle the disagreement [P]. | item 12, pdf p44 | observation |
| D6 | Reuse known solutions (13) | Borrow rather than build, after checking that the solution fits this context [P]. | item 13, pdf p48 | observation |
| D7 | Reshape the problem (20) | Step back from the stated problem; reconsider "what the problem is" [P]. | item 20, pdf p64 | observation |
| D8 | Keep options open; provisional decisions (30, 31) | Don't make a decision before it's needed; "keep track of which decisions are firm and which are provisional, as well as the conditions under which the decisions are made" [P]. | items 30–31, pdf p88, p90 | observation |
| D9 | Error as opportunity (32) | Explore the failure and its context; it reveals assumptions, misconceptions and emergent properties [P]. | item 32, pdf p92 | observation |
| D10 | Essence first (37) | Nail the core considerations first and delay designing the periphery [P]. | item 37, pdf p104 | observation |
| D11 | Address knowledge gaps; verify assumptions (38) | "'not knowing' is worse than knowing that something is problematic"; "make every effort to verify whether or not their assumptions hold" [P]. | item 38, pdf p106 | observation |
| D12 | Go as deep as needed (39) | Write code to check performance, or build a model to check a property: "any abstraction they make is eventually put to the test by its transition to code" [P]. | item 39, pdf p108 | observation |
| D13 | Stuck: try the opposite / do something else / know when to stop (40–42) | Switch focus when bogged down; gauge diminishing returns [P]. | items 40–42, pdf p110–114 | observation |
| D14 | Generate alternatives; multiple perspectives (45, 46) | Seek and evaluate alternatives at every level; iterate over human and technical perspectives [P]. | items 45–46, pdf p122–124 | observation |
| D15 | Simulate; examples alongside diagrams (52, 53) | Walk through a design step by step out loud; draw concrete examples next to diagrams [P]. | items 52–53, pdf p138–140 | observation |
| D16 | Play the fool; alert to disconfirming evidence (56, 57) | Pretend ignorance to expose assumptions; "no issue is too small to investigate" [P]. | items 56–57, pdf p146–148 | observation |
| D17 | Curtail digressions; retain orientation (58, 59) | "check regularly where they are and where they are going"; remember decisions made, decisions pending, and why [P]. | items 58–59, pdf p152–154 | observation |
| D18 | Think about what you are not designing (60) | Articulating boundaries shows where you are over- and under-designing [P]. | item 60, pdf p156 | observation |
| D19 | Re-assess the landscape (61) | "They question whether they are still solving the right problem." [P] | item 61, pdf p158 | observation |
| D20 | Not done until delivered and running (64) | Designs aren't done until the code is delivered and running for users [P]. | item 64, pdf p166 | observation |

## Agent candidates (judged against the Candidate test)

| Candidate | Form | Test | Notes |
|---|---|---|---|
| Firm vs provisional decisions (D8, D17) | step in a planning skill | "a multi-step task makes design decisions before all facts are in" / mark each decision firm or provisional, with the condition that would reopen it / partly covered: `wayfinder` keeps "Decisions so far" (l.93) but has no firm/provisional marking | Single source and weak evidence (research claim, uncited here); recorded, not promoted. |
| Re-assess the problem; curtail digressions (D7, D17, D19) | strengthens C9 and C23 | — | Same as Kanat K22 "What problem are you trying to solve?" |
| Verify assumptions; play the fool (D11, D16) | covered | engineering-discipline §1 ("State your assumptions"; "what else could explain this?") | — |
| What you are not designing (D18) | covered | `to-spec` Out of Scope (l.67), `wayfinder` (l.50, l.95), delegation.md (l.5) | — |
| Not done until running (D20) | strengthens C27 | — | — |

## Disagreements recorded

- **Generality:** D2 balances reuse against immediate needs. That is between Ousterhout's "somewhat general-purpose" modules and Kanat's "only as generic as you know you need".
- **Disagreement:** D5 says proceed and let more design settle it. Martin/Beck (Coder Ch 9) say get data or flip a coin with abandonment criteria. These are compatible: both avoid prolonged arguing (Inference).

## Exemplar trace

- No Pocock-derived skill cites this book. `wayfinder`'s "Decisions so far" and out-of-scope sections match D8 and D18 in idea (Inference).

## Aged badly or does not transfer (Inference)

- Mostly team and whiteboard practice (sketching, keeping sketches, playing, meetings). The agent-relevant items are the reflective ones: D8, D11, D17–D19.
- With no evidence printed, these are claims to check against the cited literature before relying on them (see the MISSING_SOURCES entry).

## Side questions

- **Q4:** D4 (look past requests to needs), D19 (still solving the right problem?), D20 [P]; no use cases or goal levels.
- **Q1–Q3, Q5–Q8:** not stated in the source.

## INDEX.md check

Row "`Software-design-decoded-66-ways-experts-think.pdf`": "Petre, van der Hoek & Quach, *Software Design Decoded* | 185 | 66 short observations of how expert designers work | `cognitive-apprenticeship` (expert behaviour)":
- content and 185 pages confirmed [P] (pdfinfo)
- could add: MIT Press 2016; the evidence is in the authors' research, not in this book
