# Test your actual build

Record results in [templates/test-results.csv](templates/test-results.csv), copied into the generated project. Use pass, fail, not-tested or not-applicable with a reason. Save evidence without exposing customer data. These are tests to perform during the build, not claims that a runtime shipped in this guide has passed them.

Use a separate test data location. Adapt fixture stage names to the approved pipeline. Keep dates fixed during automated tests. Do not sabotage the only copy of live customer data to simulate a failure.

| ID | Test | Required evidence |
| --- | --- | --- |
| T01 | Business fit | Approved brief and accurate placement of one held-back real/sanitized opportunity |
| T02 | Basic use | You add, edit, find and filter a deal; two sales for the same customer remain separate |
| T03 | Stage rules | Move without required evidence is rejected; valid move is saved with history; stage rename preserves IDs and used-stage deletion is blocked |
| T04 | Outcomes and corrections | Won/lost require agreed evidence/date; deferred requires review date; legitimate skip/backward/reopen works with reason and preserved history |
| T05 | Actions and timezone | Yesterday is overdue; today is due today; future is upcoming; missing action OR date is flagged; test UTC/local midnight and a daylight-saving boundary |
| T06 | Three clocks | Cosmetic edit leaves interaction and stage clocks unchanged; interaction changes only the appropriate clock; future follow-up is not overdue |
| T07 | Totals | Fixture counts and grouped values match independently; repeat with zero, unknown, demo and archived records; no mixed-currency/basis sum |
| T08 | Restart and offline | Add and update, stop app/server, restart using handoff instructions; records persist and ordinary use works without network after setup |
| T09 | Full backup and restore | Restore to a separate location; compare config, deal IDs/fields, interactions, history and counts; invalid backup rejected; live restore requires approval and pre-restore backup |
| T10 | Failed and competing writes | On test data, simulate unwritable storage and two tabs editing one revision; previous valid state survives, error/conflict shown, no false saved state |
| T11 | Untrusted content and local boundary | Notes/HTML-like text render inert; dangerous links and cross-origin writes are rejected; listener is loopback-only; data-path traversal rejected |
| T12 | Import/export, if provided | Preview mapping; malformed row leaves data unchanged; second import does not duplicate; same-company deals not merged; spreadsheet formula text tested through save/reopen or limitation disclosed |
| T13 | Archive and contact preferences | Archive excluded from totals and recoverable; do-not-contact flag visible and no outbound task suggested; raw private data absent from shareable code/logs |
| T14 | Handoff | You open the tracker, make one update, locates saved data and backup, and explains daily review; exact start/stop instructions and limitations recorded |

T12 can be not applicable when CSV exchange is deferred. Full backup/restore in T09 is never optional for a completed local tracker. T11's web-server checks are not applicable for an explicitly approved non-web route, but content and data safeguards still apply.

## Fixed-date fixture

[fixtures.example.json](templates/fixtures.example.json) uses 2026-09-04 in America/Toronto solely as a deterministic test date. The names and opportunities are fictional. The minimal fixture omits operational history and contact details, so it is a metrics test input, not a full backup or import-ready live database.

Expected: 4 open deals; CAD 9,000 one-off; USD 200 monthly; 1 open amount unknown; 1 due today; 1 overdue; 1 missing next step; 1 deferred review due; 1 won and 1 lost in September. Demo and archived records do not contribute. A record with an action but no date, or a date but no action, belongs in missing next step, not a dated action bucket.

Run these calculations against the actual tracker, not just this guide's fixture checker. Also run your examples; synthetic data alone cannot prove business fit.

## Grade and disclose

Map tests to the six outcomes: T01; T02–T04/T13; T05–T06; T07; T08–T10; T11–T14. If an applicable test fails, that outcome does not pass. After three fix cycles, explain the blocker and agree how to proceed. Mark unsupported routes and deferred features honestly.
