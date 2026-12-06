# Build Guide 2 — Prospect List Builder

## Purpose

Use this guide with a launch agent, Codex or another capable coding agent to build a small prospect-research application that finds real organizations, explains why they may fit one offer and leaves a clean evidence trail for human review.

The point is not to create the largest lead list. The point is to create a small list that someone can trust.

## Outcome

Create a scored list of up to 20 real public organizations matching one reviewed ICP, with a source link, transparent point-level fit evidence, clearly labelled unknowns and one honest conversation angle per qualified target.

The completed build produces:

- a friendly local HTML review dashboard;
- `prospects.csv` with one organization per row;
- normalized JSON with score and evidence objects;
- retained raw Actor output;
- a Markdown summary of patterns, exclusions, duplicates and collection gaps.

## Best for

- agencies and consultants;
- B2B founders;
- recruiters researching organizations rather than people;
- local service businesses;
- partnership and sponsorship research;
- operators testing a new market or category.

## V0 promise

V0 contains:

- one offer;
- one ideal customer profile;
- one category/search term;
- one city or region;
- one public discovery lane: Google Maps;
- one allowlisted Apify Actor;
- a three-to-five-place canary;
- a maximum full run of 20 collected place records;
- deterministic, evidence-bound scoring;
- organization-level public business data only;
- local file outputs.

## V0 is not

Do not expand V0 into:

- contact or lead enrichment;
- employee, email or LinkedIn discovery;
- review-text scraping;
- prospect-website crawling;
- private or gated data collection;
- inferred revenue, headcount, budget, technology, pain or buying intent;
- an AI competitor-analysis add-on;
- a database-backed prospecting platform;
- a CRM integration;
- outreach message generation or sending;
- recurring monitoring or scheduling.

Place these upgrades in `NEXT-DIRECTIONS.md`. Do not create a database or add another paid service unless the user makes a separate structural decision.

## Core principle

Every qualification point must answer two questions:

1. Which approved rule awarded these points?
2. Which saved public evidence supports the rule?

If either answer is missing, award zero and mark the signal `Unknown`.

Absence is not automatically evidence of need. A missing website does not prove the company wants a website. A lower rating does not reveal why customers were dissatisfied. A public phone number does not reveal a buyer or permission to contact them.

## Primary Actor

