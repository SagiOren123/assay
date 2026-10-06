# Fetch log

Protocol written 2026-10-04T22:08:07+03:00. Log opened: 2026-10-04T22:08:21+03:00

Times from `date -Iseconds` in the same command as the action.

## Local copies (reuse of the 2026-10-03 run)

Copied 2026-10-04T22:08:21+03:00 from `research/2026-10-03-hidden-gems/2026-10-03-automation-human-factors/sources/`. Not re-downloaded, so these bytes were not checked against the URLs.

| Time | Path | sha256 |
|---|---|---|
| 2026-10-04T22:08:21+03:00 | `Bainbridge_1983_Automatica.pdf` | `5f26903a9c1ef2745aa94329174fda8ccfcd44780a987cf031458bb43019caec` |
| 2026-10-04T22:08:21+03:00 | `Fitts_1951_ADB815893.pdf` | `9134df5694e0c50d8b247d50df2691bedc2b1fb8817f90636509c61d6cd2381d` |
| 2026-10-04T22:08:21+03:00 | `Sarter_Woods_NASA-CR-177617.pdf` | `e3e0229773b25db220b4481871eba304b81665aa7b0d35ef055cca472bc4f323` |
| 2026-10-04T22:08:21+03:00 | `LeeSee2004.pdf` | `2be788c2cee46e13a403ceba090e94797c409f97a4b1e2dfc13a536b7569bed9` |
| 2026-10-04T22:08:21+03:00 | `Parasuraman_Manzey_2010.pdf` | `004b6b2e212580e7f7de41b00cd2f462c469d8f69626582939c81200570dd731` |
| 2026-10-04T22:08:21+03:00 | `BEA_AF447_final_en.pdf` | `81837d18d1ea504e6a50ff9886394c6bd7466070362baf8961bcc50d4b410c4b` |
| 2026-10-04T22:08:21+03:00 | `AAR1401.pdf` | `842b2947e957b64d948d6a9d38a4aac3203f11f22946906c8e807a94a9508e6f` |
| 2026-10-04T22:08:21+03:00 | `HAR1903.pdf` | `1a0bb130efd50b994a4a20c00d3e35855cb885b37a5c972b365b21a485c43857` |

`pdfinfo` on the Bainbridge copy, same command: Title `PII: 0005-1098(83)90046-8`, 5 pages, Acrobat 3.0 Capture, 630136 bytes. `bin/totext` then produced a readable Automatica text (below). Not re-fetched.

## Text extracts

| Time | Command | Result |
|---|---|---|
| 2026-10-04T22:08:34+03:00 → 2026-10-04T22:08:36+03:00 | `bin/totext` on the eight copied PDFs | wrote the matching `.txt` files |
| 2026-10-04T22:09:47+03:00 | `bin/totext` on `19790007441.pdf` | 601 lines. OCR of a 15-page fragment, not Table 8.2 |
| 2026-10-04T22:11:24+03:00 → 2026-10-04T22:11:25+03:00 | `bin/totext` on `DTIC_ADA057655.pdf` | 8425 lines, 186-page report |

## Web searches (tool: WebSearch)

Issued 2026-10-04T22:10:10+03:00. Returned before the archive metadata fetch at 22:10:43. One stamp for the batch.

| Query | Useful hits |
|---|---|
| `Sheridan Verplank 1978 Human and Computer Control of Undersea Teleoperators ADA057655 pdf` | https://archive.org/details/DTIC_ADA057655 ; DTIC URL reported under maintenance |
| `Sheridan levels of automation "the computer" filetype:pdf 10 levels supervisory control` | MIT OCW lecture slide (secondary reproduction); a handbook chapter. Not used as [P]. Parasuraman, Sheridan & Wickens 2000 did not appear as an open PDF. |
| `Claude Code status line documentation JSON input model permission mode site:code.claude.com OR site:docs.anthropic.com` | https://code.claude.com/docs/en/statusline and https://code.claude.com/docs/en/permission-modes |

## Web fetches

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T22:08:34+03:00 → 22:08:37+03:00 | https://ntrs.nasa.gov/api/citations/19790007441/downloads/19790007441.pdf | fetch-url (sandbox network) | 403 on direct, browser UA, and Wayback. No file. Script printed `1 of 1 URL(s) failed`. |
| 2 | 2026-10-04T22:08:47+03:00 → 22:08:48+03:00 | https://apps.dtic.mil/sti/pdfs/ADA057655.pdf | fetch-url (sandbox network) | 403 on all three tries. rc=69. No file. |
| 3 | 2026-10-04T22:08:55+03:00 → 22:09:18+03:00 | https://apps.dtic.mil/sti/tr/pdf/ADA057655.pdf | fetch-url (full network) | direct 403; browser UA blocked (text/html); Wayback 404. rc=69. No file. |
| 4 | 2026-10-04T22:09:22+03:00 → 22:09:43+03:00 | https://ntrs.nasa.gov/api/citations/19790007441/downloads/19790007441.pdf | fetch-url (full network) | Saved `19790007441.pdf`, sha256 `410751c009d1d43f8e404f8c5ff2b86757467c87408bb8d2d2533e69307f4f31`, 15 pages, 854775 bytes. |
| 5 | same command as row 4 | https://apps.dtic.mil/sti/pdfs/ADA057655.pdf | fetch-url (full network) | direct 403; browser UA blocked; Wayback 403. rc=69 for the pair because this URL failed. |
| 6 | 2026-10-04T22:10:43+03:00 | https://archive.org/metadata/DTIC_ADA057655 | curl | JSON file list. Original PDF `DTIC_ADA057655.pdf`, 7888535 bytes, format Text PDF. Metadata not saved. |
| 7 | 2026-10-04T22:10:55+03:00 → 22:11:19+03:00 | https://archive.org/download/DTIC_ADA057655/DTIC_ADA057655.pdf | fetch-url | Saved. sha256 `8a33de722314353d540dd00a6891846d06ebb84846f05b3fc2a5f4208d9d0dbd`. `pdfinfo`: 186 pages. |
| 8 | same command as row 7 | https://code.claude.com/docs/en/statusline.md | fetch-url | Saved `statusline.md`, sha256 `864afdca0c21ebee9a76d3f87a2773a09e8a0d2859c8f73fb83f6adf91ae689d` |
| 9 | same command as row 7 | https://code.claude.com/docs/en/permission-modes.md | fetch-url | Saved `permission-modes.md`, sha256 `fdb3389e455952dfc7d76d3de21f4ba1ff9cac13c1c3e44cbdddbbe88be4ff38` |

