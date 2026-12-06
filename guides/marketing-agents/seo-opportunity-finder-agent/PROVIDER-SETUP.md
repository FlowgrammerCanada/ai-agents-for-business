# Actor / Provider Setup — SEO Opportunity Finder

Use the official [Website Content Crawler input schema](https://apify.com/apify/website-content-crawler/input-schema) and [pricing page](https://apify.com/apify/website-content-crawler/pricing). Verified 2026-08-06. The Actor is Apify-maintained and priced by variable Compute Units and proxy usage; record actual usage when returned and never promise a fixed price.

V0 settings: allowlist only `apify/website-content-crawler`; three domains maximum; canary three-to-five pages; full run maximum 100 pages; charge ceiling $0.50; `maxCrawlDepth` 0 or 1; `respectRobotsTxtFile: true`; `useSitemaps: false`; `useLlmsTxt: false`; no cookies, custom headers, private URLs or auth. Use `playwright:adaptive` for pages requiring rendering and `cheerio` for a fast static pass.

Store `APIFY_TOKEN` in the existing secret manager or ignored local `.env`. Never expose it to browser code, logs, reports, fixtures or chat. Save raw Actor output before any normalization. Stop on billing, authentication, timeout, cap, blocked-page or schema errors; never retry a paid run automatically.

The canary summary must retain sanitized input, Actor ID, run/dataset IDs, requested and returned pages, observed fields, raw-file path/hash, actual usage/cost when returned, disabled settings, reconciliation counts and limitations.
