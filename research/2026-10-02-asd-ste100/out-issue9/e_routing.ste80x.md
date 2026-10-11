# When to use codegraph and when to use graphify

## Default rule
Use **codegraph** for code questions. Use **graphify** only in these cases:
- The request names graphify.
- The corpus includes non-code files, such as docs, papers, images, or video.
- The deliverable is an artifact, such as a vault, an HTML visualization, or a report.

## Use codegraph
Use codegraph when the repository is indexed by CodeGraph. An indexed repository has a `.codegraph/` directory at the repo root.

Use codegraph BEFORE you use grep or find, and before you read files, when you need to understand or find code.

There are two ways to use it:

- **MCP tool (when available):** `codegraph_explore` answers most code questions in one call. It returns:
  - the verbatim source of the relevant symbols
  - the call paths between them, including dynamic-dispatch hops that grep cannot follow

  To read the current line-numbered source of a file or symbol, put its name in the query. If the tool is listed but deferred, load it by name with tool search.
- **Shell (always works):** Run `codegraph explore "<symbol names or question>"`. It prints the same output as the MCP tool.

If the repository has no `.codegraph/` directory, do not use CodeGraph at all. Indexing is the user's decision.

## Use graphify
Graphify turns any input into a knowledge graph. Its skill file is `~/.claude/skills/graphify/SKILL.md`.

When the user types `/graphify`, load that skill before you do anything else.