A skill contains decisions that are already made. It must also give back the decisions that are not yet made. When a run reaches a real fork, write a **checkpoint** at that point. A fork is a point where the agent must choose one of these:
- which approach to use
- whether to proceed
- what to name a thing
- what counts as done

At a checkpoint, the agent states its recommendation. Then it stops and waits for an answer from the human.

Facts are the agent's job. If the agent can find a thing in the filesystem, in the git history, or with a tool, the agent must look it up. The agent must never ask the human for it. Decisions belong to the human. If a skill settles a fork without telling the human, the skill makes a decision that nobody gave it permission to make.

Every checkpoint must name its AFK path. The AFK path is what the agent does when the human does not answer. Write three things in the checkpoint:
1. The pause that the agent offers to the human.
2. The direction the agent takes if the human is away.
3. The assumption the agent uses in that case, and whose assumption it is.

A checkpoint with no AFK path does not give control to the human. The run hangs.