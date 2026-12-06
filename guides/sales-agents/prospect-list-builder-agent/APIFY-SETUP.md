# Apify Setup and Cost Controls

## Actor

Use only:

- Actor: [Google Maps Scraper](https://apify.com/compass/crawler-google-places)
- ID: `compass/crawler-google-places`

Verify its current [input schema](https://apify.com/compass/crawler-google-places/input-schema) and [pricing](https://apify.com/compass/crawler-google-places/pricing) before the guide or any live run. On August 6, 2026, the public page advertised base pricing from US$1.50 per 1,000 places, but add-ons and account plans can change the actual charge.

The application's absolute charge ceiling is a safety maximum, not a cost estimate or promise that the entire amount will be charged.

## Token

1. Use an existing Apify account when available.
2. Create or locate the project's ignored local secret file.
3. Add `APIFY_TOKEN=<value>` locally.
4. Confirm the file is excluded from version control.
5. Test authentication server-side without printing the value.

Never ask the user to paste a token into chat. Never expose the token to browser JavaScript, logs, reports or exports.

## V0 input safety

The submitted input must contain one search term, one location and an item cap of 20 or fewer. Explicitly keep these features off:

- `scrapePlaceDetailPage: false`
- `scrapeContacts: false`
- all `scrapeSocialMediaProfiles` values `false`
- `maximumLeadsEnrichmentRecords: 0`
- `verifyLeadsEnrichmentEmails: false`
- `maxReviews: 0`
- `scrapeReviewsPersonalData: false`
- `maxImages: 0`
- `includeWebResults: false`
- `enableCompetitorAnalysis: false`
- `maxCompetitorsToAnalyze: 0`

The Actor documentation notes that enrichment, reviews, detail pages and competitor analysis can create additional paid events. Do not rely only on default values; send the off/zero values explicitly and verify the submitted input in run metadata.

## Two-stage run

### Canary

- 3–5 places;
- no automatic retry;
- inspect observed fields;
- save sanitized run metadata and raw output;
- verify no prohibited data/add-ons;
- review one normalized/scored record.

### Full V0

- up to 20 places;
- same query and location unless the user reapproves changes;
- same disabled features;
- one explicit confirmation before starting.

## Charge controls

- Enforce the item cap in both Actor input and local dataset retrieval.
- Use the current API-supported `maxTotalChargeUsd` minimum. A previous smoke test found that this Actor rejected values below US$0.50; verify this rather than assuming it will never change.
- Display the absolute maximum before Run.
- Record actual usage when the run response provides it.
- Never retry a failed paid run automatically.
- Stop on authentication, billing or invalid-input errors.

## Data minimization

Collect only the organization-level fields needed for the reviewed scoring rubric. V0 may retain public business name, category, address, website, business phone, Maps URL, place ID, rating, review count and approved listing attributes.

Do not collect review bodies, reviewer identities, employee records, email addresses or social-profile enrichment in V0.

