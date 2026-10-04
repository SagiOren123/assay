# What the script does

The script compares three rewrite methods, called "arms". The arms are `rule`, `humanizer`, and `no-ai-slop`. Each arm removes machine-written style ("slop") from a draft. The script tests the arms on 3 drafts: one easy, one medium, and one hard. The script uses the same method as `2026-09-29-practicality-trial/slop`:

1. Make an original text with the bare model.
2. Make one rewrite per arm.
3. Do an Opus fact check on each text.
4. Do a blind, shuffled ranking of all four versions of each draft.

## Setup

- `S` is the folder that holds the script.
- `CFG` is the folder `../../2026-09-29-practicality-trial/cfg`, relative to `S`.
- The script reads the drafts from `drafts.jsonl`. This file has one JSON object on each line.
- The script makes the folder `out` if it does not exist.
- Each draft has an `id`, a `kind`, a `brief`, and a list of `facts`.

## Helper functions

**`claude(prompt, model, system, schema)`**
- It runs the `claude` CLI in print mode (`-p`).
- It turns off tools, setting sources, extra MCP configuration, slash commands, and session saving. Output format is JSON.
- It adds `--append-system-prompt` if you give a system prompt.
- It adds `--json-schema` if you give a schema.
- It runs in folder `S`, with stdin closed and `CLAUDE_CONFIG_DIR` set to `CFG`.
- It raises a `RuntimeError` if the CLI reports an error.
- With a schema, it returns the structured output (or the parsed result). Without a schema, it returns the stripped result text.
- It also returns the cost (`total_cost_usd`, default 0) and the input tokens. The token count is the sum of normal input tokens, cache-creation tokens, and cache-read tokens.

**`path(arm, did)`** gives the file `out/<draft id>.<arm>.md`.

## Pipeline

**1. `gen` (originals).**
- It skips a draft if its original file exists.
- The prompt is the brief, then the list "Facts to include", then "Return only the text."
- It uses Sonnet with no system prompt. The result is the original, saved under the name `orig`.

**2. `rewrite` (one per arm per draft).**
- If the output file exists, it loads the saved `.meta` file and does nothing else.
- Otherwise it asks Sonnet: "Revise this <kind> before it goes out. Keep every fact. Return only the revised text." The original text follows after `---`.
- The system prompt depends on the arm:
  - `rule`: the content of `prompts/rule.md`, with no wrapper.
  - `humanizer`: "Apply the skill below to the draft the user gives you. Return only the final revised text." followed by `prompts/humanizer.md`.
  - `no-ai-slop`: the same wrapper, plus "without the What changed section", followed by `prompts/no-ai-slop.md`.
- It saves the text. It also saves a `.meta` file with the arm, the draft id, the cost, and the input tokens.

**3. `fact_check` (Opus, one per text).**
- It checks four texts per draft: the original and the three rewrites.
- The prompt gives the numbered source facts and the text between `<<<` and `>>>`.
- The schema `FACT` requires three fields:
  - `facts`: for each source fact, a status of `kept` (stated accurately), `distorted` (meaning or number changed), or `missing`.
  - `added_claims`: factual claims in the text that the source facts do not support. Opinions and restatements do not count.
  - `ai_tells`: verbatim phrases that read as machine-written boilerplate. These are staged contrasts, one-line closers, inflated words, filler, and decorative bold. The list is empty if there are none.
- The result row has the arm, the id, the word count (split on spaces), the number of kept facts, the total number of facts, the number of added claims, the number of tells, and the full Opus output.

**4. `rank` (Opus, one per draft).**
- The four versions are `orig` and the three arms.
- The script shuffles them with a random generator seeded by the draft id. The shuffle is the same on each run.
- The script labels them A, B, C, and D. Opus does not see the arm names, so the ranking is blind.
- Opus ranks the versions from best to worst for the intended reader. The criteria are how clearly and directly the text says what the reader needs, and how much it reads like a careful human writer and not like a model.
- A version that drops or changes a fact loses to a version that keeps it.
- Opus returns all four letters, best first, and a one-sentence reason. The script maps the letters back to arm names.

## Run order

The main block uses a thread pool with 8 workers. It runs the stages one after the other:
1. `gen` for all drafts.
2. `rewrite` for all draft and arm pairs (9 jobs).
3. `fact_check` for all draft and text pairs (12 jobs).
4. `rank` for all drafts (3 jobs).

It then writes `grades.json` with the keys `rewrites`, `facts`, and `ranks`.

## How the script grades the arms

The script gives each text four scores and one rank.

- **`kept`**: how many source facts the text states accurately, shown as `kept/n_facts`. A higher number is better.
- **`added`**: the number of unsupported factual claims. A lower number is better.
- **`tells`**: the number of machine-style phrases. A lower number is better.
- **`words`**: the length of the text.
- **`in_tok` and `cost`**: the input tokens and the cost of the rewrite call. These show the price of each arm. The values are blank and 0.000 for `orig`, because it has no `.meta` entry. The fact-check, ranking, and original-generation calls are not counted.
- **Ranking**: for each draft, the script prints the order of the four versions (best first), a `|` sign, and the reason from Opus.

The script prints a table with the columns `draft`, `arm`, `kept`, `added`, `tells`, `words`, `in_tok`, and `cost`. The ranking lines follow the table.

## Re-runs

The script does not repeat work for existing originals and rewrites. To redo them, delete the files in `out`. The fact checks and the rankings run again each time.