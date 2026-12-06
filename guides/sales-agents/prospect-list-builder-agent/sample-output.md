# Illustrative Sample — Prospect List Builder

This sample is fictional. Names, domains and source links are placeholders. It demonstrates the evidence and scoring structure; it is not a real prospect list.

## Run and Scope

- Offer: missed-call and quote-follow-up workflow audit
- ICP: independent HVAC contractors
- Search: `HVAC contractor`
- Location: `Toronto, Ontario, Canada`
- Requested cap: 5-place canary
- Raw / duplicate / excluded / retained / error: 5 / 1 / 1 / 3 / 0
- Prohibited add-ons: all disabled

## Best-Fit Prospects

| Rank | Company | Score | Tier | Why it fits | Evidence | Conversation angle |
|---:|---|---:|---|---|---|---|
| 1 | Maple Air & Heat | 85 | High | Approved category and geography; listing explicitly supports online estimates; stable listing and public business channels present. | E-P01-001–E-P01-006 | The listing offers online estimates, so a conversation could explore whether quote requests and follow-up move through one consistent workflow. |
| 2 | Lakeshore Mechanical | 65 | Medium | Approved category and geography; public website and business phone present; no offer-relevant service attribute returned. | E-P02-001–E-P02-004 | Insufficient public evidence for a specific angle; review manually. |
| 3 | Northline Home Services | 50 | Research | Adjacent category inside geography; listing evidence is incomplete and no approved offer-relevant signal was returned. | E-P03-001–E-P03-003 | Insufficient public evidence. |

## Score Detail — Maple Air & Heat

| Rule | Maximum | Awarded | Status | Evidence | Rationale |
|---|---:|---:|---|---|---|
| R001 category fit | 35 | 35 | supported | E-P01-001 | Primary category exactly matches the approved category. |
| R002 geography fit | 15 | 15 | supported | E-P01-002 | Address is inside the approved city. |
| R003 offer-relevant signal | 15 | 15 | supported | E-P01-003 | `Online estimates: true` is explicit in the returned listing attributes. |
| R004 second signal | 15 | 0 | unknown | — | Description was not returned; no inference made. |
| R005 evidence completeness | 10 | 10 | supported | E-P01-001, E-P01-002, E-P01-004 | Stable source, place ID, category and address are present. |
| R006 website | 5 | 5 | supported | E-P01-005 | Public business website returned. |
| R007 phone | 5 | 5 | supported | E-P01-006 | Public business phone returned. |

Total: **85/100 — High**

Unknown fields: description, second offer-relevant signal.

No revenue, headcount, budget, contact person, technology, pain, urgency or intent was inferred.

## Evidence Index

| Evidence ID | Field | Observed value | Source |
|---|---|---|---|
| E-P01-001 | `categoryName` | HVAC contractor | `https://maps.example.invalid/place/P01` |
| E-P01-002 | `address` | 100 Example Street, Toronto, ON | `https://maps.example.invalid/place/P01` |
| E-P01-003 | `additionalInfo.Service options.Online estimates` | true | `https://maps.example.invalid/place/P01` |
| E-P01-004 | `placeId` | FICTIONAL-P01 | `https://maps.example.invalid/place/P01` |
| E-P01-005 | `website` | `https://maple-air.invalid` | `https://maps.example.invalid/place/P01` |
| E-P01-006 | `phone` | fictional public business number | `https://maps.example.invalid/place/P01` |

## Duplicate Register

One second Maple Air record was removed because it had the same normalized domain as P01. The raw record remains retained and references P01 as the kept prospect.

## Exclusion Register

One listing was excluded because the returned record explicitly marked it permanently closed. The exclusion cites that returned field.

## Collection Gaps

- No review bodies or review dates were collected.
- Missing descriptions remained Unknown.
- The canary does not establish market coverage.

