# Fetch log

Protocol written 2026-10-04T22:09:01+03:00. This file was compiled at 2026-10-04T22:16:09+03:00 from stamps taken with `date -Iseconds` in the same command as each action. No stamp here is earlier than the protocol.

## Local copies (reuse of the 2026-10-03 run)

Directory listed 2026-10-04T22:09:07+03:00. Copied 2026-10-04T22:09:16+03:00 from `research/2026-10-03-hidden-gems/2026-10-03-legal-drafting/sources/` into `sources/`. The old `.txt` extracts were not copied; `bin/totext` regenerated them.

| Time | Path | sha256 |
|---|---|---|
| 2026-10-04T22:09:16+03:00 | `UK-OPC-Drafting-Guidance-2024.pdf` | `d12c42cd554c579dab1de33fd9688b159467fbd20826cf90f4b63804cb0e596f` |
| 2026-10-04T22:09:16+03:00 | `AU-OPC-Plain-English-Manual.pdf` | `27eeaff5290acdd5eb584db27753b942d4145b67d04898cf7564ae1069161e81` |
| 2026-10-04T22:09:16+03:00 | `EU-Joint-Practical-Guide.pdf` | `15432a87afa257b3950dcc50451a18d0c6b00d1d83fe1254f7a2ba0ef10a0265` |
| 2026-10-04T22:09:16+03:00 | `HOLC-manual-drafting-style-1995.pdf` | `6368011ce397ca0534d542062451a911029ed7f4cbd69123fd77cbdcdedb049f` |
| 2026-10-04T22:09:16+03:00 | `FederalPLGuidelines-2011.pdf` | `1939dffdf19b642bb6a96f519254a21185f611555d85177197c8e1eeedff8f57` |
| 2026-10-04T22:09:16+03:00 | `CRS-R45153-statutory-interpretation.html` | `08c0f840875970c871428731c76649bcc2effb375b200f769692db6556f7ca34` |
| 2026-10-04T22:09:16+03:00 | `MSCD5-Quick-Reference-for-the-Categories-of-Contract-Language.pdf` | `bc8510053e7efbab728d88bb05639912e0c8983619f514a364512e780fef4a61` |
| 2026-10-04T22:09:16+03:00 | `FAR-52.215-8.html` | `9294c88daf0cf6f68682ea169e1467a31da0fe7efed9678db00f0da0860c55cd` |

## Web searches (tool: WebSearch)

Exact return times were not stamped with `date -Iseconds`. The first six returned before the first `fetch-url` at 2026-10-04T22:10:08+03:00. The seventh was issued in the same turn as the 2026-10-04T22:11:36+03:00 `totext`.

| Query | Useful hits |
|---|---|
| `UK OPC Drafting Guidance March 2024 PDF DEP2024-0367 data.parliament.uk` | https://assets.publishing.service.gov.uk/media/660407d091a320001a82b06b/2024.03.19.Drafting-guidance.pdf ; gov.uk publication page last updated 4 April 2024 |
| `Australia OPC Plain English Manual PDF site:opc.gov.au 1993` | https://www.opc.gov.au/sites/default/files/2023-01/plain_english_0_0.pdf ; publications page https://www.opc.gov.au/publications/plain-english-manual2 |
| `Joint Practical Guide European Parliament Council Commission PDF eur-lex` | https://eur-lex.europa.eu/content/techleg/KB0213228ENN.pdf ; https://eur-lex.europa.eu/content/techleg/EN-legislative-drafting-guide.pdf |
| `House Legislative Counsel Manual on Drafting Style HLC 104-1 November 1995 PDF` | https://www.llsdc.org/assets/sourcebook/manual_on_drafting_style.pdf ; 2022 edition https://legcounsel.house.gov/sites/evo-subsites/legcounsel-evo.house.gov/files/documents/ManualDraftStyle_2022.pdf |
| `Federal Plain Language Guidelines March 2011 Rev 1 May 2011 PDF plainlanguage.gov` | https://www.plainlanguage.gov/media/FederalPLGuidelines.pdf (Wikimedia source line) ; https://www.fda.gov/media/85771/download ; https://digitalgovernmenthub.org/wp-content/uploads/2022/07/FederalPLGuidelines.pdf |
| `MSCD5 Quick Reference Categories of Contract Language Adams PDF adamsdrafting` | https://www.adamsdrafting.com/wp-content/uploads/2023/06/MSCD5-Quick-Reference-for-the-Categories-of-Contract-Language.pdf |
| `Federal Plain Language Guidelines current edition digital.gov 2024 revision` | digital.gov plain-language guide series (not fetched); FDA and IES still serve the March 2011 / Rev. 1 May 2011 PDF |

