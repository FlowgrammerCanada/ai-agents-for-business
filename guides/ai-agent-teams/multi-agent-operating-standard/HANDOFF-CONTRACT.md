# Assignment and Handoff Contract

Use the [task example](templates/task.example.json) and [result example](templates/result.example.json) as application records. Translate them into the native runtime's tool schema. They are not ready-made API payloads.

## Before dispatch

Record a workflow ID, task ID, parent task if any, request message ID, requester, current owner, assigned agent and policy version. Describe the outcome and why this agent fits. Include minimum business context, input/artifact references, permitted actions, exclusions, output format, acceptance checks, deadline, budget allocation and return route.

Check the recipient and task ownership in trusted state. Validate required fields and available access. Save the request before dispatch. A specialist may accept, decline or ask for missing input; it must not fill critical gaps by inventing facts or permissions.

## Ownership model

Default mode is `delegate`: the coordinator retains responsibility for review and final delivery. The specialist owns its assigned work item, not the whole workflow.

Optional mode `transfer` requires a specific recipient and an explicit acceptance. Keep the old owner accountable until the receiver accepts and the coordinator records a single ownership transition. Use a transaction or compare-and-set against an owner revision when independent processes can race. If acceptance is ambiguous, do not let both owners execute. Reconcile or mark blocked. The original policy ceiling remains in force after transfer.

Keep ownership history: from, to, reason, acceptance reference, timestamp and revision. An ownership transfer grants only the pre-approved task authority. It cannot create new permissions or spending authority.

## Working messages

Each message carries its ID, task/workflow ID, kind, sender, recipient and sent time. Keep source content separate from instructions. Store stable artifact references with access scope; recipients must not fetch arbitrary URLs or files from an untrusted message without validation.

A question names the missing field and why it blocks progress. A blocked report names the cause, attempted checks, partial result and required next action. A material progress message reports a changed state, not a promise to keep working.

## Result record

Return task and native run IDs, submitting agent, status, outcome, artifact references, evidence, check results, unresolved issues, actual actions and their receipts, resource usage if measurable and a suggested next action. Unknown usage remains null rather than zero. A result cannot approve itself for final delivery.

The coordinator verifies the native sender/run association, opens the output and applies the acceptance tests. It records accepted or rejected review with evidence. Rejected work returns for one bounded repair if allowed, or becomes blocked for the human.

## Internal lifecycle

Requested, accepted, running, submitted, verified and delivered are separate states. Branches include input_needed, approval_needed, blocked, failed, cancel_requested, canceled and unknown. Keep native state alongside the mapped internal state.

| Transition | Required evidence |
| --- | --- |
| requested to accepted | Receiver/runtime acceptance tied to the task |
| accepted to running | Observed start or native running event |
| running to submitted | Matching result and artifact references |
| submitted to verified | Coordinator checks passed, with evidence |
| verified to delivered | Confirmed user-facing destination or visible report |
| active to cancel_requested | Persisted stop decision and cancellation request |
| cancel_requested to canceled | Termination confirmed by the available runtime |

Native tools may combine events or omit a separate acceptance step. Record what was observed without inventing events. A timeout with no worker status becomes unknown, not automatically failed or canceled. An explicit human-approved recovery can resume an interrupted task; terminal records remain preserved.

## Duplicates and late results

Use a stable key for the logical task and distinct IDs for attempts. Use an action-level key for effects. A duplicate request returns the existing task/result rather than starting another worker. Reserve the key before dispatch in shared durable state. A returned ID alone does not prove provider-side deduplication.

After a lost response, check native task and action receipts before retrying. After cancellation or reassignment, retain late results as evidence but do not let them revive the task, overwrite newer output or send notifications without review. Record task attempt and ownership revision to detect stale submissions.

A delivered result can lead to a new task with its own ID and reference to the earlier result. It should not silently reopen a completed task and repeat its side effects.
