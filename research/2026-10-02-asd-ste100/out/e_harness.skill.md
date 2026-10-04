This script runs an anti-slop trial dated 09-30. It compares three rewrite arms (`rule`, `humanizer`, `no-ai-slop`) on three drafts of easy, medium, and hard difficulty. It uses the same method as `2026-09-29-practicality-trial/slop`:
- bare-model originals
- one rewrite per arm
- an Opus fact check of each text
- a blind, shuffled ranking of all four versions of each draft

**Setup**
- The script reads the drafts from `drafts.jsonl` and creates an `out/` folder.
- The config directory is `../../2026-09-29-practicality-trial/cfg`.
- Each output file is named `out/<draft id>.<arm>.md`. The original is `orig`.

**The `claude()` helper**
- It runs `claude -p` with the given prompt and model.
- It turns off tools, setting sources, MCP servers other than strict-config ones, slash commands, and session persistence.
- It asks for JSON output.
- It sets `CLAUDE_CONFIG_DIR` to the config directory and runs in the script folder with stdin closed.
- It adds `--append-system-prompt` when it gets a system prompt. It adds `--json-schema` when it gets a schema.
- It raises an error if the response has `is_error` set.
- It returns the result, the cost in USD, and the input tokens. The token count is the sum of input, cache-creation, and cache-read tokens.
- With a schema, the result is the structured output (or the parsed result text). Without a schema, it is the stripped result text.

**Steps**
1. **Originals.** For each draft, Sonnet receives the brief and the facts as a bullet list, with no system prompt. The script skips this step if the original already exists.
2. **Rewrites.** For each draft and arm, Sonnet receives "Revise this <kind> before it goes out. Keep every fact. Return only the revised text." and the original. The system prompt depends on the arm:
   - `rule`: the contents of `prompts/rule.md` alone.
   - `humanizer`: "Apply the skill below to the draft the user gives you. Return only the final revised text." plus `prompts/humanizer.md`.
   - `no-ai-slop`: the same instruction with "without the What changed section" added, plus `prompts/no-ai-slop.md`.

   The script saves the text and a `.meta` file with the arm, id, cost, and input tokens. If the output exists, it loads the saved meta instead.
3. **Fact check.** Opus checks the original and each of the three rewrites against the source facts. It returns JSON.
   - Each source fact gets a status: `kept` (stated accurately), `distorted` (meaning or number changed), or `missing`.
   - `added_claims` lists factual claims that the source facts do not support. Opinions and restatements do not count.
   - `ai_tells` lists verbatim phrases that read as machine-written boilerplate: staged contrasts, one-line closers, inflated words, filler, and decorative bold. The list is empty if there are none.
4. **Blind ranking.** For each draft, the script shuffles the four versions (original and three arms). The shuffle uses a random generator seeded with the draft id, so it is repeatable. It labels the versions A to D. Opus ranks them from best to worst for the intended reader. The criteria are how clearly and directly the text says what the reader needs, and how much it reads like a careful human writer rather than a model. A version that drops or changes a fact loses to one that keeps it. Opus returns all four letters, best first, and a one-sentence reason. The script maps the letters back to arm names.

The script runs the steps in this order, with a thread pool of 8 workers.

**How it grades**
The script gives no single score. Each text gets these measures:
- `kept`: the number of kept facts out of the total. Higher is better.
- `added`: the number of added claims. Lower is better.
- `tells`: the number of AI tells. Lower is better.
- `words`: the word count, split on whitespace.
- `in_tok` and `cost`: the input tokens and cost of the rewrite. For the original, `in_tok` is blank and the cost shows 0.000, because the original has no rewrite meta.

The blind rank adds a holistic view. It puts fact accuracy first and then clarity and human-like writing.

**Output**
The script writes `grades.json` (indent 1) with three keys: `rewrites`, `facts`, and `ranks`. It also prints a table with the columns draft, arm, kept (as k/n), added, tells, words, in_tok, and cost. After the table, it prints one line per draft with the draft id, the ranking joined by ">", and the reason.