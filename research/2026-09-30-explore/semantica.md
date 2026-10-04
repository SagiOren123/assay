# semantica-agi/semantica

13.6k★ · Python · MIT · README-level only (library/platform, not cloned).

- **What it is**
  - An enterprise "context graph" platform (`pip install semantica`): ingestion from files, databases, Databricks, Snowflake, SAP and Kafka, then NER and relation extraction into a KG (RDF and LPG backends such as Neo4j and Oxigraph).
  - On top of that: Datalog, Rete and SPARQL reasoning, W3C PROV-O provenance, SHACL/OWL governance, "decision intelligence", and a visual workbench.
  - Ships an MCP server and CLI, plus Agno, CrewAI and LangChain adapters.
  - Aimed at regulated enterprises.
- **Adds to / replaces**
  - Nothing in use.
  - It is starred under §2 memory, but it is not session memory. It sits with `mem0`, `graphiti` and `cognee` as infrastructure for building products.
  - Its doc→KG role overlaps `graphify` (`~/.claude/skills/graphify`), which already covers non-code corpora for you with no extra services.
- **Verdict**: **skip**. It is a heavyweight KG and governance platform for app builders, with no gap it fills in a personal Claude Code setup.
- **Proposed changes** (propose only)
  - `research/github-repo-scan/TOOLS.md` §2 "You also star" line: move `semantica` out of the memory list, or annotate it as "semantica (enterprise KG/provenance platform, infra like mem0; not session memory)".
  - No config, `REPOS.md` or trial change.
- **Sources**
  - https://github.com/semantica-agi/semantica README (§What Semantica Gives You, §Why Semantica, §Integrations)
  - `research/github-repo-scan/TOOLS.md` §2
