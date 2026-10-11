This script is an anti-slop trial dated 09-30. It compares three rewriting "arms", `rule`, `humanizer` and `no-ai-slop`, on 3 drafts of easy, medium and hard difficulty. It uses the same method as 2026-09-29-practicality-trial/slop: bare-model originals, one rewrite per arm, an Opus fact check per text, and a blind shuffled ranking of all four versions per draft.

**Setup**
- `S` is the script's directory. `CFG` points to `../../2026-09-29-practicality-trial/cfg`, which is used as `CLAUDE_CONFIG_DIR`.
- `ARMS` is `rule`, `humanizer`, `no-ai-slop`.
- Drafts are loaded from `drafts.jsonl`, one JSON object per line. Each has an `id`, a `kind`, a `brief` and a list of `facts`.
- An `out/` directory is created for results.

**The `claude()` helper**
- It shells out to `claude -p <prompt> --model <model>` with no tools, no setting sources, strict MCP config, slash commands disabled, no session persistence and JSON output.
- Optionally it adds `--append-system-prompt` (system) and `--json-schema` (schema).
- It runs with stdin closed, `cwd=S`, and the `CLAUDE_CONFIG_DIR` override.
- It raises a `RuntimeError` if the output has `is_error` set.
- With a schema, it returns `structured_output` (or the parsed `result`). Otherwise it returns the stripped `result` text.
- It also returns `total_cost_usd` and total input tokens (input + cache creation + cache read).
- Files are named `out/<id>.<arm>.md`.

**Pipeline**
1. **`gen` (originals).** If `out/<id>.orig.md` does not exist, Sonnet writes it from the draft's brief plus a bulleted "Facts to include" list, ending with "Return only the text." This is the bare-model original.
2. **`rewrite` (one per arm per draft).** It skips work and reuses the cached `.meta` file if the output exists. Otherwise Sonnet is asked: "Revise this {kind} before it goes out. Keep every fact. Return only the revised text." The original is attached, and the arm's system prompt is appended.
   - `rule`: the contents of `prompts/rule.md`.
   - `humanizer`: "Apply the skill below to the draft..." plus `prompts/humanizer.md`.
   - `no-ai-slop`: the same wrapper, told to omit the What changed section, plus `prompts/no-ai-slop.md`.
   - It saves the text and a `.meta` file with arm, id, cost and input tokens.
3. **`fact_check` (Opus, run on orig plus the three arms, so 4 texts per draft).** Opus gets the numbered source facts and the text, and returns JSON that matches the `FACT` schema:
   - Per fact: `kept` (stated accurately), `distorted` (changed meaning or number) or `missing`.
   - `added_claims`: factual claims the source facts don't support (not opinions, not restatements).
   - `ai_tells`: verbatim phrases that read as machine-written boilerplate (staged contrasts, one-line closers, inflated words, filler, decorative bold). It is empty if there are none.
   - The returned row holds arm, id, word count, `kept` (the count of facts marked kept), `n_facts`, `added` (count), `tells` (count), plus the full Opus output.
4. **`rank` (Opus, blind).** For each draft, the four versions (`orig` plus the 3 arms) are shuffled with a `random.Random(d["id"])` seed, so the order is deterministic per draft. They are labeled A–D. Opus ranks them best to worst for the intended reader, judging how clearly and directly each says what the reader needs and how much it reads like a careful human writer rather than a model. A version that drops or changes a fact loses to one that keeps it. It returns all four letters, best first, plus a one-sentence reason, and the letters are mapped back to arm names.

**Execution and output**
- A `ThreadPoolExecutor` with 8 workers runs the stages in order: gen, then rewrites, then fact checks, then ranks.
- Everything is written to `grades.json` as `{rewrites, facts, ranks}`.
- A table is printed with columns `draft`, `arm`, `kept` (as kept/n_facts), `added`, `tells`, `words`, `in_tok` and `cost`. For `orig` rows the token and cost columns are blank or 0 because there is no rewrite metadata.
- After the table, each draft's ranking is printed as `arm > arm > arm > arm | reason`.

**How the arms are graded**
- **Fact fidelity:** the kept count out of the total facts, plus the number of added unsupported claims.
- **Slop:** the number of verbatim AI tells found.
- **Length:** the word count.
- **Cost:** input tokens and dollar cost for each rewrite.
- **Overall quality:** the blind Opus ranking against the original and the other arms, with fact loss penalized.