[Google Maps Scraper](https://apify.com/compass/crawler-google-places)  
Actor ID: `compass/crawler-google-places`

The Actor can perform enrichment, scrape reviews and run other paid add-ons, but those features are outside V0 and must remain explicitly disabled.

Actor fields, defaults and pricing can change. The builder must inspect the current [input schema](https://apify.com/compass/crawler-google-places/input-schema) and [pricing page](https://apify.com/compass/crawler-google-places/pricing) before the canary. Do not silently copy old pricing into a live run.

## Required package files

- `START-HERE.md`
- `BUILD-GUIDE.md`
- `first_prompt.txt`
- `icp.md`
- `scoring-rubric.example.csv`
- `apify-input.example.json`
- `app-config.example.json`
- `prospect-schema.example.json`
- `prospects-template.csv`
- `HTML-REPORT-SPEC.md`
- `APIFY-SETUP.md`
- `output-template.md`
- `sample-output.md`
- `outcome.md`
- `VALIDATION.md`
- `NEXT-DIRECTIONS.md`
- the shared starter application when it is included in this guide.

## Structural decision gate

Before implementation, inspect the existing project and present one recommended configuration. Confirm:

1. whether to customize the supplied starter app or use an existing project stack;
2. where raw, normalized and exported files will be written;
3. the ignored local secret file or existing secret manager for `APIFY_TOKEN`;
4. the exact Actor ID and allowlist;
5. the exact search term;
6. the exact location query;
7. canary and full-run item caps;
8. the absolute Actor charge ceiling;
9. the score rules and tier thresholds;
10. the report location.

Explain tradeoffs briefly, recommend the smallest option and get approval before creating infrastructure or starting a billable run.

Recommended default:

- use the supplied dependency-free Node starter app when no app exists;
- otherwise use the user's existing stack;
- store V0 results as local files;
- use no database;
- use one Maps Actor;
- canary with 5 places;
- full run capped at 20;
- output raw JSON, normalized JSON, CSV, Markdown and HTML;
- require an explicit Run confirmation screen.

## Interview additions

Ask only the questions that are still unanswered after reading the project and `icp.md`.

### Offer and buyer

1. What is the offer and what outcome does it create?
2. Which type of organization benefits most?
3. Which category and geography should the first list cover?
4. What makes an organization a poor fit?

### Observable qualification

5. Which facts visible in a Google Maps place record actually relate to fit?
6. Which categories count as exact, adjacent or excluded?
7. Does the address have to fall inside a strict city boundary?
8. Which service attributes or listing facts matter to the offer?
9. What should happen when a field is absent?
10. Which rules are hard exclusions rather than point deductions?

### Output and boundaries

11. Which CSV fields are required?
12. Who reviews the results?
13. Should a conversation angle be omitted when evidence is thin?
14. Where should the files be stored?
15. What should never happen automatically?

If the user cannot define an observable signal, do not manufacture one. Build the first list around category and geography fit, label it preliminary and use the result to improve the rubric.

## ICP and query design

The first run should use a single plain-language term someone would type into Google Maps, plus a separate location field.

Good:

- search: `commercial HVAC contractor`
- location: `Toronto, Ontario, Canada`

Avoid combining several markets or categories in one run. Avoid synonyms that mostly return the same places. Do not use strict Actor category filters by default: the Actor documentation warns that category filters can create false negatives when businesses use different category labels. Collect the capped results, retain the raw category data and qualify them transparently afterward.

The Configure screen must preview the exact search, location and result cap before Run.

## Configure screen

Show editable fields for:

- offer summary;
- ICP summary;
- search term;
- location;
- language;
- approved categories;
- observable good-fit signals;
- disqualifiers;
- scoring rule table;
- tier thresholds;
- canary/full-run selector;
- item cap;
- absolute charge cap.

Also show these locked safety settings:

- Actor: `compass/crawler-google-places`;
- place details: off;
- contacts enrichment: off;
- lead enrichment: zero;
- email verification: off;
- social enrichment: off;
- reviews: zero;
- reviewer personal data: off;
- images: zero;
- web results: off;
- AI competitor analysis: off;
- CRM and sending: unavailable.

The Run button opens a confirmation summary. No Actor run starts until the user confirms the query, location, cap and maximum charge.

## Actor input mapping

Map the form to:

- `searchStringsArray`: exactly one reviewed search term;
- `locationQuery`: exactly one reviewed location;
- `maxCrawledPlacesPerSearch`: 1–5 for canary or up to 20 for full run;
- `language`: user choice, default `en`;
- `scrapePlaceDetailPage`: `false`;
- `scrapeContacts`: `false`;
- `scrapeSocialMediaProfiles`: every platform `false`;
- `maximumLeadsEnrichmentRecords`: `0`;
- `verifyLeadsEnrichmentEmails`: `false`;
- `maxReviews`: `0`;
- `scrapeReviewsPersonalData`: `false`;
- `maxImages`: `0`;
- `includeWebResults`: `false`;
- `enableCompetitorAnalysis`: `false`;
- `maxCompetitorsToAnalyze`: `0`.

Enforce the Actor allowlist, input caps, poll timeout and charge ceiling on the server. Client-side controls are not sufficient.

## Secret handling

- Never ask the user to paste `APIFY_TOKEN` into chat.
- Use the project's established secret manager when one exists.
- Otherwise create an ignored local `.env` and document the exact path and variable name.
- Never send the token to browser JavaScript.
- Never print the token in logs or error messages.
- Never copy `.env` into the downloadable guide or output folder.

See `APIFY-SETUP.md`.

## Canary before the full run

Run three to five places first. The canary passes when:

- the Actor succeeds;
- the dataset contains at least one place when the market has public results;
- the raw file is saved before processing;
- the observed field names are recorded;
- place name, Maps URL or place ID, category and location normalize correctly;
- all prohibited enrichment/review fields are absent or empty;
- one prospect can be scored with visible rule/evidence links;
- actual usage is recorded when Apify returns it;
- the projected scope remains acceptable.

If authentication, billing or input validation fails, stop. Do not retry a paid run automatically. If the canary returns no places, revise the query with the user rather than increasing scope silently.

## Storage contract

V0 uses files:

```text
data/
  runs.json
  raw/<local-run-id>.json
  normalized/<local-run-id>.json
  analysis/<local-run-id>.json
outputs/<local-run-id>/
  prospects.csv
  summary.md
  prospects.html
```

Write raw output first and never overwrite it during analysis. Every later record includes `run_id`, `raw_record_index` and stable source identifiers so the reviewer can trace it back.

Do not create a database for V0. If later versions need cross-run querying, prefer an existing approved database. If none exists, recommend SQLite and ask before implementing it.

## Normalization contract

Normalize without strengthening the claim:

- `company_name` from the public place title;
- `place_id` when present;
- `maps_url` from the returned Maps URL;
- `website` as returned;
- `normalized_domain` using lowercase hostname without `www`, path or tracking parameters;
- primary and secondary categories;
- full address and available city/region/postal/country fields;
- public business phone as returned;
- rating and review count as numeric values when present;
- description and relevant `additionalInfo` values when returned;
- temporarily/permanently closed flags;
- collection timestamp;
- raw record index.

Missing fields become `null` or `Unknown`. Do not turn them into `false` unless the source explicitly supplies `false`.

## Deduplication order

Deduplicate conservatively:

1. same non-empty normalized website domain;
2. otherwise same non-empty place ID;
3. otherwise exact normalized company name plus normalized street address.

Do not merge two locations merely because they share a brand name. Preserve the retained record, removed record and match reason in a duplicates list. If the ICP targets locations, each location may remain a separate prospect; decide this before the run.

## Exclusions

Apply approved hard exclusions before scoring. Examples may include:

- permanently closed listing;
- outside the approved geography;
- explicitly excluded category;
- franchise/chain when the ICP requires independent businesses;
- duplicate according to the approved location/account rule.

Every exclusion needs an evidence ID and a short reason. Ambiguity goes to manual review, not automatic exclusion.

## Scoring contract

Use `scoring-rubric.example.csv` as a starting point and customize it before the canary.

Recommended Maps-only 100-point model:

| Dimension | Points | What it measures |
|---|---:|---|
| Category fit | 0–35 | Match to approved ICP category labels |
| Geography fit | 0–15 | Listing location inside the approved market |
| Offer-relevant visible signals | 0–30 | Explicit Maps fields connected to the offer |
| Evidence completeness | 0–10 | Enough stable source data to trust the assessment |
| Public reachability | 0–10 | Public business website and/or phone is present |

This score estimates observable fit and research confidence. It does not estimate willingness to buy.

For every rule store:

- rule ID;
- dimension;
- maximum points;
- points awarded;
- status: `supported`, `not_supported` or `unknown`;
- evidence IDs;
- one-sentence rationale.

Rules:

- Unknown always earns zero.
- Do not deduct extra points for the same missing fact in multiple dimensions.
- Do not award points from the search term alone; use the returned record.
- Rating or review count may be a fit signal only when the user explains why it relates to the offer.
- Review count is not review content.
- No rule may infer pain, urgency, budget, headcount, revenue, technology, contact identity or intent.
- Score weights must total exactly 100.

Recommended tiers:

- `High`: 75–100, with category/geography support and at least one supported offer-relevant signal;
- `Medium`: 55–74;
- `Research`: below 55 or insufficient evidence;
- `Excluded`: removed by an approved hard rule.

Do not force a minimum number of High targets. Zero High targets can be a valid result.

## Evidence model

Give each observation a stable ID such as `E-Q02-001`.

Each evidence object includes:

- evidence ID;
- run and prospect IDs;
- source type: `google_maps_place`;
- source URL;
- field path;
- observed value or short excerpt;
- collection timestamp;
- raw record index.

Do not create a source URL by guessing. If the Actor does not return a usable URL, use the returned place ID only and label the URL unavailable.

## Conversation angle

A conversation angle is one sentence explaining a legitimate connection between an observed public fact and the offer. It is not a cold email, accusation or statement of intent.

Acceptable pattern:

> The listing explicitly offers online appointments, so a conversation could explore whether the current booking-to-follow-up workflow creates manual work.

Unacceptable:

> They are losing leads because their follow-up is broken.

Requirements:

- cite at least one evidence ID;
- use cautious language such as “could explore”;
- make no claim stronger than the source;
- omit the angle when the offer connection is weak;
- never name or infer a decision-maker.

V0 does not generate a message or contact anyone.

## Backend workflow

1. Read and validate the ICP, exclusions and point rules.
2. Confirm weights total 100 and required evidence fields are named.
3. Build the exact capped Actor input.
4. Show the confirmation screen and receive run approval.
5. Start one allowlisted Actor run with server-enforced caps.
6. Poll with a fixed timeout; do not automatically restart a paid run.
7. Save run metadata and the raw dataset before analysis.
8. Normalize records into the schema.
9. Deduplicate and preserve duplicate reasons.
10. Apply hard exclusions and preserve exclusion evidence.
11. Create evidence objects from returned fields.
12. Apply every scoring rule deterministically.
13. Calculate total and tier.
14. Produce an evidence-bound conversation angle or `Insufficient public evidence`.
15. Generate JSON, CSV, Markdown and HTML outputs from the same normalized analysis.
16. Reconcile all counts and run validation.

One bad record must not erase successful records. Save per-record normalization errors and surface them in the report.

## Required CSV columns

Use `prospects-template.csv`. At minimum include:

- rank;
- prospect ID;
- company name;
- category;
- address and geography;
- website;
- Maps URL;
- public business phone;
- rating and review count;
- total score and tier;
- dimension scores;
- fit rationale;
- evidence IDs;
- conversation angle;
- review status;
- unknown fields;
- collected timestamp.

CSV cells containing commas, quotes or line breaks must be escaped correctly.

## Results screen

The HTML dashboard must include:

- run summary and exact query;
- collected, normalized, duplicate, excluded, qualified and error counts;
- score/tier summary;
- sortable prospect table;
- filters for tier, score, category, location, evidence completeness and review status;
- expandable score detail;
- raw-record reference;
- evidence links;
- duplicate and exclusion registers;
- unknowns and collection gaps;
- buttons for CSV, JSON, Markdown and browser print/PDF.

Follow `HTML-REPORT-SPEC.md`.

## Required generated files

The completed user build should include:

- standard launch-agent build sheet, outcome, eval, run log and launch instructions;
- customized application files;
- `inputs/icp.md`;
- `inputs/scoring-rubric.csv`;
- `config/agent.json`;
- raw, normalized and analysis files for the test run;
- `outputs/<run-id>/prospects.csv`;
- `outputs/<run-id>/summary.md`;
- `outputs/<run-id>/prospects.html`.

## Failure handling

- Missing token: do not run; show the exact local setup step.
- Authentication/permission error: stop without retry.
- Billing or charge-cap error: stop and show the provider message without secrets.
- Rate limit or timeout: save run state; ask before retrying a paid request.
- Empty dataset: preserve the run and suggest query review.
- Missing website/phone/category: mark Unknown; do not discard unless an approved exclusion requires it.
- Malformed record: preserve raw input and show a normalization error.
- Partial dataset: label the run partial and retain completed records.

## Acceptance test

The V0 passes only when:

1. one approved canary has completed or the package is explicitly labelled structural-only;
2. the full test collects up to 20 real public places and at least 10 when the selected market contains them;
3. every included prospect links to a returned public source or place ID;
4. raw records exist before normalized/analysis outputs;
5. deduplication and exclusions have traceable reasons;
6. score weights total 100;
7. every awarded point has a rule and evidence ID;
8. Unknown values score zero;
9. High-tier records satisfy the tier evidence gate;
10. no enrichment, review text, personal reviewer data or inferred commercial facts appear;
11. no CRM write, outreach draft or sending occurs;
12. HTML, CSV, JSON and Markdown counts reconcile;
13. exports open correctly;
14. the token does not appear in logs, outputs, browser code or tracked files.

See `VALIDATION.md` for adversarial and boundary cases.

## Stop condition

Stop when one capped, reviewable Maps-only list passes the outcome rubric and the user can inspect every score and export the results.

Do not continue into review scraping, website crawling, enrichment, databases, CRM operations, outreach or scheduling during V0.

## Success condition

The user leaves with:

- a working bounded prospect-list application;
- a reviewed ICP and scoring rubric;
- one preserved test run;
- a list whose evidence can be audited;
- a clear next version that does not weaken the V0 boundaries.

