**Findings: standing context of the Claude Code setup**

Before any work starts, the setup carries a fixed context cost, and most of it comes from outside the managed catalog.

- **Skills listing:** 106 skills cost 9.9k tokens. Only 30 are catalog-installed, and they account for about 2.6k tokens. The other 76 come from outside the catalog.
- **Deferred tools:** these cost 35.3k tokens, the largest single item. 26 of them are unused MCP authenticate stubs that add cost with no benefit.

**Conclusion:** The catalog accounts for only about 2.6k of the 9.9k skills-listing tokens, so trimming it would save little. The next cut is the unmanaged plugins, which supply most of the skills and the deferred-tool overhead.
