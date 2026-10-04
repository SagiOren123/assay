A skill contains decisions that its author already made. It leaves other decisions to the human.

Write a **checkpoint** at each real fork in a run. These are examples of a real fork:
- Which approach to use.
- Whether to proceed.
- What name to give a thing.
- What counts as done.

At a checkpoint, the agent states its recommendation. Then the agent waits for an answer.

Facts are the job of the agent. The agent looks up any fact that it can find in the filesystem, the git history, or a tool. The agent never asks the human for such a fact.

Decisions belong to the human. If a skill resolves a fork without telling the human, the skill takes a decision that nobody gave to it.

Every checkpoint must name its AFK path. The AFK path is what the agent does when no answer comes. The checkpoint offers the human a pause. The checkpoint also says which way the agent proceeds if the human is away. It says whose assumption the agent uses to choose that way.

A checkpoint with no AFK path does not give control to the human. The agent hangs.