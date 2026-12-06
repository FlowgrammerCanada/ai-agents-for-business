# Build Guide 5 — SEO Opportunity Finder

## Purpose

Build a local research application that crawls a bounded competitor set, identifies topics and customer problems those pages cover, compares the evidence with the user’s offer and existing content, and produces ten prioritized content opportunities plus one complete brief for the best opportunity.

## Outcome

The V0 delivers a useful content backlog, not a fabricated keyword report. It preserves raw pages before analysis, cites every competitor-coverage observation, separates direct competitors from directories and publishers, and explains what proof or input the user still needs to supply.

## Best-fit users

Founders, content marketers, agencies, publishers, consultants and service businesses planning lead-generation, authority, local-discovery or product-education content.

## Explicit V0 promise

- One offer, ICP, geography and business goal.
- Up to three approved competitor domains or a predefined set of blog URLs.
- One Website Content Crawler Actor, maximum 100 pages total.
- Ten evidence-backed opportunities and one complete content brief.
- Local JSON, HTML, Markdown and CSV outputs.

## Explicit V0 non-goals

Do not add keyword volume, CPC, rankings, difficulty, backlinks, Search Console, analytics, a CMS, publishing, scheduling, a database, a second paid research provider, an LLM API, or claims of traffic potential. Put those in `NEXT-DIRECTIONS.md`.

## Core operating principle

Call these content opportunities, not keyword opportunities, unless the user supplies actual keyword data. A competitor page is evidence that a page exists and covers a topic; it is not evidence of ranking, traffic, conversion or superiority. Favor topics tied to an actual customer decision and offer. Do not copy competitor language or structure.

## Required files

Read `START-HERE.md`, `seo-context.md`, `BUILD-GUIDE.md`, `first_prompt.txt`, `app-config.example.json`, `apify-input.example.json`, `result-schema.example.json`, `page-evidence-template.csv`, `opportunities-template.csv`, `scoring-rubric.example.csv`, `HTML-REPORT-SPEC.md`, `PROVIDER-SETUP.md`, `output-template.md`, `sample-output.md`, `outcome.md`, `VALIDATION.md`, `NEXT-DIRECTIONS.md`, and `../../shared/starter-app/README.md`.

## Structural decision gate

Before coding, inspect the user project and present one recommended configuration covering: existing stack or supplied starter app; raw, normalized, analysis and export locations; ignored local `APIFY_TOKEN` location; Actor ID and allowlist; exact competitor domains or URLs; page depth and total cap; absolute charge ceiling; topic/offer scoring rules; report location; and any proposed database, external system or paid service. Recommend local files and the supplied starter app when no existing stack is present. Get approval before infrastructure or a billable run.

## Interview additions

Ask only unanswered questions: target business and public website, offer and ICP, geography, customer problems, approved competitor domains or URLs, existing pages/topics to avoid, goal selector, page types, exclusions, desired CTA, proof available, and what the tool must never do. If a signal is not observable in collected public pages or supplied context, mark it Unknown.

## Recommended defaults

Use three competitors, homepage plus relevant service/blog/product pages, `maxCrawlDepth: 1`, 25 pages per competitor and 100 total, `playwright:adaptive` when rendering is needed or `cheerio` for static pages, robots compliance, no sitemap expansion, no cookies, no auth headers, and a $0.50 maximum charge ceiling. Start with three to five pages as the canary.

## Primary Actor

