# Worked example | Demo proposal intake

This is a synthetic rehearsal for a guide organizer. The evidence and IDs below illustrate what to record.

| Record | Example |
| --- | --- |
| Goal | A visitor can submit a draft demo proposal and receive a reference ID. |
| Scope | Title and description fields, a test store, validation, and confirmation. Public publishing and notifications require a separate release decision. |
| AC-01 | Submit title “Inventory helper” with a description. Expect one saved record and a visible ID. |
| AC-02 | Submit a blank title. Expect an inline error and an unchanged record count. |
| Design return | Preview shows the default form, blank-title error, and confirmation with a sample ID. |
| Build return | Save preview URL, version, test-store location, and local run instructions under task DEMO-001. |
| QA failure example | Starting count 1, blank-title submit shows an error, ending count 2. AC-02 fails. Builder owns the fix and QA reruns both checks. |
| Release decision | Hold while AC-02 fails. Once retested, send the preview and QA record to the owner for approval. Rollback owner restores the previous form link. |
| Pulse decision | Review unique submissions divided by unique starts after seven days. If starts are present and submissions lag, inspect the validation path before editing the page. |

## Example handoff

Product Manager assigns DEMO-001 to Builder with AC-01 and AC-02, the fixture and preview destination, and a request for run instructions. Builder acknowledges access, returns a preview and check evidence under DEMO-001, and assigns the next action to QA. QA records the actual outcome and routes AC-02 back to Builder. A native run would include the observed dispatch and return references. In an assisted run the user records that they transferred the assignment.
