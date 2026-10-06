# Protocol: widely used patterns not yet covered

Written: 2026-10-04T21:14:14+03:00

Run by: grok-4.7, in this session, via the research skill (SKILL.md sha256 5e4071be2e02841928e9bc72adbc034aa6cabafcedd8723da869915226f53878).
Contract: v0.1. Type: literature. Not a trial, so Part C does not apply.

## Question (verbatim from research/TASKS.md, P3)

Research each one: where it came from, the primary source, and what it means for agent work. They could be batched into one or two runs. Event sourcing (Fowler 2005), blameless postmortems (SRE ch. 15) and the rule of three (*Refactoring* ch. 2) were already read as primary sources in `2026-10-04-mistake-log`; reuse those rather than redoing them.

The nine patterns, as listed in that item (suggested from memory [U] on 2026-10-04, not yet checked):

- Erlang/OTP supervision trees and "let it crash" (Armstrong's thesis, 2003). A supervisor restarts a failed worker instead of the worker handling every error itself. Use: orchestrating agents.
- Idempotency, retries with backoff, and sagas (Garcia-Molina & Salem 1987). Sagas undo earlier steps when a multi-step job fails partway. Use: agent actions with side effects.
- Event sourcing and append-only logs. Use: storage for the mistake log and audit trails.
- Design by contract (Meyer, Eiffel). Preconditions, postconditions and invariants on functions. Use: a cheaper relative of `formal-methods-revival`.
- Blameless postmortems (Google SRE book). A modern descendant of the AAR. Use: a template for the mistake log.
- OODA loop (Boyd). Observe, orient, decide, act. Use: compare with the agent's own loop.
- Rule of three (Roberts, via Fowler's *Refactoring*). Wait for the third repeat before scripting or abstracting. Use: the trigger for the repetition log.
- Backpressure and circuit breakers (Nygard, *Release It!*). A downstream service slows or stops callers before it is overloaded. Use: rate limits and fan-out; continues `queueing-littles-law`.
- Crash-only software (Candea & Fox, HotOS 2003). Use: agent and session recovery.

Source task: `research/TASKS.md`, P3 item "[research] Widely used patterns not yet covered."

This run batches all nine into one literature run. The "use" lines above are the unverified suggestions to check, not findings.

## Planned sources

Fetch with `bin/fetch-url -o sources/` (honest UA, then browser UA, then Wayback):

1. Armstrong, *Making reliable distributed systems in the presence of software errors*, PhD thesis, KTH, 2003. Expected URL: https://erlang.org/download/armstrong_thesis_2003.pdf
2. OTP design principles (living spec for supervision): https://www.erlang.org/doc/system/design_principles.html
3. Garcia-Molina & Salem, "Sagas", SIGMOD 1987. Try a free author/course copy before the ACM DL. ACM DOI 10.1145/38713.38742.
4. Idempotency and backoff are cited in the task on the same line as the 1987 paper. If that paper does not define them, fetch the owning primary for each (candidates to confirm by search, not assumed): RFC 9110 on idempotent methods; Jacobson, "Congestion Avoidance and Control" (1988) for backoff. Drop a candidate if the search shows a better owner.
5. Candea & Fox, "Crash-Only Software", HotOS IX, 2003. Expected URL: https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf
6. Boyd, the document that states the OODA loop. Candidates: "Organic Design for Command and Control" (1987); "The Essence of Winning and Losing" (the later sketch). Search for the author's brief, not a commentator's summary.
7. Nygard, *Release It!*, for circuit breakers and backpressure. The book is not in `programming_books/`. Prefer a sample chapter or the author's own page. If the book cannot be obtained, record the failure and use the author's freely published statement, marked as such. Do not save a pirated copy.
8. Meyer, "Applying 'Design by Contract'" (IEEE Computer, 1992), from the author's publication list, plus the local 2nd edition of *Object-Oriented Software Construction* (not copied; licensed).

Reuse, do not re-fetch (read the saved copy; log path and sha256):

- `research/2026-10-04-mistake-log/sources/EventSourcing.html` (Fowler, 12 Dec 2005).
- `research/2026-10-04-mistake-log/sources/postmortem-culture.html` (SRE ch. 15).
- `programming_books/Refactoring Improving the Design of Existing Code.epub` (rule of three, ch. 2), as already identified in that run.

Local books that may corroborate, not replace, the origin document (path + sha256; short quotes only; not copied):

- `programming_books/Designing Data Intensive Applications by Martin Kleppmann.pdf` (logs, idempotency).
- `programming_books/Sam Newman-Building Microservices-O'Reilly Media (2015).pdf` (circuit breaker as Newman states it).
- `programming_books/Object Oriented Software Construction-Meyer.pdf`.

## Search plan

- Open the expected URL first. If it fails, one WebSearch for the title, author, and `filetype:pdf` or the publisher host. Log the query verbatim and the tool.
- For Boyd and for backoff/idempotency, the owner is not pinned by the task. Search once, then fetch the document the search identifies as the author's own text.

## Inclusion and exclusion

- Include: the document that states the pattern (thesis, paper, RFC, author's brief, author's book), and one living spec only where the pattern's current meaning is that spec (OTP supervision; RFC 9110 idempotent methods).
- Include a local textbook only to check a citation or to quote what that book itself says, labelled as that book, not as the origin.
- Exclude: blog roundups, vendor marketing, "top patterns" lists, and implementations (Hystrix, Akka) except a one-line pointer once the origin is in hand.
- Exclude: re-fetching Fowler 2005, SRE ch. 15, and *Refactoring* ch. 2.
- Exclude: a full digest of any book in `programming_books/` (separate task).
- Exclude: pirated copies of *Release It!* or any other book.
- A claim not found in a saved or logged local source is marked [U]. Applying a finding to agents is inference, not a [P] claim.

## Done when

Each of the nine has: the origin document named, what that document actually says (with a page or section), and a labelled inference for agent work, or an explicit "the source does not support the suggested use." `bin/check-run` passes before `Status: done`.
