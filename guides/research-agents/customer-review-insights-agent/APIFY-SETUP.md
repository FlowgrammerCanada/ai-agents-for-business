# Actor / Provider Setup and Cost Control — Customer Review Insights

## Verified source

- Actor: [Google Maps Reviews Scraper](https://apify.com/compass/google-maps-reviews-scraper)
- Input schema: [official input schema](https://apify.com/compass/google-maps-reviews-scraper/input-schema)
- Pricing: [official pricing](https://apify.com/compass/google-maps-reviews-scraper/pricing)
- Verification date: 2026-08-06

Pricing is dynamic and depends on plan and usage. The app must show an absolute ceiling and stop before crossing it; it must record actual usage when the provider returns it.

## V0 controls

- Allowlisted Actor only: 'compass/google-maps-reviews-scraper'.
- Canary: 3–5 items; configured item cap: 5.
- Dataset cap: 15; poll timeout: 10 minutes; no automatic paid retries.
- Maximum run charge: $0.25; fail closed if a provider estimate exceeds it.
- Keep all optional paid add-ons off. No cookies, auth headers, private URLs, personal-data collection, enrichment, ads, AI search, email verification, CRM or messaging.
- Save raw provider output before any parsing or analysis.

## Setup

1. Copy the shared starter app’s '.env.example' to an ignored local '.env'.
2. Set 'APIFY_TOKEN' locally; never paste it into chat or browser code.
3. Copy this guide’s 'app-config.example.json' to 'config/agent.json'.
4. Replace placeholder inputs only after the structural decision gate.
5. Run the app locally and test the Configure confirmation screen.

## Stop rules

Stop on missing token, non-allowlisted Actor, invalid input, unexpected paid field, cap mismatch, timeout, provider error, schema drift, or any response that cannot be traced to a public source. Do not retry automatically.

## Record in the canary summary

Actor ID/version if returned, input with secrets removed, run ID, dataset ID, requested/returned items, raw-file path, observed fields, disabled add-ons, provider usage/cost, validation result, exclusions, limitations and timestamp.
