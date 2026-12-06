# Actor Catalog

Verified against official Apify pages on July 31, 2026. Actor pricing, ownership, availability, and input schemas can change. Recheck the linked page before the event and before enabling an optional Actor.

## Primary guide Actors

| Actor | ID | Used by | Why it is the default |
|---|---|---|---|
| [Website Content Crawler](https://apify.com/apify/website-content-crawler) | `apify/website-content-crawler` | Competitor, SEO, News, Outbound | Apify-maintained; clean Markdown; explicit depth/page caps |
| [Google Maps Scraper](https://apify.com/compass/crawler-google-places) | `compass/crawler-google-places` | Prospect, Events/Community | Apify-maintained; structured business/place records; explicit result cap |
| [Google Search Scraper](https://apify.com/apify/google-search-scraper) | `apify/google-search-scraper` | Events/Community, News | Apify-maintained; public discovery with query and page caps |
| [Instagram Scraper](https://apify.com/apify/instagram-scraper) | `apify/instagram-scraper` | Social Content | Apify-maintained; profile post URLs and visible engagement fields |
| [Google Maps Reviews Scraper](https://apify.com/compass/google-maps-reviews-scraper) | `compass/google-maps-reviews-scraper` | Reviews, optional Competitor lane | Apify-maintained; review URLs, dates, ratings, and caps |

`creator/name` Actor IDs become `creator~name` inside Apify REST endpoint paths.

## Guide-to-Actor map

| Guide | Primary v0 Actor | Optional second lane after v0 |
|---|---|---|
| Competitor Intelligence | Website Content Crawler | Google Maps Reviews Scraper |
| Prospect List Builder | Google Maps Scraper | Website Content Crawler |
| Social Content Intelligence | Instagram Scraper | A currently verified platform-specific Actor |
| Customer Review Insights | Google Maps Reviews Scraper | Another review Actor verified on event day |
| SEO Opportunity Finder | Website Content Crawler | Google Search Scraper only for live SERP evidence |
| Event/Community Finder | Google Search Scraper | Google Maps Scraper or Website Content Crawler |
| Market News Monitor | Google Search Scraper | Website Content Crawler for full articles |
| Outbound Research | Website Content Crawler | Permitted enrichment only after v0 |

## Safe starter inputs

### Website Content Crawler

```json
{
  "startUrls": [{"url": "https://example.com"}],
  "crawlerType": "playwright:adaptive",
  "maxCrawlDepth": 1,
  "maxCrawlPages": 10,
  "respectRobotsTxtFile": true,
  "useSitemaps": false
}
```

### Google Maps Scraper

```json
{
  "searchStringsArray": ["AI automation agency"],
  "locationQuery": "Toronto, Canada",
  "maxCrawledPlacesPerSearch": 20,
  "language": "en"
}
```

Do not enable company-contact, lead-enrichment, social-enrichment, image, or review add-ons in the Prospect List v0.

**Prospect List note:** Places results typically include review **counts** but not review **text** or emails. Score missing leak language as Unknown. Use Google Maps Reviews Scraper only after Maps-lane v0 passes. `maxTotalChargeUsd` for this Actor must be **≥ US$0.50**.

### Google Search Scraper

```json
{
  "queries": "AI startup events Toronto",
  "maxPagesPerQuery": 1,
  "countryCode": "ca",
  "languageCode": "en"
}
```

Do not enable AI Overview, AI Mode, ChatGPT, Perplexity, paid-ads, or enrichment add-ons in v0.

### Instagram Scraper

```json
{
  "resultsType": "posts",
  "directUrls": ["https://www.instagram.com/example/"],
  "resultsLimit": 10,
  "onlyPostsNewerThan": "3 months"
}
```

Use only public accounts. Never ask users for Instagram credentials or cookies.

### Google Maps Reviews Scraper

```json
{
  "startUrls": [{"url": "https://www.google.com/maps/place/EXAMPLE"}],
  "maxReviews": 25,
  "reviewsSort": "newest"
}
```

When `reviewsStartDate` is used, `reviewsSort` must remain `newest`.

## Optional Actors

TikTok, LinkedIn, X, G2, Yelp, Amazon, app-store, job-board, and community Actors are not guaranteed guide dependencies. They may be offered only when:

1. The Actor page is live and its owner/recent maintenance are acceptable.
2. Its pricing and trial/rental requirements are visible.
3. The current input schema is checked.
4. A capped test succeeds before it is recommended to users.
5. The guide still has a primary path that works without it.
