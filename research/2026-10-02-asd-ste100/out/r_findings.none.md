**Findings: cbm adoption trial. Read the bottom line first.**

**Bottom line:** This trial gives no evidence that cbm helps. The model never chose to use it. When it was forced to use it, the model made one lookup and then relied on native tools. The semantic feature, which was the reason for the trial, was never exercised.

- **Adoption is zero.** In the free-choice condition (free/cbm), cbm and its own skill were available as guidance, and the model never called cbm. In practice, free/cbm is the grep arm. It scores about the same as the grep arm: 0.902 vs 0.915. The model picked codegraph first in 24 of 24 runs across both days.
- **When cbm is forced first, it is used for a single lookup only.** In the forced-first condition (first/cbm), each of the 12 runs made exactly 1 `search_graph` call. It then switched to native tools: Read, Grep and Bash, with 25, 15 and 5 calls respectively across the 12 runs.
  - `semantic_query` was called **0 times**. The semantic feature, the reason for this trial, was never used, so this trial says nothing about it.
  - The first/cbm score of 0.950 comes from one symbol lookup plus the native tools, at n=12. It is within noise of first/codegraph (0.929) and first/ripwire (0.938). Do not read it as a cbm advantage.
- **Tokens.** cbm runs use about 1.7–2× the input tokens of codegraph, because they take more turns. codegraph answers in about 1.5 calls.
- **Drift check (codegraph, today vs 09-29).** codegraph scored 0.900 today (n=6) and 0.937 on 09-29 (n=18). The gap comes from q3 and q5, one run each. Cost matched ($0.073 vs $0.071), so treat the two days as roughly like for like.
- **Caveat.** One Sonnet judge did all the grading, as on 09-29.