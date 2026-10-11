The script runs an anti-slop trial (09-30). It compares three arms, `rule`, `humanizer` and `no-ai-slop`, on 3 drafts of easy, medium and hard difficulty. It uses the same method as 2026-09-29-practicality-trial/slop:
- Bare-model originals.
- One rewrite per arm.
- An Opus fact check of each text.
- A blind, shuffled ranking of all four versions of each draft.

## Setup

- `S` is the script directory. `CFG` is `../../2026-09-29-practicality-trial/cfg`.
- The script reads the drafts from `drafts.jsonl` and creates an `out` directory.
- Each file is named `out/<draft id>.<arm>.md`. The original text uses the arm name `orig`.

## The `claude()` helper

The helper runs the `claude` CLI with these options:
- `-p` and `--model`.
- `--tools ""`, `--setting-sources ""`, `--strict-mcp-config`, `--disable-slash-commands` and `--no-session-persistence`.
- `--output-format json`.
- `--append-system-prompt` when a system prompt is given.
- `--json-schema` when a schema is given.

It runs in the script directory with stdin set to devnull and `CLAUDE_CONFIG_DIR` set to `CFG`. It raises `RuntimeError` if the output has `is_error`.

With a schema, it returns the structured output. Without a schema, it returns the stripped result text. It also returns `total_cost_usd` (default 0) and the input tokens, which are the sum of input, cache-creation and cache-read tokens.

## Steps

1. **Generate originals (`gen`).** Sonnet receives the draft brief and a bulleted list of facts to include, then the line "Return only the text." The script skips a draft whose original already exists.
2. **Rewrite (`rewrite`).** For each draft and each arm, Sonnet receives this instruction: "Revise this {kind} before it goes out. Keep every fact. Return only the revised text." The original follows the instruction. The arm sets the system prompt:
   - `rule`: the contents of `prompts/rule.md`.
   - `humanizer`: "Apply the skill below…" plus `prompts/humanizer.md`.
   - `no-ai-slop`: the same wording, with the added order to omit the What changed section, plus `prompts/no-ai-slop.md`.

   The script saves the text. It also saves a `.meta` file with the arm, draft id, cost and input tokens. If the output already exists, the script returns the saved meta instead.
3. **Fact check (`fact_check`).** Opus checks each of the four texts per draft: the original and the three rewrites. It sees the numbered source facts and the text, and it returns JSON with three parts:
   - `facts`: one status per source fact. `kept` means stated accurately. `distorted` means the meaning or a number changed. `missing` means absent.
   - `added_claims`: factual claims the source facts do not support. Opinions and restatements do not count.
   - `ai_tells`: verbatim phrases that read as machine boilerplate. These include staged contrasts, one-line closers, inflated words, filler and decorative bold. The list is empty if there are none.
4. **Rank (`rank`).** For each draft, the script shuffles the original and the three rewrites. The shuffle uses a random generator seeded with the draft id, so it is repeatable. It labels the versions A to D, so the judge cannot see which arm wrote which version. Opus ranks them from best to worst for the intended reader. It judges:
   - How clearly and directly the text says what the reader needs.
   - How much the text reads like a careful human writer instead of a model.
   - A version that drops or changes a fact loses to a version that keeps it.

   Opus returns all four letters, best first, and a one-sentence reason. The script maps the letters back to arm names.

A `ThreadPoolExecutor` with 8 workers runs the stages in order: originals, rewrites, fact checks, then ranks.

## Grades and output

Each fact-check row holds:
- the arm and draft id,
- `words` (a whitespace-split word count),
- `kept` (the number of kept facts) and `n_facts`,
- `added` (the number of added claims),
- `tells` (the number of AI tells),
- the full detail from Opus.

The script writes `rewrites`, `facts` and `ranks` to `grades.json`. It then prints a table with the columns draft, arm, kept (as kept/n_facts), added, tells, words, in_tok and cost. Original rows show no tokens and a cost of 0, because they have no meta. After the table, it prints one line per draft: the draft id, the ranking joined with " > ", and the reason.

Reruns reuse the saved originals and rewrites. The fact checks and rankings run again each time.