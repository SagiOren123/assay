A skill contains decisions that someone already made. It also gives back decisions that no one has made yet.

A run can reach a real fork. Examples of a fork:
- Which approach to use.
- Whether to proceed.
- What name to give a thing.
- What counts as done.

At each fork, write a **checkpoint**. At a checkpoint, the agent must do these steps in order:
1. State its recommendation.
2. Wait for an answer.

Finding facts is the work of the agent. A fact is anything the agent can find in the filesystem, the git history, or a tool. The agent must look up each fact. The agent must never ask the human for a fact.

Making decisions is the work of the human. If a skill resolves a fork quietly, the skill takes a decision that nobody gave to it.

Each checkpoint must name an AFK path. The AFK path is what the agent does when no answer comes. Offer the pause to the human. Then state which option the agent takes if the human is away. Also state whose assumption the agent uses for that option.

A checkpoint with no AFK path does not give control. It causes a hang.