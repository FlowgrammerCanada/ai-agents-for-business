# SEO Opportunity Finder — Start Here

## What this guide builds

A local, evidence-backed application that crawls approved competitor pages and produces ten content opportunities plus one complete brief. V0 uses one bounded Website Content Crawler run and local deterministic analysis. It does not require an LLM.

## Read in this order

1. `BUILD-GUIDE.md` — product boundary, decision gate and workflow.
2. `seo-context.md` — offer, ICP, competitors, existing content and goal.
3. `app-config.example.json` and `apify-input.example.json` — caps and Actor input.
4. `result-schema.example.json`, `page-evidence-template.csv`, `opportunities-template.csv` and `scoring-rubric.example.csv` — data contracts.
5. `HTML-REPORT-SPEC.md`, `PROVIDER-SETUP.md` and `output-template.md` — implementation handoff.
6. `sample-output.md`, `outcome.md`, `VALIDATION.md` and `NEXT-DIRECTIONS.md` — quality bar.

## Default V0

- One offer, ICP, geography and goal.
- Up to three approved competitor domains or blog URL sets.
- One allowlisted Website Content Crawler.
- Three-to-five-page canary; maximum 100 pages total.
- Local raw, normalized, analysis, HTML, Markdown, JSON and CSV files.
- No keyword metrics, ranking claims, analytics, Search Console, database, CMS, publishing or scheduling.

## Build sequence

Inspect the existing project and present the structural decision gate. Use the supplied starter app and local files unless an existing approved stack is clearly better. Validate offline first. Obtain approval for the bounded live crawl before spending credits. Preserve raw pages before analysis and never place `APIFY_TOKEN` in chat, browser code or package files.

## Handoff

The finished app must show the exact competitor scope, reconciliation counts, evidence-backed opportunities, exclusions, Unknowns and limitations. Every recommendation must be specific enough to become a content brief and must state the proof the user still needs to supply.
