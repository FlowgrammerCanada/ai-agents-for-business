# Template notes

These files are starter materials for the builder, not a live customer database or an approved pipeline.

- [business-brief.md](business-brief.md): summarize interview decisions for approval.
- [pipeline.example.json](pipeline.example.json): a fictional configuration illustrating stable stage IDs and explicit rules. Replace after interviewing; keep approval false until you approve the generated version.
- [fixtures.example.json](fixtures.example.json): minimal fictional metrics cases, with fixed date and expected results. Not a full backup and not suitable as production seed data.
- [deals.csv](deals.csv): blank optional flat-import header. Blank amounts/dates mean unknown; preserve stable deal IDs for repeat imports. It does not contain history and is not a complete backup.
- [test-results.csv](test-results.csv): blank evidence ledger for actual build tests.

The builder defines a validated operational schema suited to the chosen runtime. Required-by-stage fields and history must be enforced in that schema; the example JSON is descriptive, not an executable rules engine.

Keep example/test data in a separate store or clearly marked demo records. Never ship fictional opportunities mixed into live totals. All placeholder brackets in the business brief require your input or an explicit unknown/not-applicable value.