## Web fetches

Saved under `sources/_incoming/` and removed after the hash comparison, except `ManualDraftStyle_2022.pdf`, which was moved to `sources/`.

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T22:10:08+03:00 | https://assets.publishing.service.gov.uk/media/660407d091a320001a82b06b/2024.03.19.Drafting-guidance.pdf | fetch-url | rc=0 saved. sha256 `5e195e3b6dbd66a72d82a26a28ed7928b0b0349205824e6283c437c7e082df45`. Not the same bytes as the copied PDF. `pdfinfo`: same title and author, 112 pp., ModDate 19 Mar 2024 (copy is 28 Mar 2024, optimized). `bin/totext` extracts are identical (`diff -q` empty, both 4845 lines) at 2026-10-04T22:10:51+03:00. Official PDF discarded; cites use the copied file. |
| 2 | 2026-10-04T22:10:09+03:00 | https://www.opc.gov.au/sites/default/files/2023-01/plain_english_0_0.pdf | fetch-url | direct HTTP/2 reset; browser-ua rc=0. sha256 matches the copied AU PDF. Discarded as a duplicate. |
| 3 | 2026-10-04T22:10:12+03:00 | https://eur-lex.europa.eu/content/techleg/KB0213228ENN.pdf | fetch-url | rc=69. Direct and browser-ua: empty body. Wayback: HTML block, not a PDF. |
| 4 | 2026-10-04T22:10:18+03:00 | https://www.llsdc.org/assets/sourcebook/manual_on_drafting_style.pdf | fetch-url | rc=0. sha256 matches the copied 1995 manual. Discarded as a duplicate. |
| 5 | 2026-10-04T22:10:19+03:00 | https://legcounsel.house.gov/sites/evo-subsites/legcounsel-evo.house.gov/files/documents/ManualDraftStyle_2022.pdf | fetch-url | rc=0 saved. sha256 `7e68eb1c2b6c2a3230ca46b48976557afde2c488ee756cf3a3bbfed7624dbafa`. Kept. |
| 6 | 2026-10-04T22:10:20+03:00 | https://www.plainlanguage.gov/media/FederalPLGuidelines.pdf | fetch-url | rc=69. Direct, browser-ua, and Wayback all returned HTML, not the PDF. |
| 7 | 2026-10-04T22:10:24+03:00 | https://www.adamsdrafting.com/wp-content/uploads/2023/06/MSCD5-Quick-Reference-for-the-Categories-of-Contract-Language.pdf | fetch-url | direct and browser-ua HTTP 403; Wayback rc=0. sha256 matches the copied Adams PDF. Discarded as a duplicate. |
| 8 | 2026-10-04T22:10:34+03:00 | https://www.acquisition.gov/far/52.215-8 | fetch-url | rc=0. sha256 matches `FAR-52.215-8.html`. Discarded as a duplicate. |
| 9 | 2026-10-04T22:10:51+03:00 | https://eur-lex.europa.eu/content/techleg/EN-legislative-drafting-guide.pdf | fetch-url | direct and browser-ua empty; Wayback rc=0. sha256 matches the copied EU PDF. Discarded as a duplicate. |
| 10 | 2026-10-04T22:11:08+03:00 | https://www.fda.gov/media/85771/download | fetch-url | rc=0. sha256 `8a3d4b07eec19e2dd5a850892deacec7c55cea9171ab883a93cd72afc9235ba6`. `pdfinfo`: Creator Microsoft Word 2007, CreationDate 20 May 2011, 118 pp. Not the same bytes as the copied 2016 PDFMaker file. Discarded after the text comparison. |
| 11 | 2026-10-04T22:11:11+03:00 | https://digitalgovernmenthub.org/wp-content/uploads/2022/07/FederalPLGuidelines.pdf | fetch-url | rc=0. sha256 matches the FDA file (row 10), not the copied 2016 file. Discarded. |
| 12 | 2026-10-04T22:14:19+03:00 | https://www.congress.gov/crs-product/R45153 | fetch-url | rc=69. Direct, browser-ua, and Wayback all HTTP 403. The copied HTML was kept. Its own `link rel="canonical"` is this URL. |

