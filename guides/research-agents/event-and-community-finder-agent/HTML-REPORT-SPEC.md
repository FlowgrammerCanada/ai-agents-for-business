# HTML Report Specification — Event & Community Opportunity Finder

The report is generated from normalized JSON only. It must be responsive, keyboard-usable and understandable without technical knowledge.

## Required sections

1. Run header: run ID, collection time, scope, Actor, cap, usage/cost when returned, and report status.
2. Reconciliation: requested, accepted, returned, normalized, deduplicated, excluded, failed and Unknown counts.
3. Overview: concise findings with confidence and evidence counts.
4. Result table: sortable/filterable by target, status, class/score, evidence count and confidence.
5. Detail drawer: observed facts, derived values, interpretation, score/classification breakdown, evidence IDs and safe source links.
6. Quality: duplicates, exclusions, missing fields, provider errors, limitations and prohibited-inference statement.
7. Downloads: same-run JSON, CSV where applicable, Markdown summary and Print / Save as PDF.

## Safety and consistency

Escape all provider and user text. Allow only http/https source links; render unsafe or missing links as text. Do not embed tokens, authorization headers, raw private content or unsanitized HTML. Exports must be generated from the same normalized data used in the table.

## Empty and failure states

Show a clear empty result with scope and next safe action. Show partial runs with retained records and failed records. Show cap/billing/auth/schema errors without secrets. Never render an empty result as a negative conclusion.
