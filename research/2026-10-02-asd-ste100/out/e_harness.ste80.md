## Purpose

The script runs the "anti-slop trial 09-30". It compares three ways to rewrite text so it reads less like AI output. The three arms are `no-ai-slop`, `humanizer`, and `rule`. The test uses 3 drafts (easy, medium, hard).

The method is the same as in `2026-09-29-practicality-trial/slop`:
- The bare model writes the originals.
- Each arm makes one rewrite of each original.
- Opus checks the facts in each text.
- Opus ranks all four versions of each draft in a blind, shuffled order.

## Setup

- `S` is the folder that holds the script. `CFG` points to `../../2026-09-29-practicality-trial/cfg`.
- `ARMS` is `rule`, `humanizer`, `no-ai-slop`.
- The script reads the drafts from `drafts.jsonl` and creates the `out` folder.

## Helper functions

**`claude(prompt, model, system, schema)`** calls the `claude` CLI with these settings:
- `-p` for the prompt, and no tools.
- No setting sources, strict MCP config, slash commands off, and no session saving.
- JSON output.
- `--append-system-prompt` if a system prompt is given, and `--json-schema` if a schema is given.
- The working folder is `S`, stdin is closed, and `CLAUDE_CONFIG_DIR` is set to `CFG`.

If the output has `is_error`, the function raises `RuntimeError`. With a schema, it returns the structured output (or the parsed `result`). Without a schema, it returns the stripped `result` text. It also returns the cost (`total_cost_usd`, default 0) and the input tokens. The input token count is the sum of normal input, cache-creation input, and cache-read input.

**`path(arm, did)`** gives the file name `out/<id>.<arm>.md`.

**`gen(d)`** makes the original text:
- It skips the draft if the original already exists.
- The prompt is the draft brief, then a bullet list under "Facts to include:", then "Return only the text."
- It uses Sonnet with no system prompt. The output is saved as the `orig` file.

**`SYSTEMS`** holds the system prompt for each arm:
- `rule` uses `prompts/rule.md` as is.
- `humanizer` adds "Apply the skill below to the draft the user gives you. Return only the final revised text." before `prompts/humanizer.md`.
- `no-ai-slop` adds the same line, plus "without the What changed section", before `prompts/no-ai-slop.md`.

**`rewrite(arm, d)`** makes one rewrite:
- If the output file exists, it returns the saved `.meta` file.
- Otherwise it asks Sonnet: "Revise this {kind} before it goes out. Keep every fact. Return only the revised text." The original follows.
- It saves the text. It also saves a `.meta` file with the arm, the id, the cost, and the input tokens.

## How the script grades the arms

The script uses three kinds of grade. It does not combine them into one score.

**1. Fact check.** Opus checks each text with a JSON schema. The script checks the original and the three rewrites for every draft. Opus gets the numbered source facts and the text. It returns:
- A status for each source fact: `kept` (stated accurately), `distorted` (meaning or number changed), or `missing`.
- `added_claims`: factual claims that the source facts do not support. Opinions and restatements do not count.
- `ai_tells`: exact phrases that read like machine boilerplate. These include staged contrasts, one-line closers, inflated words, filler, and decorative bold. The list is empty if there are none.

The script then records the arm, the id, the word count, the number of `kept` facts, `n_facts`, the number of added claims, and the number of tells. It also keeps the full Opus output.

**2. Blind ranking.** For each draft, the script puts the original and the three rewrites in a random order. The shuffle uses the draft id as the seed, so the order is the same on every run. The versions get the labels A to D. Opus ranks them from best to worst for the intended reader. It judges two things:
- How clearly and directly the text says what the reader needs.
- How much it reads like a careful human writer and not like a model.

A version that drops or changes a fact loses to a version that keeps it. Opus returns the four letters, best first, and a one-sentence reason. The script maps the letters back to the arm names.

**3. Cost data.** Each rewrite has a cost and an input token count from its `.meta` file. Originals have no `.meta` entry, so they show a blank token count and a cost of 0.

## Run order and output

The main block uses a thread pool of 8 workers. It runs four stages, and each stage ends before the next one starts:
1. Make the originals.
2. Make the rewrites (every arm for every draft).
3. Run the fact checks (the original plus every arm for every draft).
4. Run the rankings (one per draft).

The script saves `rewrites`, `facts`, and `ranks` to `grades.json`. It then prints a table with these columns: draft, arm, kept/n_facts, added, tells, words, in_tok, and cost. After the table, it prints one line per draft with the id, the ranking joined by " > ", and the reason.