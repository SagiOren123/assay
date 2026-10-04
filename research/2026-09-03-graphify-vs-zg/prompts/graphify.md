
## Retrieval tool available: graphify

A prebuilt knowledge graph of this codebase exists. Query it instead of grepping blindly.
Always pass --graph explicitly, using this exact path:

    graphify query "<natural language question>" --graph /home/sagi/gitClones/bench-corpus/graphify-artifacts/graphify-out/graph.json [--budget N]
    graphify path "NodeA" "NodeB" --graph /home/sagi/gitClones/bench-corpus/graphify-artifacts/graphify-out/graph.json
    graphify explain "NodeName" --graph /home/sagi/gitClones/bench-corpus/graphify-artifacts/graphify-out/graph.json
    graphify god-nodes --graph /home/sagi/gitClones/bench-corpus/graphify-artifacts/graphify-out/graph.json --top 10

Edges are tagged EXTRACTED (explicit in source) or INFERRED (resolved by graphify).
Start with graphify to locate the relevant symbols, then Read the cited files to verify.
