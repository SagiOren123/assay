# Review task for Cursor: read the research contract cold

You are an outside reviewer of `research/CONTRACT.md` (v0.2). You did not write it, and you have none of the context of the sessions that did. That is the point: find what a careful newcomer would misread, find stuck, or find contradicted by the tool that enforces it. Do not judge whether the rules are wise, and do not propose new rules.

Repo root: `/home/sagi/gitClones/assay`.

## Read only these

1. `research/CONTRACT.md`: the contract, all of it.
2. `bin/check-run`: the Python lint that enforces part of it (read the code, not only `--help`).
3. One example run, for reference only: `research/2026-10-04-state-machine-mindset/` (README.md, PROTOCOL.md, fetch-log.md). Use it to test whether a rule can be followed; do not review the run.

Do not read other files in `research/2026-10-04-research-scheme/`, the TASKS file, or chat history. Context from them would defeat the review.

## Rules

- **Write only** the result file named below. Edit nothing else. No git commands, no web access.
- You may run `bin/check-run research/2026-10-04-state-machine-mindset` and `bin/check-run --help` to see what the lint does.
- **Every finding quotes the contract verbatim** with its line number. No quote → not a finding.
- Be strict and concrete. "Could be clearer" is not a finding; "a reader could do X or Y here, and they differ in this way" is.
- Zero findings in a section is a valid result. Do not pad.

## Three questions

### Q1. Two readings
List every sentence that two careful readers could apply differently. For each: the quote, reading A, reading B, and what would happen differently in a real run under each. Typical spots: what "it", "this" or "so" refers to; the scope of "only", "every" or "never"; which section a reference means; a term used before or without a definition.

### Q2. Contract vs lint
List every place where `research/CONTRACT.md` and `bin/check-run` disagree:
- the contract says the lint checks something it does not check, or the reverse;
- a value set differs (Status values, skippable element names, the version);
- a run that follows the contract exactly would fail the lint, or a run that breaks a Part A rule would pass it.

For each: the contract quote, the code line (`bin/check-run:<n>`) and what it does, and a concrete example run or README line that shows the mismatch.

### Q3. Can't follow without asking
Pretend you are starting a new research run tomorrow with only this contract. List every rule you could not carry out without asking someone: a missing step, an undefined term, a file or format named but not described, or two rules that conflict. For each: the quote and the question you would have to ask.

## Output format (exactly this)

File: `research/2026-10-04-research-scheme/qa/contract-v0.2-outside-review.md`

```
# Outside review: research/CONTRACT.md v0.2

Reviewed by: <tool + model name>, <date and time>
Read: CONTRACT.md, bin/check-run, 2026-10-04-state-machine-mindset (reference only)

## Q1. Two readings
| # | line | quote | reading A | reading B | what differs in practice |

## Q2. Contract vs lint
| # | contract line | quote | bin/check-run line | what the code does | example |

## Q3. Can't follow without asking
| # | line | quote | question you would ask |

## Summary
Counts: Q1 <n>, Q2 <n>, Q3 <n>. The three findings that matter most, one line each.
Not checked: <anything you skipped and why>.
```

Stop when the file is written.
