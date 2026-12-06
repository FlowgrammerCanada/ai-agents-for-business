# Worked handoff | Builder to QA

Everything in this example is fictional expected behavior. The references illustrate where an actual run must supply evidence.

## Owner assignment

Task NOV-DEMO-001 requests a draft quote calculator for a service business. Quantity must be an integer from 1 to 10 and each unit costs $25. The owner permits a local test build. QA must receive an openable build and reset instructions.

| Check | Input | Expected |
| --- | --- | --- |
| AC-01 | Quantity 2 | $50 |
| AC-02 | Quantity 0 | Validation error |
| AC-03 | Quantity 2.5 | Validation error |
| AC-04 | Blank quantity | Validation error |

## Access and ownership

Builder opens the request and saves its own setup acknowledgment. QA independently confirms access to the request, build and result destination. The registry records each installed identity and its actual invocation. The task moves ready → working under Builder.

## Builder return

Builder saves version v1 and its run instructions, links the artifact under NOV-DEMO-001 and sets submitted for QA review. Its result includes checks actually performed. The handoff includes the version, URL or opening action, fixture above and expected report location.

In a native run retain the real launch/return references. In an assisted run record the user's transfer action and the recipient's actual acknowledgment. Do not copy these fictional state changes into a live activity log as performed events.

## QA rejection

The supplied fictional v1 accepts quantity 2.5 and returns $62.50.

| Check | Observed in this fictional v1 | Decision |
| --- | --- | --- |
| AC-01 | $50 | Pass |
| AC-02 | Validation error | Pass |
| AC-03 | $62.50 | Fail |
| AC-04 | Validation error | Pass |

QA returns the reproducible defect with the same task ID. Current owner becomes Builder and state returns ready. The release recommendation is hold because AC-03 violates the agreed input rule.

## Correction and review

Builder changes the integer validation, saves v2 and its correction activity, then resubmits. QA reruns all four small checks against v2. In an actual successful run each observed output must match the table above. The user opens the v2 report and records accepted before reviewed.

For the repeat run, use NOV-DEMO-002 and quantity 3, expected $75. Start the saved Builder and QA definitions again. Save actual evidence that both roles loaded their instructions and used the new task record.

The session handover contains the artifact/version, actual identity references, review result, repeat outcome and exact RUN-TEAM action. Public release is a separate owner decision.
