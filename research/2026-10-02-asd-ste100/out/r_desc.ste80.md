Use this skill to do a static performance analysis of code, without running it. Each finding has high confidence. A finding names a hot-path cost that is material. It gives evidence that the code runs on that path. It gives a cost model that shows how the cost grows with input size. It also gives a concrete, cheaper form of the code.

Invoke this skill when the user asks for a static performance review or an optimization audit. Invoke it also when the user wants a list of optimization candidates before they profile.

Do not invoke this skill to run a profiler or a benchmark. Do not invoke it for sniff or waste checks. Do not invoke it for a generic code review.