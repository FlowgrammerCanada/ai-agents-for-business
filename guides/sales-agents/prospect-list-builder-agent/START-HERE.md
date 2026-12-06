# Prospect List Builder — Start Here

## What this builds

A small prospect-research application that collects up to 20 real public business listings from one Google Maps search, removes duplicates and exclusions, applies an evidence-bound fit score, and produces a reviewable local dashboard plus CSV, JSON and Markdown files.

V0 researches organizations. It does not enrich people, scrape reviews, write to a CRM or send outreach.

## Files

| File | Purpose |
|---|---|
| `BUILD-GUIDE.md` | Complete implementation and scope contract |
| `first_prompt.txt` | Prompt for the user's launch agent or coding agent |
| `icp.md` | Offer, buyer, geography, signal and exclusion brief |
| `scoring-rubric.example.csv` | Point rules that must be reviewed before collection |
| `apify-input.example.json` | Capped Google Maps Actor input |
| `app-config.example.json` | App limits, allowlist and file-output defaults |
| `prospect-schema.example.json` | Normalized evidence contract |
| `prospects-template.csv` | Required flat export columns |
| `HTML-REPORT-SPEC.md` | Local dashboard, filters and export requirements |
| `APIFY-SETUP.md` | Token, Actor, pricing and canary guidance |
| `output-template.md` | Human-readable summary structure |
| `sample-output.md` | Fictional example of acceptable specificity |
| `live-canary-summary.json` | Sanitized evidence from the revised guide's capped Actor test |
| `outcome.md` | Binary definition of done |
| `VALIDATION.md` | Structural, behavioral, boundary and export tests |
| `NEXT-DIRECTIONS.md` | Approval-gated V1–V3 upgrades |

## Build path

1. Complete the ICP and offer brief.
2. Choose observable Maps fields that genuinely relate to fit.
3. Review the scoring rubric and exclusions.
4. Confirm the project stack, file locations and secret location.
5. Preview the exact search, location, item cap and charge cap.
6. Approve a three-to-five-item canary.
7. Inspect the returned fields and one scored record.
8. Approve the run of up to 20 places.
9. Review the HTML dashboard and export CSV/JSON evidence.

## Default V0

- one offer and ICP;
- one category/search term;
- one city or region;
- `compass/crawler-google-places` only;
- maximum 20 collected place records;
- file storage: raw JSON, normalized JSON, CSV, Markdown and HTML;
- deterministic evidence-bound scoring;
- no database, reviews lane, contact enrichment, CRM, scheduling or sending.
