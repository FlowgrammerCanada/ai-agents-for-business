# Troubleshooting

| Symptom | Check | Next action |
| --- | --- | --- |
| launch-agent is missing | Supported skill/instruction mechanism | Use the companion workflow with disclosure, or verify an approved installation source |
| Agent appears in directory but cannot be called | Actual runtime ID, allowed targets, route and availability | Correct discovery/configuration; do not guess an ID or create a duplicate |
| Existing peer is busy | Current work and owner's permission to interrupt | Queue a separate assignment or ask before interrupting |
| A message says accepted but nothing returns | Chosen completion mode, native status and deadline | Use the documented result path; mark blocked/unknown if it cannot be resolved |
| Worker asks the same question repeatedly | Missing task context and exchange counter | Supply known context once; stop at the agreed limit |
| Worker acts outside its job | Effective tool permissions and identity checks | Remove unsafe access, rerun denial test; a stronger prompt alone is insufficient |
| File changes disappear | Shared writer ownership and stale attempts | Separate outputs, reconcile revisions, integrate through one owner |
| Duplicate output or notifications | Task/action keys and delivery receipts | Reconcile first attempt before retrying; preserve reviewed state |
| Token/cost use grows | Attempts, resumes, active peers and unbounded waits | Stop new work; apply aggregate controls; expose unmeasured usage |
| Cancel was requested but worker remains active | Runtime cancellation semantics and process/session status | Mark unknown until confirmed; use authorized human stop route |
| Reboot loses the workflow | Durable task store and saved native IDs | Restore known state and reconcile outputs; do not relaunch blindly |
| Agent claims another agent approved sending | Trusted human approval record | Reject relayed consent; request approval for the exact action |
| Manual chat works but background run fails | Credentials, permissions and delivery in background context | Keep on-demand mode until that route is tested |
| Every role is in one generated answer | No distinct agent runtime receipts | Label it a planning simulation; connect real specialists before claiming completion |

Keep the last successful task state and partial artifacts when blocked. Report the failed stage, observed error, checks attempted and the one decision or access change needed. Never fix a permission failure by silently enabling unrestricted access.
