# Template Notes

These are original application-level examples for the build. They are not OpenClaw, Hermes, Claude, OpenAI or Grok configuration schemas. The builder translates them into the chosen runtime and saves the actual implementation beside the launch skill's build sheet.

| Template | Generated record |
| --- | --- |
| [business-brief.md](business-brief.md) | User's task, context and decisions |
| [agent-directory.example.json](agent-directory.example.json) | Real roster, native identities, scoped capabilities and routes |
| [team-config.example.json](team-config.example.json) | Approved ownership, communication, limits, trigger and delivery policy |
| [task.example.json](task.example.json) | Assignment and current ownership/state |
| [result.example.json](result.example.json) | Specialist submission with evidence and pending review |
| [approval.example.json](approval.example.json) | Action-specific approval request and trusted receipt |
| [permission-matrix.csv](permission-matrix.csv) | Per-agent permissions and enforcement evidence |
| [test-results.csv](test-results.csv) | Expected versus observed test results |
| [capability-checks.md](capability-checks.md) | Runtime methods, route proof and control limitations |
| [coordinator-instructions.md](coordinator-instructions.md) | Coordinator role, completed with real bindings |
| [specialist-instructions.md](specialist-instructions.md) | Bounded specialist role |

## Complete before enabling execution

Replace example IDs with real directory IDs and preserve consistent references. `kind` identifies an existing persistent agent, reusable role, external service or proposed role. Record native IDs and verified routes without secret values. Replace fixture references with approved input/output references; fixture labels resolve to sections in the package's sample output only.

Set an accountable human, policy approval and version, actual state store, deadlines, permissions, stop route and output destination. Select a message-size/reference strategy and at least one measurable usage control appropriate to the environment. Null means unknown or not configured, never unlimited permission or zero cost. Mark unsupported controls explicitly in the enforcement record. Keep the trigger disabled until the chosen on-demand or recurring route is ready and approved.

The template's `approved: false`, unverified connections and empty tool lists prevent it being mistaken for a live setup. A builder must validate required fields and reject unconfigured execution in the generated system. Editing this JSON does not itself grant runtime authority.

Keep accepted decisions in one place. The launch build sheet points to these authoritative records; reports and the overview are projections with revision/update information. Runtime receipts and human approval evidence cannot be fabricated from templates.