## Text extracts

| Time | Command | Result |
|---|---|---|
| 2026-10-04T22:09:25+03:00 → 2026-10-04T22:09:26+03:00 | `bin/totext` on the eight copied files | wrote the matching `.txt` files |
| 2026-10-04T22:10:51+03:00 | `bin/totext` on the gov.uk UK PDF | extract identical to `UK-OPC-Drafting-Guidance-2024.txt`; both discarded with the duplicate PDF at cleanup |
| 2026-10-04T22:11:36+03:00 → 2026-10-04T22:11:37+03:00 | `bin/totext` on `ManualDraftStyle_2022.pdf` | wrote `ManualDraftStyle_2022.txt`. The FDA download had no `.pdf` suffix, so `totext` refused it (`unsupported type`) |
| 2026-10-04T22:11:50+03:00 → 2026-10-04T22:11:51+03:00 | `bin/totext` on a `.pdf` copy of the FDA download | extract is not byte-identical to `FederalPLGuidelines-2011.txt` (3503 vs 3502 lines). The opening diff is list-marker whitespace. The "must" and definitions sentences used in the README were read in the 2016 extract. FDA extract discarded at cleanup. |

Cleanup of `sources/_incoming/` at 2026-10-04T22:14:53+03:00.

## Local inputs (read-only)

Hashed 2026-10-04T22:12:55+03:00 (rules, CLAUDE.md) and 2026-10-04T22:13:46+03:00 (skills, hooks, INTEGRATION).

