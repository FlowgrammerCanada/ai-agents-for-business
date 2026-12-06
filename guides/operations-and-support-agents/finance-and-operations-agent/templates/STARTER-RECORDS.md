> This file is for your AI, you don't need to read it.

# Build records

> For the AI builder. Fill these from the interview and observed runs. Use the owner’s equivalent records if they exist.

| Template | Save as or use for |
| --- | --- |
| [BUSINESS-BRIEF.md](BUSINESS-BRIEF.md) | Owner-approved recurring job, first outcome, limits and evidence |
| [build-sheet.json](build-sheet.json) | Approved scope and saved setup, with a field guide and worked example below |
| [AGENT-REGISTRY.md](AGENT-REGISTRY.md) | Role identity, method, workspace, actual launch and reopen |
| [ASSIGNMENT.md](ASSIGNMENT.md) | One filled request per task, for example `requests/<task-id>.md` |
| [VALIDATION.md](VALIDATION.md) | Expected and observed checks, review and corrections |
| [review-record.json](review-record.json) | Save as `result.json` beside each version’s `result.md` and `handoff.json` |
| [RUN-TEAM.md](RUN-TEAM.md) | The owner’s instructions for reopening the role and both results |

Prepare the build sheet before approval, then save it as `build-sheet.json` where the owner agrees. `business` records the recurring job, audience, owner and boundaries. `agent` has the observed route, role and actual method/reopen action. `scope` records permitted sources and destinations, decision maker and actions. `evals` holds the two requests with expected results and observed status. `checkpoint` names the latest stage, task, version, observed artifacts and next action. Empty values mean undecided.

See the [filled example](../../../../worked-examples/finance-and-operations-agent/build-sheet.example.json). Store no credentials. For outputs, use a versioned location such as `results/<task-id>/<version>/` or the owner’s equivalent. Give the role a real destination in each request.
