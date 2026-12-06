# Build Guide — Customer Review Insights

## Purpose

This user handoff builds a small local evidence workflow for review target research. It is designed for a founder, operator, agency or marketer who needs a trustworthy first decision artifact rather than a large automated system. Read the entire package before coding.

## Outcome

a small, evidence-first review sample for up to three approved places, with recurring themes, explicit unknowns and an improvement brief. The app must preserve raw provider output before normalization or analysis, make every material conclusion traceable, and export the same normalized data shown in the report.

## Best-fit users

Founders, agencies, consultants, product and growth operators, community builders, and small teams who can name the decision this brief should improve.

## Explicit V0 promise

- a small, evidence-first review sample for up to three approved places, with recurring themes, explicit unknowns and an improvement brief.
- One allowlisted Apify Actor: 'compass/google-maps-reviews-scraper'.
- Local raw, normalized, analysis and export files.
- One on-demand run with a three-to-five-item canary before any larger run.
- Evidence-first HTML, Markdown, JSON and CSV outputs where applicable.

## Explicit V0 non-goals

Do not silently add reviewer profiling, personal-data analysis, sentiment certainty, customer identity, attendance, sales attribution, response sending, and claims about all customers from a small sample. A database, Supabase, CRM, scheduler, second LLM API, enrichment provider, messaging channel or publishing step requires a future version and an explicit structural decision.

## Core operating principle

Review count is separate from review text; a repeated theme requires multiple independent review IDs and a point-level evidence trail. Unknown is a first-class value. Missing public evidence is not false, negative, urgent, popular, or qualified. No claim may be stronger than the retained source.

## Required files

Read 'START-HERE.md', this guide, 'review-targets.csv', 'app-config.example.json', 'apify-input.example.json', 'review-schema.example.json', 'review-evidence-template.csv', 'theme-rubric.example.csv', 'HTML-REPORT-SPEC.md', 'APIFY-SETUP.md', 'output-template.md', 'sample-output.md', 'outcome.md', 'VALIDATION.md', 'NEXT-DIRECTIONS.md', and '../../shared/starter-app/README.md'.

## Structural decision gate

Before building, inspect the existing project and show one recommended configuration covering: (1) existing stack versus supplied starter app; (2) exact raw/normalized/analysis/export locations; (3) ignored local secret location for 'APIFY_TOKEN; (4) Actor ID and allowlist; (5) exact query, URLs or target input; (6) canary and full-run caps; (7) absolute charge ceiling; (8) scoring/classification rules; (9) report location; and (10) any proposed database, external system or paid service. Recommend the supplied dependency-free starter app and local files when no existing app is present. Get approval before infrastructure or a billable run.

## Focused interview additions

Ask only what the input brief and existing project do not answer: the decision to improve, approved targets and source lanes, what counts as useful evidence, how to treat missing fields, the desired report destination, and actions that are prohibited. If the user cannot name an observable signal, keep it Unknown instead of inventing a proxy.

## Recommended defaults

Use this guide's example input, the smallest canary, local files, no database, no cookies or private URLs, robots compliance, one query or explicit URL set, and human review before any external action. Use the rubric as a starting point but require the user to approve changes.

## Primary Actor

