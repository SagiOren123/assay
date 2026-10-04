Static performance analysis that reports only high-confidence findings. Each finding must include three things: (1) a material cost on a hot path, backed by evidence that the code actually executes there; (2) a cost model that shows how the cost scales with input size; and (3) a concrete cheaper replacement form.

Invoke this skill when the user asks for a static performance review, an optimization audit, or a list of optimization candidates to examine before profiling.

Do not invoke this skill when the user asks to run or interpret a profiler or a benchmark, to find "sniff" or "waste" issues, or to do a generic code review.