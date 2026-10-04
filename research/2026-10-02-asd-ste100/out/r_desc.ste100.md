Use this skill to find performance problems by static analysis only. Do not run the code.

The skill reports only high-confidence findings. Each finding must have these three parts:
1. A material cost in a hot path. The skill must show evidence that the code runs there.
2. A cost model that shows how the cost scales.
3. A cheaper form of the code. The skill must give this form in concrete terms.

Invoke this skill for these tasks:
- A static performance review.
- An optimization audit.
- A list of candidates to examine before profiling.

Do not invoke this skill for these tasks:
- Profiling.
- Benchmarking.
- Sniff or waste analysis.
- Generic code review.