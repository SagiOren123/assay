# What the script does

The script runs an anti-slop trial called 09-30. It compares three arms (rule, humanizer, and no-ai-slop) on 3 drafts of easy, medium, and hard difficulty. It uses the same method as 2026-09-29-practicality-trial/slop:

- Bare-model originals.
- One rewrite per arm.
- An Opus fact check of each text.
- A blind, shuffled ranking of all four versions of each draft.

## Setup

- The script finds its own folder (S). It finds the config folder at `../../2026-09-29-practicality-trial/cfg`.
- It reads the drafts from `drafts.jsonl`, one JSON object per line. It creates the `out` folder.
- Each output file is named `out/<draft id>.<arm>.md`. The original text uses the name "orig".

## The `claude()` helper

The helper calls the `claude` CLI in print mode. The call has these properties:

- It uses the model that the caller names.
- It has no tools.
- It has no setting sources and no slash commands.
- It uses strict MCP config.
- It does not save a session.
- It returns JSON output.
- It runs in the script folder, with stdin closed.
- It sets `CLAUDE_CONFIG_DIR` to the config folder.

Two options are available. A system prompt is added with `--append-system-prompt`. A JSON schema is passed with `--json-schema`.

The helper handles the output as follows:

- If the CLI reports an error, the helper raises a RuntimeError.
- With a schema, it returns the structured output. If that is missing, it parses the result text as JSON.
- Without a schema, it returns the result text with the spaces trimmed.
- It also returns the cost (`total_cost_usd`, default 0) and the input tokens. The input token count is the sum of plain input tokens, cache-creation tokens, and cache-read tokens.

## Step 1: Create the originals

For each draft, `gen()` skips the work if the original file exists. If not, it sends Sonnet the brief, the heading "Facts to include:" with one bullet per fact, and "Return only the text." No system prompt is used. The script saves the text as the original. It does not save the cost of this step.

## Step 2: Rewrite with each arm

Each arm has a system prompt:

- **rule:** the content of `prompts/rule.md`, unchanged.
- **humanizer:** "Apply the skill below to the draft the user gives you. Return only the final revised text.", followed by `prompts/humanizer.md`.
- **no-ai-slop:** the same sentence, with "without the What changed section" added. `prompts/no-ai-slop.md` follows.

`rewrite()` sends the original to Sonnet with this prompt: "Revise this <kind> before it goes out. Keep every fact. Return only the revised text." The prompt then has a `---` line and the original text. The script saves the revised text. It also saves a `.meta` file with the arm, the draft id, the cost, and the input tokens. If the output file exists, the script reads the saved `.meta` file and does not call the model again. A rerun therefore continues from where the last run stopped. The fact check and the ranking are not cached.

## Step 3: Fact check (Opus)

`fact_check()` runs on four texts per draft: the original and the three rewrites. Opus gets the numbered source facts and the text. It must return JSON that follows a schema. Opus gives each source fact one status:

- **kept:** the text states the fact accurately.
- **distorted:** the text changes the meaning or a number.
- **missing:** the text does not state the fact.

Opus also returns two lists:

- **added_claims:** factual claims in the text that the source facts do not support. Opinions and restatements do not count.
- **ai_tells:** exact phrases that read as machine-written boilerplate. These include staged contrasts, one-line closers, inflated words, filler, and decorative bold. The list is empty if there are none.

The script stores these values for each text:

- The word count, from a split on spaces.
- The number of kept facts.
- The total number of facts.
- The number of added claims.
- The number of tells.
- The full Opus output.

## Step 4: Blind ranking (Opus)

`rank()` works on each draft:

1. It puts the original and the three rewrites in a shuffled order. The shuffle uses the draft id as the seed, so the order is the same on every run.
2. It labels the four versions A to D, which hides the arm names from Opus.
3. It asks Opus to rank the versions from best to worst for the intended reader. Two criteria apply. The first is how clearly and directly the text says what the reader needs. The second is how much it reads like a careful human writer and not like a model.
4. A version that drops or changes a fact loses to a version that keeps it.
5. Opus returns all four letters, best first, and a one-sentence reason.
6. The script converts the letters back to arm names.

## Run order

The script uses a thread pool with 8 workers. Each stage must finish before the next stage starts:

1. Create the originals (3 jobs).
2. Rewrite each draft with each arm (9 jobs).
3. Fact check the original and the three rewrites of each draft (12 jobs).
4. Rank each draft (3 jobs).

The script writes `grades.json` with the keys `rewrites`, `facts`, and `ranks`.

## How the arms are graded

The script does not compute one combined score and does not name a winner. It gives these measures for each text:

- **kept:** the number of kept facts out of the total. A higher number is better.
- **added:** the number of unsupported claims. A lower number is better.
- **tells:** the number of AI-tell phrases. A lower number is better.
- **words:** the length of the text.
- **Rank:** the blind order for each draft. A dropped or changed fact makes a version lose.

The last two columns, input tokens and cost, show the overhead of each rewrite. They are not quality grades. The original has no `.meta` file, so its token cell is empty and its cost shows 0.000.

## Printed output

The script prints a table with one row per draft and text. The columns are draft, arm, kept (as kept/total), added, tells, words, in_tok, and cost. It then prints one line for each draft. Each line has the draft id, the ranking with ">" between the arm names (best first), and Opus's reason.