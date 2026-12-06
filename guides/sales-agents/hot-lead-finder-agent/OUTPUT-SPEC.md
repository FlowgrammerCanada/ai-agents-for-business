# Lead Report, Alerts, and Outreach Drafts

Use the user's preferred output. A Markdown report with links and a CSV export is sufficient for the first version. A local HTML review page is useful when the builder can create it in the same build. Both must show the same findings and status.

## Run summary

Show run time, selected signals, sources checked, date window, records inspected, unique events, new candidates, changed candidates, duplicates, exclusions, and items needing research. List failed/partial sources and coverage limits. Distinguish `no qualifying leads` from `scan failed`.

## Lead card

Each card must include:

1. Person's public handle/name or organization's name and identity confidence.
2. Which selected flag matched and what happened.
3. Event/publication date and first-seen time, with unknowns labelled.
4. Evidence excerpt and direct source links.
5. Why the customer fits and why the timing may matter to the user's offer.
6. Alternative explanation, missing information, and priority status.
7. Verified business contact, profile, or thread reply link when available.
8. Suggested next action and an editable outreach draft.
9. Review state: new, reviewed, dismissed, or contacted.

Do not expose unnecessary personal information. A company event should normally lead to a business contact route. A public forum request can link back to its thread without identifying the author elsewhere.

## Outreach draft

Use the user's real offer and preferred voice. Keep the message short enough to edit and send. Mention the observed event in a natural way, explain the relevant service, and ask a low-pressure question. Avoid declaring that the recipient needs help when that is only a hypothesis.

Every personalized claim must trace to the evidence or user-supplied business brief. Never invent prior contact, shared connections, customer results, credentials, budgets, or deadlines. If the evidence is weak, provide a research question instead of a confident sales message.

Offer a copyable draft plus a source/profile/contact link. A link labelled “Open profile” must not send a message. If no route was verified, show `Contact route not found`; do not guess an email address or construct a guessed profile URL.

## Alerts to the user

An alert should say who was found, which flag matched, why it may matter, and where to review the evidence/draft. Send only new events or defined material changes to the agreed destination. Report a delivery failure and retain the candidate for review. Do not mark an alert delivered until delivery succeeds.

For scheduled use, retain a delivery key per event version to avoid repeated alerts. Retrying delivery should not repeat collection or send multiple copies. Confirm the runtime's behavior if delivery status is uncertain; label it uncertain rather than claiming success.

## Exports and interface checks

- CSV exports have one lead/event row with stable IDs; grouped cards retain event-level evidence.
- JSON preserves evidence relationships and history.
- Markdown or HTML displays the same status and reasoning as the export.
- Source and contact links allow only HTTP(S); escape source/user text when rendering HTML.
- Quote CSV values and neutralize cells that spreadsheet software could interpret as formulas.
- HTML, if used, supports readable mobile layout, keyboard controls, visible status labels, and print.
- Empty and failed runs remain visible in history.
