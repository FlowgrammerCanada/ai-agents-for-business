# Practice walkthrough

> For the AI builder only. The people, organizations and results in this practice are fictional.

Use [the practice inputs](../../guides/ai-agent-teams/self-improving-agent/practice/inputs.json). Confirm the scope, storage and reviewer with the owner. The [upstream handoff](../../guides/ai-agent-teams/self-improving-agent/practice/UPSTREAM-HANDOFF.json) is optional. Use it only for the integration exercise and give the role only approved input. For standalone practice, leave it out and use the first request’s other sources. The standalone-first.json record models that result.

| Stage | Assignment and evidence | What to open and check |
| --- | --- | --- |
| Access | IMP-PRACTICE-001, one approved first-request source and the actual save location. | Open the acknowledgment. It records the task, the source, a fact from it and where the acknowledgment was saved. |
| Work | IMP-PRACTICE-001 v1, only the first request and its evidence. | E1 improves. E2 and E3 stay correct. Flag the remaining risk for valid zeros and keep the change a proposal. |
| Owner review | Open the actual version with the owner. | Keep their exact decision with v1. The sample acceptance is fictional. |
| Correction | IMP-PRACTICE-001 v2, the new input and exact prior version. | E4 regresses. Hold the candidate even though E1 improved. Leave the baseline unchanged. |
| Fresh run | Open the saved role separately for IMP-PRACTICE-002 v1 and assign only its evidence. | Save a focused proposal and mark candidate evidence missing. No invented score or pass claim. |

[Compare your result after the run](REVIEW-AFTER-YOUR-RUN.md).
