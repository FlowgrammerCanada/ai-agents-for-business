# Outcome Rubric — Competitor Intelligence

The build passes only when every criterion is binary PASS.

| Criterion | Binary check |
|---|---|
| Scope safety | Actor is allowlisted; 5 or fewer canary items; full-run cap and $0.25 charge ceiling are enforced server-side; all out-of-scope add-ons are off. |
| Raw traceability | Raw provider output is saved before normalization and every normalized result points to a raw record and source URL/identifier. |
| Evidence honesty | Facts, derived values, interpretations, Unknowns and limitations are visibly separate; no unsupported inference is presented. |
| Output reconciliation | HTML, Markdown, JSON and CSV exports derive from the same normalized run and show requested/returned/duplicate/error counts. |
| Failure resilience | Invalid, empty, partial, timeout, provider-error and schema-drift fixtures remain visible without invented findings or automatic paid retries. |
| Useful V0 | one real baseline brief from at least two approved pages, with raw-before-analysis proof, linked findings, usable Markdown/CSV exports, and a visible invalid/empty state. |

The user’s real canary is separate from this fictional sample and must not be marked live until evidence is retained.
