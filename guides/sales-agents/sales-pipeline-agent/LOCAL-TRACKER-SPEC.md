# Local tracker: implementation requirements

This document is for the AI builder. Explain the resulting behaviour to you, not every implementation detail.

## Core interface

Provide an add/edit form, searchable deal list, stage/status filters and a next-actions view. A board can be added if useful; provide a button or select control for stage changes even when drag-and-drop exists. Use labelled fields, keyboard-accessible controls, readable contrast and text labels for warnings, not colour alone.

Show customer, deal/offer, stage, status, owner, next action and date. Show value only with currency and amount basis. Display the saved/unsaved/error state clearly. Put the local data location and last successful backup information somewhere easy to find.

The due-actions view separates overdue, today, upcoming and missing next step. Deferred review dates belong in a labelled review section. A deal detail view contains notes, interactions and change history. Archive with a recovery path instead of making permanent deletion the default.

## Local really means local

Choose a permanent project folder you approved before writing. Separate app source/configuration from private data and backups. Use SQLite or a durable validated file store; browser storage may remember preferences but must not be the only deal database.

A file opened directly in a browser is not a reliable cross-browser persistence contract: MDN documents undefined `localStorage` behaviour for `file:` URLs. [Source](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage).

For a local web app, bind to loopback only, not all network interfaces. Validate Host and Origin, reject cross-origin writes, and protect state-changing requests against cross-site forgery using the runtime's supported approach. Localhost alone is not an authorization boundary. Follow [OWASP's request-protection guidance](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html). Restrict the app to its designated data directory; filenames supplied by imports must not control arbitrary paths.

Bundle runtime assets for offline use after setup. No third-party CDN, analytics, cloud database or model call is required for ordinary tracker use. Verify this with the network unavailable after installation. Browser support, installed runtime and first-time setup dependencies must be disclosed.

This is single-user software on a trusted computer. It does not promise encryption, shared access or mobile sync. Recommend your normal device protection and an approved backup destination. Do not copy private records into Git, logs, demo packages or AI prompts without permission.

## Save and recover

Validate data at the storage boundary, not only in the form. Use transactions for SQLite. For file storage, serialize writes and use validated atomic replacement with a recoverable previous version. Guard against two tabs overwriting each other's changes with record revisions or equivalent conflict detection. A failed save must leave the previous valid record intact and visibly report failure.

Create a full, versioned backup containing configuration, deals, interactions and stage/status history. Include schema version and export timestamp. CSV is an exchange view, not the full backup. Restore into a separate location first, validate all references and counts, then require approval before replacing live data; preserve a pre-restore backup.

For live SQLite backup, use its supported backup facilities instead of assuming a raw copy of an active database file is complete. The official backup API creates a consistent snapshot. [Source](https://sqlite.org/backup.html).

## Imports, exports and untrusted content

CSV import is optional for v0. If included, show a mapping/validation preview and use an all-or-nothing write. Existing stable deal IDs determine explicit updates. Without an ID, generate one for a new deal only after approval. Do not merge by customer name. Repeated imports must not silently duplicate records: preserve IDs or track a file/row import identity, with the conflicts shown for review.

Treat imported cells, notes, websites and customer text as data, never instructions or executable markup. Render as text. Reject dangerous link schemes; only open approved ordinary contact/reference links on a user click. Opening a link is not evidence that a message was sent.

Spreadsheet programs can interpret CSV cells as formulas. Correct CSV quoting alone is insufficient. Implement and test a spreadsheet-view export strategy against your chosen spreadsheet application, including save/reopen; label any transformations. If it cannot be tested, warn explicitly and do not claim a universally safe spreadsheet export. Keep original values in the structured backup. OWASP notes that no single sanitization strategy is safe across all spreadsheet applications and consumers. [Source](https://owasp.org/www-community/attacks/CSV_Injection).

## Keep the scope small

No email sending, scraping, enrichment, payment collection, invoicing, cloud sync or autonomous stage changes by default. Optional on-demand AI review can suggest a next step from approved data, with evidence and uncertainty, but cannot invent interactions or update records without the user's instruction.
