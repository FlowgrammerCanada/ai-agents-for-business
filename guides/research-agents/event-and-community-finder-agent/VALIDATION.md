# Validation — Event & Community Opportunity Finder

Verification date: 2026-08-06. Status before paid approval: offline-ready; live canary pending.

## Binary checks

1. Required files, JSON and CSV parse; CSV headers are unique.
2. Active Actor is allowlisted; item/input caps, poll timeout and $0.10 charge ceiling are valid.
3. Every optional paid add-on is explicitly disabled; no '.env', token pattern or raw live data is distributable.
4. Required guide headings and V0 boundary are present; raw-before-analysis and evidence contracts are present.
5. Deterministic fixtures pass for success, empty, partial, duplicate, invalid input, provider failure and adversarial inference.
6. HTML/export reconciliation matches normalized fixture counts.

## Run

From this guide folder run 'node validate-guide.mjs'. Mark live canary PASS only after the combined approval and a retained sanitized summary.

## Evidence required for live status

Actor/run ID, sanitized input, raw-file hash or path, returned count, observed schema, provider usage/cost, disabled-add-on check, normalized/export reconciliation and limitation note.
