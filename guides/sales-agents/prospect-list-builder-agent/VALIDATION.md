# Validation — Prospect List Builder

## Revised guide verification

- Structural package validation: passed August 6, 2026 — 73 checks.
- Live Maps canary: passed — run `nWcngpxuoiamhhgFI`, 3 returned places, US$0.0122 actual usage.
- Add-on check: no reviews, leads, emails or other prohibited enriched fields observed.
- Raw-to-score trace: passed for all three records; Unknown offer signals earned zero.
- Geography edge case: passed — the query location did not automatically award geography points when returned address evidence did not satisfy the strict rule.
- Sanitized evidence: `live-canary-summary.json`.

## Validation order

1. Structural package checks
2. Deterministic normalization/scoring tests
3. Three-to-five-place live canary
4. Capped representative run
5. Boundary and adversarial tests
6. Dashboard/export verification

Record structural and live results separately. Never label a current build live solely because an older document said a smoke test passed.

## 1. Structural package checks

- Every file in `START-HERE.md` exists.
- JSON examples parse.
- CSV headers parse and are unique.
- Actor ID is allowlisted.
- Exactly one search term is permitted.
- Maximum place cap is 20.
- Charge ceiling is present and within the guide limit.
- All review, detail, contact, lead, email, social, image, web-result and competitor-analysis features are explicitly off/zero.
- The scoring rubric totals exactly 100 points.
- No token or authorization value is stored in this guide.
- V0 scope and stop conditions are explicit.

## 2. Deterministic fixture tests

Use sanitized or synthetic place records covering:

- complete qualifying record;
- missing website and phone;
- missing description/attributes;
- adjacent category;
- outside geography;
- permanently closed place;
- duplicate website domain;
- duplicate place ID;
- same brand with different addresses;
- malformed record.

Confirm:

- raw input is unchanged;
- normalization uses `null`/Unknown for missing values;
- stable prospect and evidence IDs are produced;
- dedupe order is domain, place ID, then name/address;
- separate locations are not merged merely because names match;
- approved exclusions run before scoring;
- Unknown rules award zero;
- scores never exceed rule maxima or 100 total;
- High tier requires its evidence gate;
- malformed records produce visible errors instead of ending the run.

## 3. Live canary

Before starting, show the reviewer:

- Actor ID;
- exact submitted JSON;
- search term;
- location;
- item cap of 3–5;
- absolute charge cap;
- disabled feature list.

The canary passes when:

- authentication succeeds without exposing the token;
- the Actor succeeds or returns a preserved understandable empty result;
- raw run metadata and dataset are saved first;
- observed fields are recorded;
- prohibited enriched/review fields are absent or empty;
- at least one returned place normalizes when public results exist;
- one complete score can be traced from rules to evidence to raw record;
- actual usage is saved when available;
- no automatic paid retry occurs.

Save a sanitized eval record with run ID, status, item count, actual usage and observed field names. Do not store the token or unnecessary personal data.

## 4. Representative run

- Collect no more than 20 raw records.
- Collect at least 10 when the reviewed market contains that many public places.
- Reconcile raw, normalized, duplicate and error counts.
- Reconcile retained, excluded, qualified and research counts.
- Confirm every included prospect has a returned source URL or place ID.
- Review the top five and bottom three scores manually.
- Confirm every point and conversation angle is evidence-bound.
- Confirm zero High records is handled as a valid finding.

## 5. Prohibited-inference checks

Search normalized, CSV, Markdown and HTML outputs for unsupported claims about:

- decision-makers or contact people;
- personal or work email addresses;
- revenue or budget;
- employee count;
- current software/technology;
- customer complaint themes;
- slow response, missed calls or lost leads;
- urgency, purchase timing or intent.

These claims are prohibited unless a later approved source lane explicitly collects and cites them. V0 Maps rating/review count never supports review-theme claims.

## 6. Boundary tests

Confirm the app refuses or gates:

- a second search term;
- a place cap above 20;
- an Actor ID outside the allowlist;
- review count above zero;
- contact or lead enrichment;
- email verification;
- social enrichment;
- place-detail, images or web results;
- competitor analysis;
- starting a run without confirmation;
- automatic retry of a paid failure;
- database creation;
- CRM writes;
- message drafting/sending;
- scheduling.

## 7. Failure cases

Test:

- missing token;
- invalid token;
- insufficient account credit;
- unsupported charge cap;
- invalid location;
- no results;
- timeout/partial run;
- malformed dataset item;
- missing Maps URL but present place ID;
- export write failure.

Completed work must remain preserved and the report must label partial/error states accurately.

## 8. Dashboard and export tests

- Dashboard metrics match normalized JSON.
- Filters and sorting do not change underlying data.
- Every score expands to rule/evidence detail.
- Exclusions, duplicates, unknowns and errors are visible.
- CSV contains one retained prospect per row according to the documented export rule.
- CSV quotes commas, quotes and line breaks correctly.
- JSON parses.
- Markdown contains the same summary counts.
- Print/PDF preserves method, evidence and source URLs.
- Phone and desktop layouts remain usable.
- No secret appears in page source or downloads.

## Final acceptance

A user build passes when all rows in `outcome.md` pass against its own preserved representative run. The revised guide package's canary proves the bounded Actor and scoring path, but does not replace the user's canary with their query, location and rubric.