[Google Maps Reviews Scraper](https://apify.com/compass/google-maps-reviews-scraper)

Actor ID: 'compass/google-maps-reviews-scraper'

The official input schema and pricing were checked on 2026-08-06. The Actor remains the intended provider. Pricing is usage- and plan-dependent; do not promise a fixed cost. See 'APIFY-SETUP.md' and re-open the official input and pricing pages immediately before a live run.

## Configure screen

Replace the generic JSON editor with guide-specific fields for the approved input, then display a read-only run summary: exact one to three approved Google Maps place URLs or place IDs, Actor and allowlist, item/input caps, disabled add-ons, poll timeout, absolute charge ceiling, output location, and stop behavior. Validate URLs/queries, duplicates, required focus, cap ranges and disallowed fields before Run. Run requires explicit confirmation.

## Backend workflow

1. Load and validate the input brief.
2. Apply the Actor allowlist, server-side caps, disabled add-ons, poll timeout and charge ceiling; never rely on client controls.
3. Build the exact provider input from approved fields only.
4. Start one run; never retry a paid run automatically.
5. Save the untouched provider dataset to 'data/raw/<run-id>.json' before parsing or analysis.
6. Normalize to the schema with stable 'runId', 'recordId', 'evidenceId', source identifiers, field-level evidence paths and ISO collection timestamps.
7. Deduplicate only with a documented stable key; retain duplicate links and reconciliation counts.
8. Analyze and classify using the rubric. Every score point or classification reason cites evidence IDs; conflicts and Unknowns remain visible.
9. Write analysis separately, render HTML/Markdown/JSON/CSV from the same normalized data, and retain failures/exclusions.

### Current Actor input mapping

Use the exact fields in 'apify-input.example.json; do not copy stale defaults. For Website Content Crawler, explicit URLs use 'maxCrawlDepth: 0', a small 'maxCrawlPages', 'crawlerType: playwright:adaptive' or 'cheerio' as configured, 'respectRobotsTxtFile: true', 'useSitemaps: false', 'useLlmsTxt: false', and no cookies or custom auth headers. For Instagram, use 'resultsType: posts', 'directUrls', 'resultsLimit', a UTC-aware 'onlyPostsNewerThan', 'skipPinnedPosts: true', and no comments/stories/mentions. For Google Maps Reviews, use 'startUrls' or 'placeIds', 'maxReviews', 'reviewsSort: newest', optional 'reviewsStartDate' only with newest sort, 'reviewsOrigin: google', and 'personalData: false'. For Google Search, use one newline-delimited 'queries' value and 'maxPagesPerQuery: 1; keep AI Overview, AI Mode, third-party search, ads, leads enrichment, email verification and website-page add-ons off.

## Secret handling

Use an ignored local '.env' or the user’s existing secret manager. The browser never receives 'APIFY_TOKEN'. Never paste, print, log, export, or copy secrets into this guide, reports, fixtures, raw evidence or chat.

## Canary

After offline validation and paid approval, run only the configured three-to-five-item canary. Preserve raw output, observed fields, run ID, dataset ID, provider usage and actual cost when returned. Stop on auth, billing, cap, policy, empty-result or schema failure. Do not retry automatically. If no public result exists, label the canary structural-only or revise scope with the user.

## Raw-data preservation

Raw data is immutable and saved before normalization. Never overwrite it with cleaned text. Keep the original record, source URL/identifier, request scope, collection timestamp, run ID, record index, provider status and failure message. Exclude raw live datasets from user downloads unless explicitly sanitized.

## Normalization contract

Every normalized record has stable IDs, source URL or returned source identifier, source type, collection time, public-scope flag, raw record pointer, evidence list, and explicit Unknown fields. Evidence objects include 'evidenceId', 'fieldPath', 'quoteOrValue', 'sourceUrlOrId', 'rawRecordIndex', and 'collectedAt'.

## Evidence, scoring and classification

Classifications are deterministic and versioned in 'theme-rubric.example.csv'. Each point has a rule, maximum, actual value, evidence IDs and rationale. Do not award points for absence, popularity, sentiment certainty, purchase intent, attendance, budget, revenue, headcount, technology, customer pain or identity. Separate direct facts, derived counts, interpretation and recommendation.

## Failure handling

Show visible states for invalid input, no results, partial results, provider failure, timeout, billing/charge-cap rejection, blocked page, duplicate-only result, schema drift and missing source URL. Preserve the raw error envelope without secrets. A failed or missing source never becomes a negative finding.

## Output and export contract

The report, JSON, CSV and Markdown exports must derive from the same normalized run. Include run metadata, exact scope, reconciliation counts, findings, evidence detail, unknowns, duplicates, exclusions, errors, methodology, limitations and prohibited-inference note. Escape untrusted text, allow only safe HTTP(S) source links, and provide browser Print / Save as PDF.

## Dashboard requirements

Build a responsive non-technical report with a scope header, reconciliation cards, overview findings, sortable/filterable results, expandable evidence and score/classification detail, exclusions/duplicates/unknowns/errors, methodology and limitations, JSON/CSV/Markdown downloads, and Print / Save as PDF.

## Acceptance test

one real place run with raw reviews saved first, themes tied to review IDs, unknowns visible, Markdown/CSV exports usable, and personalData disabled. Also test an invalid input and a provider-empty or partial-result fixture; both must remain visible and produce no invented finding. Run the guide-specific validator and the pack validator.

## Exact success condition

The build is ready only when every binary criterion in 'outcome.md' passes against deterministic offline fixtures and, after approval, the real canary is either passing with retained evidence or explicitly labelled structural-only with the reason.

## Stop condition

Stop after the smallest useful V0 passes. Do not continue into future versions, paid add-ons or external actions.

## Roadmap

- **V1:** broader approved review sources and longer time windows.
- **V2:** cross-run theme history and human-reviewed response drafts.
- **V3:** location-level operations workflow with approval gates.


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