Rows 7–9: rc=0.

## Local inputs (read-only)

Hashed 2026-10-04T22:14:28+03:00. `settings.json` via `jq` for keys, `permissions.defaultMode`, allow-list length, and `has` checks. Allow-rule strings were not printed.

| Path | sha256 | Why |
|---|---|---|
| `~/gitClones/dotclaude/config/rules/delegation.md` | `fe9a0fecc4ed1c3717f8bd1343618ee69b9e2410ffc27d8fadd1a2c70103a248` | facts vs assumptions, INTEGRATION 1.4 |
| `~/gitClones/dotclaude/config/rules/failure-evidence.md` | `61da54335ace0d4002e9ccc1fd703524bce2e83a3d860f1e82e7ab49de5f6d83` | INTEGRATION 3.1 |
| `~/gitClones/dotclaude/config/rules/engineering-discipline.md` | `76b32fe512368b1fe7269c3889ff390bcc3448af7d450971d02a656380e27d13` | INTEGRATION 3.2 |
| `~/gitClones/dotclaude/config/statusline/statusline.sh` | `b17ea2711945f7af245a5388f45e5a7c5d903b92e33ba52c3521ca38be9f979d` | mode and model on screen. `~/.claude/statusline.sh` is a symlink to this file |
| `~/.claude/CLAUDE.md` | `bdf44cceaef6dce955e76202676f9a3dc3d965e54c094ab584d4b820046a9aea` | global instructions |
| `~/.claude/settings.json` | `ff70d2da934f313ee0320a138353c3abdfb83c56499eaa476e2aea663da12318` | keys only |
| `research/2026-10-03-hidden-gems/INTEGRATION.md` | `6e5f96db63a741e4ca5058e0a951775481d32968062e761df1dd8e32d45cedfb` | decisions to carry |

`jq` at the same window: top-level keys include `permissions`, `statusLine`, `hooks`; `has("sandbox")` is false. `permissions` keys are `allow` and `defaultMode`; `defaultMode` is `auto`; `allow` length 1; `deny` and `ask` are absent. `statusLine` keys are `type`, `command`, `refreshInterval`; `type` is `command`. `hooks` keys are `PostToolUse`, `SessionStart`, `UserPromptSubmit`.

Searches (tool: `rg`), hashed with the config at 2026-10-04T22:14:28+03:00:

- `rg -n -i permission ~/gitClones/dotclaude/config/statusline/statusline.sh` — no hits (exit 1). The script reads `.model.display_name` (line 4) and prints it with the git branch (lines 25–28 and 85).
- `rg -n -i 'permission|statusline|sandbox' ~/gitClones/dotclaude/config/hooks ~/.claude/CLAUDE.md` — no hits (exit 1).
- `ls ~/gitClones/dotclaude/config/hooks` — `feedback-surface.sh`, `skill-telemetry.sh`.
- `ls ~/gitClones/dotclaude/config/rules` — `delegation.md`, `engineering-discipline.md`, `failure-evidence.md`, `git-workflow.md`, `information-report.md`, `single-source-of-truth.md`.

Literature `rg` over the `.txt` extracts ran after each extract was written and before this hash. Those calls were not given their own `date -Iseconds` stamp. Queries included: Bainbridge `impossible`, `half an hour`, `fail obviously`, `effects of`; Sheridan `LEVELS OF AUTOMATION`, `FIGURE 8.2`; Fitts `poor monitor`, `auto-pilot`; Sarter `mode error`, `What is it doing`; Lee & See `Design for appropriate`, `information acquisition`; Parasuraman & Manzey `second crewmember`, `first-failure`; HAR `very poor`; AAR `automation reliance`, `HOLD`; BEA `manual aeroplane`, `common failure mode`.

Phrase check  2026-10-04T22:16:56+03:00 (tool: rg): `levels of automation|table 8|offers no assistance|whole job` in `Parasuraman_Manzey_2010.txt` — one hit, "high levels of automation" (line 1242). No reprint of Table 8.2.
