# Next Directions — Prospect List Builder

Build these only after V0 passes and the user approves the additional sources, cost, storage and actions.

## V1 — Shortlisted public evidence

- Add a separately capped reviews lane for only the top approved prospects when customer-language evidence is genuinely relevant.
- Default to excluding reviewer identity and other personal data.
- Retain review URL/date and only the minimum excerpt needed to support a claim.
- Add a capped public-website crawl for approved prospects to verify service pages, booking flows, contact paths and explicit technology claims.
- Re-score using source-specific rules; never treat a missing page element as proof the business lacks the capability.
- Present cost and scope for each lane before execution.

## V2 — Approved enrichment and handoff

- Add an approved enrichment provider only when there is a lawful, useful business need.
- Keep organization qualification separate from person/contact enrichment.
- Add human-reviewed conversation briefs or draft messages for approved prospects.
- Add CRM-ready export or an approval queue; no direct CRM write by default.
- If persistent state is needed, use the project's existing approved database. If none exists, recommend SQLite and obtain approval before adding it.

## V3 — Repeatable prospect operations

- Add run history, cross-run deduplication and reviewed/rejected state.
- Support multiple ICP segments as separate configured jobs rather than one mixed query.
- Schedule refreshes only after the manual workflow proves useful.
- Track downstream acceptance, reply and conversion outcomes without retroactively changing source evidence.
- Add approval-gated CRM sync and sending only as distinct operations with audit logs and stop controls.

## Permanent boundaries

- Never fabricate a person, email, business fact, pain or intent.
- Never use missing public evidence as proof of a problem.
- Never make automatic outreach the acceptance criterion for prospect research.
- Never increase a paid collection cap or add a source without showing the user first.