| Path | sha256 | Why |
|---|---|---|
| `~/gitClones/dotclaude/config/rules/delegation.md` | `fe9a0fecc4ed1c3717f8bd1343618ee69b9e2410ffc27d8fadd1a2c70103a248` | brief and hand-back; not a drafting rule |
| `~/gitClones/dotclaude/config/rules/engineering-discipline.md` | `76b32fe512368b1fe7269c3889ff390bcc3448af7d450971d02a656380e27d13` | "Never"; ask-when-unclear |
| `~/gitClones/dotclaude/config/rules/failure-evidence.md` | `61da54335ace0d4002e9ccc1fd703524bce2e83a3d860f1e82e7ab49de5f6d83` | modal scan |
| `~/gitClones/dotclaude/config/rules/git-workflow.md` | `f7636ab04b17950eacaae3c796b8462a5db82ec6260f84d386fb0b190627073b` | modal scan |
| `~/gitClones/dotclaude/config/rules/information-report.md` | `54484ea2d18dee5baeb87fae6a5ca7acee40c94b2adae7b4eb91b45723844e58` | scope line |
| `~/gitClones/dotclaude/config/rules/single-source-of-truth.md` | `e9418fa2a1dc94490c69327a6bf9771ed46d6008e32d3e73b058073966a83fb7` | one home |
| `~/.claude/CLAUDE.md` | `bdf44cceaef6dce955e76202676f9a3dc3d965e54c094ab584d4b820046a9aea` | global instructions |
| `~/.claude/settings.json` | keys only (`jq keys`, `has("sandbox")`, one plugin boolean). Values that are not booleans were not copied. `has("sandbox")` is false. | settings shape |
| `~/gitClones/dotclaude/config/skills/domain-modeling/SKILL.md` | `7b925d7b1e341a2eeae33ad68a8a8c0ab889a38ddd22a7598e4c240e5a7556a3` | glossary is not a spec |
| `~/gitClones/dotclaude/config/skills/domain-modeling/GLOSSARY-FORMAT.md` | `21dcc40cdec8e151a829b98ab1517c1867bc444e3665134a98c6983411996801` | one word, definition is what it is |
| `~/gitClones/dotclaude/config/skills/python-engineering/py-rules/SKILL.md` | `b242e1f0c3598d378bd0ed1ace0df0e339258d048aa67d8408306b2dfeac1553` | MUST count |
| `~/gitClones/dotclaude/config/skills/cli-engineering/shell-rules/SKILL.md` | `e4fefc5f9186819a07f205c1aaa4aaac9d8a7f0df5ee14dd7305ba67448a79a7` | MUST count |
| `~/gitClones/dotclaude/config/skills/ts-engineering/ts-rules/SKILL.md` | `ef1781ea62a6f6d0c619f71087a068890276126e190c49a15c2606668a5bb2bd` | MUST count |
| `~/gitClones/dotclaude/config/skills/writing-amazing-skills/SKILL.md` | `ec6035e7e9b6a52527c4ab9cc8992ff29021bf752873223111e9544f867953c6` | rules need a transcript |
| `~/gitClones/dotclaude/config/hooks/feedback-surface.sh` | `b1088d6f2a59d849a115d7a8136d9c5a90279dcb04c5aa1a74059807cbd6548e` | no drafting rule |
| `~/gitClones/dotclaude/config/hooks/skill-telemetry.sh` | `da1c6e1a6febe7dd1586db048fe1e3fb46fc14af8fbc775df5dd54a85652ef04` | no drafting rule |
| `research/2026-10-03-hidden-gems/INTEGRATION.md` | `6e5f96db63a741e4ca5058e0a951775481d32968062e761df1dd8e32d45cedfb` | cluster 2 decisions to carry |

Searches (tool: `rg`), 2026-10-04T22:13:18+03:00 and 2026-10-04T22:13:46+03:00:

- `rg -n -i 'precedence|overrides?|wins|take(s)? priority|conflict'` over `config/rules`, `~/.claude/CLAUDE.md`, and `config/skills/*/SKILL.md`. No precedence line in the rules or `CLAUDE.md`. Skill hits are glossary conflicts and one "sample overrides" sentence in `humanizer`, not an instruction-source order.
- `rg -c '\bMUST\b'` on the six rules, `~/.claude/CLAUDE.md`, `py-rules`, `shell-rules`, `ts-rules`: 0 in every file. `\bNever\b`: engineering-discipline 1, py-rules 1, shell-rules 5, ts-rules 3.
- `rg -n '\bshall\b'` over rules, `CLAUDE.md`, and `skills/*/SKILL.md`: no hits.
- `rg -n -i 'subject to|notwithstanding|despite'` over rules and `CLAUDE.md`: no hits.
- `rg -n -i 'precedence|shall|glossary|defined term|subject to'` over `config/hooks/`: no hits.
- `jq -r 'keys[]' ~/.claude/settings.json` and `has("sandbox")`. `enabledPlugins["learning-output-style@claude-plugins-official"]` is `true`. No secret values copied.
- `ls config/rules`: six files, 149 lines. `ls config/hooks`: `feedback-surface.sh`, `skill-telemetry.sh`.
