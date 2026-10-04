# Fetch log

| # | Access time | URL | Method | Result |
|---|---|---|---|---|
| 1 | 2026-10-04T12:39:18+03:00 | https://www.bmj.com/content/372/bmj.n71 | fetch-url | FAILED exit 69: 1 of 1 URL(s) failed |
| 2 | 2026-10-04T12:39:25+03:00 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8005924/ | fetch-url | saved `PMC8005924.html` |
| 3 | 2026-10-04T12:39:25+03:00 | https://pmc.ncbi.nlm.nih.gov/articles/PMC442179/ | fetch-url | saved `PMC442179.html` |
| 4 | 2026-10-04T12:39:25+03:00 | https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions | fetch-url | saved `documenting-architecture-decisions.html` |
| 5 | 2026-10-04T12:39:26+03:00 | https://raw.githubusercontent.com/adr/madr/main/template/adr-template.md | fetch-url | saved `adr-template.md` |
| 6 | 2026-10-04T12:39:26+03:00 | https://www.dni.gov/files/documents/ICD/ICD-203.pdf | fetch-url | saved `ICD-203.pdf` |
| 7 | 2026-10-04T12:39:36+03:00 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7839230/ | fetch-url | saved `PMC7839230.html` |
| 8 | 2026-10-04T12:39:41+03:00 | https://www.acm.org/publications/policies/artifact-review-and-badging-current | fetch-url | FAILED exit 69: 1 of 1 URL(s) failed |
| 9 | 2026-10-04T12:39:48+03:00 | https://www.cos.io/initiatives/registered-reports | fetch-url | saved `registered-reports.html` |
| 10 | 2026-10-04T12:39:48+03:00 | https://one.oecd.org/document/env/mc/chem(98)17/en/pdf | fetch-url | FAILED exit 69: 1 of 1 URL(s) failed |
| 11 | 2026-10-04T12:40:15+03:00 | https://www.oecd.org/en/publications/oecd-principles-on-good-laboratory-practice_9789264078536-en.html | fetch-url | saved `oecd-principles-on-good-laboratory-practice_9789264078536-en.html` |
| 12 | 2026-10-04T12:40:18+03:00 | https://ntp.niehs.nih.gov/sites/default/files/iccvam/suppdocs/feddocs/oecd/oecd_glpcm.pdf | fetch-url | saved `oecd_glpcm.pdf` |
| 13 | 2026-10-04T12:40:20+03:00 | https://community.cochrane.org/sites/default/files/uploads/MECIR%20Version%20February%202022.pdf | fetch-url | FAILED exit 69: 1 of 1 URL(s) failed |
| 14 | 2026-10-04T12:40:39+03:00 | https://web.archive.org/web/2024id_/https://www.acm.org/publications/policies/artifact-review-and-badging-current | fetch-url | saved `artifact-review-and-badging-current.html` |
| 15 | 2026-10-04T12:40:45+03:00 | https://training.cochrane.org/handbook/current/chapter-iii | fetch-url | saved `chapter-iii.html` |

## Notes on rows (added during the run, 2026-10-04)

- Row 1 (BMJ): direct + browser UA + Wayback all failed ("[wayback] HTTP/network failure"). Same article read from PMC (row 2, PMC8005924, BMJ Open Access copy).
- Row 8 (ACM direct): HTTP 403 to `curl -A Mozilla/5.0` as well. Row 14 is the Wayback raw copy (`2024id_` = snapshot nearest 2024; page self-identifies as "Version 1.1 - August 24, 2020").
- Row 10 (one.oecd.org): failed all three routes. Row 11 (oecd.org landing page) saved via the Wayback fallback; it is metadata only (title, DOI 10.1787/9789264078536-en, 26 January 1998, 41 pp.). Row 12 is the full text: the ENV/MC/CHEM(98)17 document as mirrored by NIEHS/NTP (US government), cover page matches the OECD symbol.
- Row 13 (MECIR Feb 2022 PDF): blocked ("[wayback] blocked (text/html)"). Not retried; MECIR specifics in this run are [S] via Cochrane Handbook ch. III, or [U].
- Not attempted (time budget): PRISMA website checklist download (the 27-item checklist is Table 1 of row 2), PRISMA-P, OSF preregistration template, Medawar 1963.

## Web searches (WebSearch tool, 2026-10-04)

| Query | Used result |
|---|---|
| `OECD Principles on Good Laboratory Practice ENV/MC/CHEM(98)17 pdf` | ntp.niehs.nih.gov mirror (row 12); oecd.org landing (row 11) |
| `Cochrane MECIR standards reporting of new Cochrane reviews` | community.cochrane.org MECIR PDF URL (row 13, failed) |

Other URLs were typed from known canonical locations (PMC IDs, cognitect blog path, MADR repo path, dni.gov ICD path, cos.io, acm.org, training.cochrane.org handbook).

## Added after the run

- 2026-10-04: the MECIR PDF (Version August 2023, revised 2024-04-08) was supplied by the user from a manual browser download, so row 13 is resolved. Saved as `sources/MECIR-2023-08-rev-2024-04-08.pdf`. It is a newer version than the Feb 2022 URL that row 13 tried.
- 2026-10-04: the user supplied 14 downloaded files. Kept 5 in `sources/` (see INDEX): PRISMA-S publisher PDF, PRISMA 2020 E&E (bmj n160), the PRISMA 2020 checklist and expanded checklist, OECD GLP 2005 book. Not kept:
  - `oecd_glpcm.pdf`: identical (same sha256) to the existing mirror copy.
  - `ACM Publications Policies and Procedures.html`: the policy index page, which only links to the badging policy, so the ACM claims still rest on the Wayback snapshot.
  - ACM Code of Ethics booklet: not relevant to this run.
  - PRISMA 2020 flow-diagram `.docx` templates (4) and the examples supplement: not cited.
- 2026-10-04: the user supplied a browser save of the live ACM badging page (acm.org had returned 403). Kept as `sources/acm-badging-v1.1-live.html` with a text extract. The `_files` asset folder (9.2 MB of images and scripts) was not kept.
