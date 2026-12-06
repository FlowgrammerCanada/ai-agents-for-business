# Working files for Launch Agent

After scope approval, put these in the permanent project location the owner approved. Reuse existing files if they serve the same purpose. Do not generate duplicate packs or require scripts. If the tool outputs text only, return the corresponding named, copy-ready blocks so the owner can save them.

| File | What to write |
| --- | --- |
| `build-sheet.json` | Use this role’s blank build-sheet template. Record the approved job, permissions, input and output locations, checks and run/review versions. |
| `SAVED-ROLE.md` | Reusable method, specialist skill pack and approved limits. Keep one-off sources and answers out. |
| `outcome.md` | Three to six observable pass/fail criteria. |
| `first_prompt.txt` | First assignment and its allowed evidence. Keep the distinct second assignment separate until the repeat run. |
| `evals/case-01/input.md`, `evals/case-01/expected.md` | First verified input/output pair. Save expected only after grading and owner review; note the source and result versions. Later cases have separate folders and stay out of the first run. |
| `NEXT-DIRECTIONS.md` | v0: what works now. v1: next concrete extension, its approach, and approvals. v2: what follows only once v1 is working, with the improvement it should deliver. |
| `LAUNCH.md` | Tool, approved workspace, role file, exact start message, required inputs, save location, how to check the run and how to resume. |
| `IDS.env` | Plain reference labels only, for example `ROLE_NAME=`, `WORKSPACE_REF=`, `FIRST_RUN_REF=`, `SECOND_RUN_REF=`. Omit an ID you did not observe. **Never store API keys, tokens, passwords or credentials in this file.** |
| `agent-overview.html` | Fill [the static overview template](overview-template.html) with the role, job, workspace, next action, observable status, checks, run log and v0/v1/v2 plan. Generate once after approval and refresh as the run changes. Escape text values and omit credentials. If you can only use chat, show the same fields in an overview table. |

Set the trigger on the overview to **manual**. List live delivery, timers and triggers in the roadmap if requested. They are not part of this draft-only build.

Starter files: [LAUNCH.md](../../../templates/launch/LAUNCH.md), [NEXT-DIRECTIONS.md](../../../templates/launch/NEXT-DIRECTIONS.md), [IDS.env](../../../templates/launch/IDS.env), and [eval record](../../../templates/launch/EVAL.md). In the full guide use the embedded sections with the matching filenames.
