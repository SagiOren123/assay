# What the script does

This is an anti-slop writing trial dated 09-30. It compares three ways of removing machine-written "slop" from text, called arms: `rule`, `humanizer` and `no-ai-slop`. The comparison runs on 3 drafts of easy, medium and hard difficulty. It uses the same method as `2026-09-29-practicality-trial/slop`:

1. Bare-model originals.
2. One rewrite per arm.
3. An Opus fact check per text.
4. A blind, shuffled ranking of all four versions per draft.

## Setup

- `S` is the script's own directory. `CFG` is `../../2026-09-29-practicality-trial/cfg`, which is used as `CLAUDE_CONFIG_DIR`.
- `ARMS` is `["rule", "humanizer", "no-ai-slop"]`.
- Drafts are loaded from `drafts.jsonl`, one JSON object per line. Each has an `id`, a `kind`, a `brief` and a list of `facts`.
- An `out/` directory is created for results.

## The `claude()` helper

It shells out to `claude -p <prompt> --model <model>` in a sandboxed way:

- No tools (`--tools ""`).
- No setting sources.
- Strict MCP config.
- Slash commands disabled.
- No session persistence.
- JSON output.
- stdin is `/dev/null`.
- The working directory is `S`.

Optional arguments:

- `system` is passed as `--append-system-prompt`.
- `schema` is passed as `--json-schema`.

If the output has `is_error`, it raises a `RuntimeError`.

It returns a tuple of three values:

- The result: `structured_output` (or the parsed `result`) when a schema is given, otherwise the stripped result text.
- `total_cost_usd`.
- Total input tokens: the sum of `input_tokens`, `cache_creation_input_tokens` and `cache_read_input_tokens`.

## Pipeline steps

Files are named `out/<id>.<arm>.md`, with `orig` as the arm for the originals.

1. **`gen(d)`** creates the original draft, skipping it if it exists. It sends Sonnet the brief, the bulleted "Facts to include" and "Return only the text."

2. **`rewrite(arm, d)`** is cached, and returns the stored `.meta` file if the output exists.
   - Sonnet is asked to "Revise this {kind} before it goes out. Keep every fact. Return only the revised text," followed by the original.
   - The arm's system prompt comes from the `SYSTEMS` dictionary:
     - `rule` uses `prompts/rule.md` as-is.
     - `humanizer` is prefixed with "Apply the skill below to the draft... Return only the final revised text," followed by `prompts/humanizer.md`.
     - `no-ai-slop` uses the same prefix plus "without the What changed section," followed by `prompts/no-ai-slop.md`.
   - It saves the text and a `.meta` file containing the arm, id, cost and input tokens.

3. **`fact_check(arm, d)`** is run for the original and for every arm, using Opus with the `FACT` JSON schema. It numbers the source facts and shows the text between `<<<` and `>>>` markers. Opus returns:
   - Per source fact, a status of `kept` (stated accurately), `distorted` (changed meaning or number) or `missing`.
   - `added_claims`: factual claims the source facts don't support, excluding opinions and restatements.
   - `ai_tells`: verbatim phrases that read as machine boilerplate, such as staged contrasts, one-line closers, inflated words, filler and decorative bold. The list is empty if there are none.

4. **`rank(d)`** gives Opus all four versions (the original plus the three arms). The order is shuffled with a random generator seeded by the draft id, so it is deterministic. The versions are labeled A to D, so the ranker is blind to which is which. The ranking schema requires a `ranking` (all four letters, best first) and a one-sentence `reason`. Versions are judged on:
   - How clearly and directly they say what the reader needs.
   - How much they read like a careful human writer rather than a model.
   - A rule that a version that drops or changes a fact loses to one that keeps it.

   The letters are mapped back to arm names.

## Execution

Under `__main__`, a `ThreadPoolExecutor` with 8 workers runs the stages in order: generate originals, rewrites (every draft × arm), fact checks (every draft × [orig + arms]), then rankings. Everything is dumped to `grades.json` with `rewrites`, `facts` and `ranks`.

## How the arms are graded

Each text gets these metrics, shown in a printed table:

- **kept / n_facts**: the number of source facts marked `kept`, out of the total.
- **added**: the count of unsupported added claims.
- **tells**: the count of AI-tell phrases.
- **words**: the word count of the text.
- **in_tok**: the input tokens for the rewrite call.
- **cost**: the rewrite call's cost in USD. The original has no rewrite, so it shows blank and 0.

The table is printed per draft and arm, followed by one line per draft with the blind ranking (best to worst, joined by `>`) and Opus's reason.

Grading therefore combines three things:

- Fact fidelity.
- Residual AI tells.
- A blind holistic ranking, with a penalty for dropped or changed facts.

Cost and token use are reported alongside, so the arms can be compared on efficiency as well as quality.