[Website Content Crawler](https://apify.com/apify/website-content-crawler)  
Actor ID: `apify/website-content-crawler`

Official input schema: [current input schema](https://apify.com/apify/website-content-crawler/input-schema). Official pricing: [current pricing](https://apify.com/apify/website-content-crawler/pricing). Verification date: 2026-08-06. Pricing is variable Compute Units and proxy usage; do not state a fixed per-page price. Recheck before a live run.

## Configure screen

Show editable fields for offer, ICP, geography, goal, competitor domains/URLs, allowed page types, excluded paths, existing site URLs/topics, crawl depth, page cap, canary/full-run selector and charge ceiling. Show the exact Actor input, allowlist, cap, disabled settings, output path and projected maximum before Run. Reject private/authenticated URLs, duplicate domains, invalid URLs, caps over 100 and blank business context. Require explicit Run confirmation.

## Backend workflow

1. Load and validate `seo-context.md` and the approved competitor scope.
2. Enforce the Actor allowlist, URL/domain boundary, depth/page caps, poll timeout and charge ceiling server-side.
3. Build `startUrls` from approved public roots or explicit URLs. Use `maxCrawlDepth`, `maxCrawlPages`, `respectRobotsTxtFile: true`, `useSitemaps: false`, `useLlmsTxt: false`, and `proxyConfiguration: {"useApifyProxy": true}`. Send no cookies or custom auth headers.
4. Start one run and never automatically retry a paid run.
5. Save the untouched dataset to `data/raw/<run-id>.json` before parsing.
6. Normalize each page into stable records with run ID, record ID, evidence IDs, company/domain, URL, canonical URL when returned, title, headings, description, page type, text/Markdown, collection time and raw-record index.
7. Deduplicate by canonical URL where available, otherwise normalized source URL. Retain duplicates and reconciliation counts.
8. Extract topics, customer problems, offers, proof types, page formats and calls to action. Keep direct competitors separate from directories, publishers, communities, marketplaces, government sources and research pages.
9. Compare observed coverage with the supplied offer, ICP and existing-content exclusions. Never infer ranking, traffic, revenue, demand or customer pain from page presence alone.
10. Score opportunities using `scoring-rubric.example.csv`; every point records the rule, observed value, evidence IDs and rationale.
11. Produce ten opportunities and one complete brief. Store analysis separately from raw data and render all exports from the normalized run.

## Secret handling

Use the existing secret manager or an ignored local `.env` containing `APIFY_TOKEN`. Never paste it into chat, browser code, logs, reports, fixtures or package files. Never send cookies, private URLs or authorization headers to the Actor.

## Evidence model

Every material observation must cite one or more evidence IDs. Each evidence object contains `evidenceId`, `recordId`, `fieldPath`, `quoteOrValue`, `sourceUrlOrId`, `rawRecordIndex` and `collectedAt`. Unknown is explicit. A missing competitor page is not proof that the competitor lacks the topic. A page’s presence is not proof it performs well.

## Scoring and classification contract

Use deterministic, versioned rules: ICP/business relevance, connection to an actual offer, observed competitor coverage, target-site gap, evidence strength, proof readiness and estimated implementation effort. Do not award points for fake volume, rankings, difficulty, traffic, conversion, urgency or purchase intent. A high score means “worth reviewing first,” not “will rank” or “will convert.”

## Canary

After offline validation and combined paid approval, crawl three to five approved public pages. Retain raw data, observed fields, run/dataset IDs, actual usage/cost when returned, and a sanitized summary. Stop on authentication, billing, cap, timeout, blocked page, empty result or schema drift. Do not retry automatically. If no pages are returned, label the canary failed/structural-only; never turn absence into a content gap.

## Raw data and normalization

Raw data is immutable and saved first. Use `data/raw`, `data/normalized`, `data/analysis` and `outputs/<run-id>`. The run manifest records scope, normalized input hash, Actor, caps, rubric version, start/end times and status. Exports share the same record IDs, evidence IDs and reconciliation counts.

## Output and dashboard

The HTML report must show run metadata, requested/returned/normalized/duplicate/excluded/error counts, an opportunity table with filters, evidence detail, content-gap map by funnel stage or customer problem, and a top-opportunity detail view containing audience, angle, title options, outline, CTA, proof requirements and internal links. Include Markdown brief, JSON, CSV backlog and browser Print / Save as PDF. Escape all untrusted text and allow only safe HTTP(S) links.

## Failure handling

Show visible invalid-input, empty, partial, duplicate, provider-error, timeout, blocked-page, missing-text and schema-drift states. Preserve failures without secrets. A failed or missing page must not become a negative finding. Do not silently add a database, keyword tool, CMS, scheduler, publishing action or second provider.

## Acceptance test

1. Collect at least three real approved public pages and display their source URLs.
2. Preserve raw pages before analysis.
3. Produce ten opportunities with explicit business rationale and evidence IDs.
4. Produce one complete brief with audience, angle, outline, CTA, proof requirements and evidence.
5. Confirm no fabricated volume, traffic, ranking, difficulty or conversion claim appears.
6. Open HTML, Markdown, JSON and CSV exports and verify reconciliation.
7. Test invalid, empty, partial and adversarial fixtures; no invented gap may appear.

## Stop condition

Stop when one useful ten-opportunity backlog and one evidence-backed brief pass. Keyword data, Search Console, target-site analytics, drafting and publishing are future versions.

## Roadmap

- **V1:** Add a user-approved keyword-data provider after V0 proves useful.
- **V2:** Add an approved target-site/Search Console export and compare owned coverage.
- **V3:** Convert approved briefs into human-reviewed drafts and an approval-gated CMS handoff.


## Implementation detail: data flow and identities

Treat the run as an auditable event, not a loose prompt. Create a local run manifest before the provider call containing the approved scope, normalized input hash, Actor ID, cap settings, rubric version, application version and collection start time. Assign a stable runId that does not depend on the provider. For each returned record assign a recordId based on the run and raw index, and assign evidence IDs only to retained source-backed fields. A source URL or provider identifier is required for a material fact; if unavailable, store the value as Unknown and explain why.

Keep these layers separate: data/raw/<runId>.json for untouched provider records; data/normalized/<runId>.json for schema-conforming records and evidence; data/analysis/<runId>.json for derived counts and rationales; and outputs/<runId>/ for HTML, Markdown, JSON and CSV exports. A crash after collection must leave the raw file usable. Add a run status of running, succeeded, partial, empty or failed and show it in the dashboard.

## Implementation detail: normalization and deduplication

Normalize dates to ISO 8601 while retaining the provider’s original date string. Normalize URLs only when the original URL is retained in raw data; never merge records solely because titles look alike. Choose a guide-specific deduplication key and document it in code and the report: canonical page URL, post ID plus account, review ID plus place, or result URL plus query. Keep duplicates in raw data and write a duplicate-of pointer so reconciliation explains the reduced primary count.

Do not coerce missing values to false, zero, negative, low confidence or not relevant. Use Unknown, Not returned, Not applicable or Failed to collect as distinct states where interpretation changes. A source with no text is a collection limitation, not evidence that the subject lacks the thing being researched.

## Implementation detail: judgment and evidence

The analysis layer must be deterministic for the same normalized fixture. Put rubric version, rule ID, point value, observed value, evidence IDs and rationale beside every score or classification. If a rule requires two independent records, enforce that requirement. If a finding is an interpretation, label it as a hypothesis and show the facts it depends on. If sources conflict, preserve both and lower confidence.

Keep the domain distinctions visible: a competitor page is not proof of strategy; social engagement is not proof of business performance; a review count is not review text; a listing is not attendance or demand; a news mention is not commercial intent; and a public organization record is not a qualified person or permission to contact them.

## Deterministic fixture set

Create local fixtures before live work: a success fixture with multiple records and an Unknown; a duplicate fixture proving the stable key and reconciliation counts; a partial fixture with one valid record and one provider error; an empty fixture with valid scope and no records; an invalid-input fixture that never calls the Actor; and an adversarial fixture containing unsupported claims or a missing source URL. The validator must demonstrate raw-before-analysis, unsupported-claim downgrading, matching export IDs, and visibly distinct empty/partial states. Fictional fixtures are not live evidence.

## Export and report reconciliation

Build HTML, Markdown, JSON and CSV from one normalized representation. They must share run ID, record IDs, status/classification, evidence IDs and source references. The report header must show requested, returned, normalized, duplicate, excluded, Unknown and error counts. CSV headers must be unique, untrusted text safely quoted, Unknown values preserved, and source URL or identifier included. JSON must include schema version and run manifest. Methodology must state exact scope, lookback, Actor, cap, charge ceiling, disabled add-ons, collection time, rubric version, source coverage and limitations. Add browser Print / Save as PDF, but do not print, send or publish automatically.

## Operator stop rules

Stop for a scope decision when the user supplies a private URL, personal account, contact list, enrichment request, new platform, second Actor, paid add-on, unbounded query, database, CRM destination or publishing/messaging action. Stop without retry on billing, authentication, policy, quota, timeout or schema errors. Preserve the sanitized error and approved input. A failed page or missing record must not become a negative business conclusion. After V0, record the canary evidence and one sentence on which decision improved before discussing the roadmap.
