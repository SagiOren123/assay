A skill contains decisions that people have already made. It gives back to the human the decisions that are not yet made. Write a **checkpoint** at each real fork in a run. A real fork is a point where the agent must choose one of these:

- which approach to use
- whether to continue
- what name to give a thing
- what "done" means

At a checkpoint, the agent states its recommendation. Then the agent stops and waits for an answer.

The agent must find facts by itself. Look up each fact in the filesystem, in the git history, or with a tool. Do not ask the human for a fact. The human makes decisions. If a skill resolves a fork silently, the skill makes a decision that nobody gave it permission to make.

Each checkpoint must name its AFK path. The AFK path is what the agent does when the human gives no answer. Write the pause as an offer to the human. Also write which way the agent continues if the human is away, and write whose assumption the agent uses. A checkpoint with no AFK path does not give control to the human. It makes the agent hang.