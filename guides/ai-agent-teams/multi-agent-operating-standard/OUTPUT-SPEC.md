# Output and Operator View

The user should see the business result first. Provide enough evidence to inspect the team without requiring them to read every transcript.

## Result for the user

Include the workflow ID, task requested, final artifact or link, concise result, evidence, unresolved issues and any decision needed. State what each agent contributed. Distinguish a recommendation from an action already taken. List actual external effects and their receipts, or state none occurred.

Show status as verified and delivered only when both happened. If blocked, lead with the usable partial result and the specific missing input, access or failed check. State which actions remain manual. Failed or skipped workers must not disappear from the summary.

## Team status view

Use the launch skill's overview or an existing suitable interface. Show:

- Approved roster with roles, availability and verified connection route.
- Workflow/task IDs, current owner, native state and mapped status.
- Assigned work, received results and review verdicts.
- Active workers, elapsed time, attempts/messages used and remaining limits.
- Cost or usage measurements, with unknown values labelled unmeasured.
- Approval requests, stop control and unresolved worker states.
- Links to artifacts, checks, run log and recovery instructions.

Show the last update time. A generated HTML page may be a static snapshot; label it so the user does not mistake stale status for live monitoring. Do not add a custom dashboard if the native view plus saved records meets the need.

## Persisted evidence

Store a concise event log with timestamps, task/attempt IDs, actor, event, previous/new state and receipt or artifact reference. Store changes to owner and policy revision. Redact secrets and avoid retaining unnecessary full transcripts. Agree retention and location based on the data involved.

Keep final delivery receipts separate from worker completion. If the chosen destination fails, retain the verified artifact and report delivery blocked. Before retrying, check whether the first attempt was delivered despite a lost acknowledgement.

See [the fictional example](sample-output.md) for the expected level of detail.
