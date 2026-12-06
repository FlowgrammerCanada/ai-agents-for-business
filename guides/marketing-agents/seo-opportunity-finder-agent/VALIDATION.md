# Validation — SEO Opportunity Finder

Verification date: 2026-08-06. Offline structural status: ready. Live canary: pending combined approval.

## Binary checks

1. Required files parse; CSV headers are unique; Actor is allowlisted; URL, depth, page and $0.50 charge caps are enforced.
2. Cookies, custom headers, private URLs, sitemap/llms expansion, keyword data, analytics, publishing and external writes are disabled.
3. Raw pages are saved before normalization; every observation and opportunity has evidence IDs and a public source URL.
4. Deterministic fixtures cover success, duplicate, empty, partial, invalid-input, provider-error and adversarial unsupported-inference cases.
5. HTML, Markdown, JSON and CSV exports reconcile with normalized records and show exclusions, Unknowns and errors.

Run `node validate-guide.mjs` from this folder. Do not mark live until the approved three-to-five-page canary retains raw evidence, observed fields, run/dataset IDs, usage/cost and limitations.
