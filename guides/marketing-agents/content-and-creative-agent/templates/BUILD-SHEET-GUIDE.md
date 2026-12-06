> This file is for your AI, you don't need to read it.

# Fill the build sheet

> For the AI builder. Use the [blank template](build-sheet.json).

| Field | What to record |
| --- | --- |
| `_schema`, `_note` | Keep the schema and record-use note. |
| `problem`, `intent` | The work to be done, intended business result, recurring job, audience, channel, format, voice and constraints. |
| `agent` | Saved name, description and operating instructions. Record a model only when selected, tools only when used, and a skill only when the platform actually loads it as a skill. Use `method_location` for ordinary instructions or a knowledge file. Record the actual reopen action and use `null` for unspecified memory. |
| `workspace`, `scope` | Exact owner-approved project, permitted reads and writes, approved actions and excluded actions. Leave packages empty for this standard-library pack unless the scope adds one. |
| `outcome` | Describe what useful work looks like using the interview answers. Keep the rubric check IDs. Leave `max_iterations` null unless the owner sets a limit. |
| `trigger`, `integrations`, `secrets` | Use on-demand, with null schedule and time zone. Leave integrations and secrets empty for the standard build. Store no credentials in this record. |
| `output` | Format, kind of destination, exact project path or location, and reviewer. |
| `scope_approval` | Pending until approved. Then record the owner and their approval reference. |
| `evals.cases` | Separate first and repeat task IDs, request locations, observable expected results and status. Keep any pending owner-fit decision visible. |
| `versions` | Record the initial approved setup and current saved role version or reference. Store each output and decision under its own task ID and version. |
| `checkpoint` | Track scope, setup, access, draft, review, correction, repeat and handoff. Record the current task ID, result version in `brief_version`, openable locations, next owner and exact next action. Use the draft stage in the second role request. |

Prepare the read-back in the conversation or an already approved drafting location. Save `build-sheet.json` to the working project after the owner approves the scope. Record file paths and native role identities from the actual setup.
