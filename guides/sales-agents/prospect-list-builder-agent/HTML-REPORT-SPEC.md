# Local HTML Dashboard Specification

## Purpose

Make a small prospect list easy to audit before anyone uses it. The dashboard must emphasize why each organization was included, which facts are known, which are unknown and how every score was calculated.

## Delivery

- Generate `outputs/<run-id>/prospects.html`.
- Prefer a self-contained local HTML file with safely embedded normalized analysis.
- Do not require hosting, a login, a database or an external analytics service.
- Never embed `APIFY_TOKEN`, authorization headers or environment variables.
- Escape all Actor and user-supplied content.

## Required views

1. **Overview** — scope, counts, tiers and top review priorities.
2. **Prospects** — sortable/filterable organization list.
3. **Evidence & scores** — point-level rules and source fields.
4. **Excluded & duplicates** — what was removed and why.
5. **Unknowns & errors** — missing data and normalization issues.
6. **Method** — query, Actor, caps, score version, collection time and limitations.

## Run header

Show:

- offer/ICP label;
- exact search term and location;
- Actor ID;
- run ID and collection time;
- canary or full-run label;
- requested place cap;
- absolute charge ceiling;
- actual usage when returned;
- scoring-rubric version;
- visible notice: “Public organization research only; no enrichment or outreach performed.”

## Reconciliation cards

Show:

- raw records collected;
- normalized successfully;
- duplicates removed;
- hard exclusions;
- qualified/research records;
- errors;
- High, Medium and Research counts.

The counts must reconcile:

`raw = normalized retained + duplicates + normalization errors`

and retained records must reconcile with qualified, research and excluded states according to the implementation's documented sequence.

## Prospect table

Columns:

- rank;
- company;
- primary category;
- location;
- total score;
- tier;
- supported-rule count;
- evidence-completeness indicator;
- website/Maps links;
- conversation angle status;
- review status.

Filters:

- search text;
- tier;
- score range;
- category;
- city/region;
- website present/unknown;
- phone present/unknown;
- evidence complete/incomplete;
- review status.

Provide clear-all-filters and visible-result count controls.

## Prospect detail

Expanded detail or a drawer must show:

- raw public listing facts;
- score by dimension;
- every rule with maximum, awarded points, status, evidence IDs and rationale;
- fit rationale;
- conversation angle and its evidence IDs;
- unknown fields;
- source link;
- raw-record index;
- collected timestamp.

Do not hide zero-point or Unknown rules.

## Exclusions and duplicates

For exclusions show company, rule, reason, evidence and source. For duplicates show the retained prospect, removed record and exact match rule—domain, place ID or name/address.

Do not erase removed records from the audit trail.

## Exports

Provide buttons for:

- `prospects.csv`;
- normalized/analysis JSON;
- `summary.md`;
- browser Print / Save as PDF.

Exports must be generated from the same normalized analysis displayed in the dashboard. CSV cells must be correctly escaped.

## Safety

- Treat Actor and user text as untrusted.
- Never use unsafe HTML insertion for untrusted values.
- Allow only `http:` and `https:` links.
- Do not turn business phone numbers into inferred people.
- Do not display reviewer personal data, emails or enriched contacts because V0 does not collect them.
- Clearly label missing values `Unknown` rather than `No`.

## Accessibility and print

- Use semantic headings, tables, buttons and links.
- Provide labels, visible focus states and WCAG AA contrast.
- Do not rely on colour alone for tiers.
- Make tables usable as cards on small screens.
- In print, hide interactive controls and expand essential evidence/score details.

## Empty and failure states

Support:

- no places returned;
- all places excluded;
- zero High prospects;
- no website or phone fields;
- missing Maps URLs with place IDs retained;
- partial Actor run;
- normalization errors;
- filters with no matching records.

Zero High prospects is a result, not an application failure.

## Acceptance checks

- A reviewer can explain the top prospect's score in under one minute.
- Every point displayed has a rule and evidence link.
- Unknowns remain visible.
- Counts reconcile.
- Exclusions and duplicates are auditable.
- All export buttons work.
- No secret or prohibited enriched field appears in the HTML source.

