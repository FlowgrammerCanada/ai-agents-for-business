# Apify Setup and One-Minute Token Test

## Create the account and token

1. Sign in at [Apify Console](https://console.apify.com/).
2. Open Settings → Integrations.
3. Copy your personal API token.
4. Create `.env` beside the generated application’s `package.json`:

```text
APIFY_TOKEN=your_token_here
```

5. Confirm `.env` appears in `.gitignore`.

Never place the token in a URL, browser JavaScript, committed file, screenshot, CSV, report, or chat message.

## One-minute token test

The shared starter app exposes a server-side token check. After starting the app, use its **Test Apify connection** button.

A successful response should confirm:

- authenticated: yes
- account username or ID
- no token value returned

The server-side request is:

```http
GET https://api.apify.com/v2/users/me
Authorization: Bearer <APIFY_TOKEN>
```

## Credit protection rules

Every guide build must:

- Show the record/page cap before Run
- Reject an empty or unlimited cap
- Use one primary Actor in v0
- Disable enrichment and optional paid add-ons
- Start with the smallest offered cap
- Never retry a failed paid run automatically
- Save successful raw results so analysis can be rerun without another scrape

Recommended first-run caps:

| Actor family | First test | Guide maximum |
|---|---:|---:|
| Website Content Crawler | 3 pages | 25 pages; up to 100 only for the SEO guide after review |
| Google Maps Scraper | 5 places | 20 places | **Minimum `maxTotalChargeUsd` is US$0.50** (Apify rejects lower) |
| Google Search Scraper | 1 query × 1 page | 3 queries × 1 page |
| Instagram Scraper | 5 posts | 30–50 posts total |
| Google Maps Reviews Scraper | 5 reviews | 100 reviews total |

For Prospect List Builder: Places data often has review **counts** but not review **text**. Score missing leak language as Unknown (0). Add a capped Reviews Actor only in v1 — see `build-guides/02-prospect-list-builder/VALIDATION.md`.

## Actor execution pattern

1. Start the Actor asynchronously using `POST /v2/acts/{actorId}/runs`.
2. Poll the run by ID until it reaches a terminal state.
3. If it succeeds, read `defaultDatasetId`.
4. Fetch capped dataset items.
5. Save the unmodified items before analysis.

Do not use an unlimited synchronous call from the browser. Actor runs can exceed a normal request timeout, and the token belongs only on the server.

## If the token fails

- Confirm there are no surrounding quotes or spaces in `.env`.
- Restart the local server after changing `.env`.
- Confirm the variable is named `APIFY_TOKEN`.
- Generate a fresh personal token in Apify Console if necessary.
- Never paste the token into a support chat; report only the HTTP status and error type.
