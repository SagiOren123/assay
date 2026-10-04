# arXiv skills/context harvest — 2026-09-29

Status: done

Full-text pass over **all PDFs** in [`arxiv-papers/pdfs/`](../../arxiv-papers/pdfs/) (**791** ledger rows; unique arXiv IDs: 768).

**Status:** research complete; recommendations in [apply-map.md](apply-map.md) **not** applied to catalog/skills/hooks.

## Contents

- [findings.md](findings.md) — deep entries for **56** kept papers (incl. batch supplementary promotions).
- [sources.md](sources.md) — full ledger (`kept` / `rejected` / `extract_failed`).
- [apply-map.md](apply-map.md) — recommended changes by surface.
- `extracts/` — `pdftotext` dumps (gitignored).

## Headline findings

1. **Progressive disclosure is load-bearing** (2609.35692).
2. **Retrieval ≠ activation** (2609.26863) — ~31.5% activation, −74% tokens.
3. **Context policy / reversible compression / memory admissibility** (2609.34649, 2609.26121, TRACE/CORTEX).
4. **Evidence contracts beat soft honesty** (2609.35732, Maat) — and shrink the unaudited LLM surface to certifiable contracts (2609.31687).
5. **Audit the scaffold** (2609.34924); durable ledgers/certificates outlive chat (2609.07204, 2609.34069); don’t replay residual tool consent (2609.33910).

## Counts

| status | PDF rows |
|---|---:|
| kept | 59 |
| rejected | 727 |
| extract_failed | 5 |

## Relation to context-decay

[`../context-decay/`](../2026-09-29-context-decay/) covers instruction adherence / omission vs commission / compaction governance / SkillAxe. This harvest focuses on skills libraries, activation, harnesses, and failure reporting.
