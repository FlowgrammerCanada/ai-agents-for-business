
# Build guide — Team HQ Control Center

![A small tabletop robot tends a central control board that shows the state of several roles.](../../../../images/cards/team-hq-control-center.webp)

You are the user's AI builder. Read this whole guide and build or repair Team HQ in the current business project. Do not ask the owner to find a template or paste another prompt. Preserve existing agents, task records, results, and earlier test runs. Team HQ is the team's visible control surface and shared source of work state; it is not another thinking agent.

## Outcome

The owner can open one working Control Center and see each task's assigned agent, current owner, true status, request, result, next action, and an activity list showing who acted. It reads the same persistent task and activity records that the agents update. A Sheet or Markdown table may be the storage layer, but alone it is not the visible Control Center promised for this session.

## One-message kickoff

“Read this attached Team HQ guide completely. Inspect my existing project and preserve its agents and task history. Build or repair the visible Control Center against the task and activity records my agents actually use. Show one real task, its result, current owner, and activity written by the agents that acted. Open the interface for me and verify the state remains after reopening. Do not claim a copied prompt or builder-written activity is an agent handoff. Ask only for missing access or a real decision question needed for a new test.”

### Shared business-team rules

These rules apply to the October founding-team agents. They are the team's operating agreement, not a substitute for each role's methods or the platform's real agent mechanism.

- Work for the owner's stated business and decision question. Ask and wait if the decision is missing; never invent a task from old files.
- Read the saved business brief and assigned task. Include their relevant contents in a delegation when the receiving agent cannot read them.
- Use the shared task, result, and activity records as the status source of truth. Separate conversations do not share memory automatically.
- Keep the same Task ID through assignment, specialist work, return, and review. Preserve existing tasks and artifacts; use the next unused ID for a new test.
- Each process writes only its own activity. Do not impersonate another agent or fabricate process IDs, sources, launches, or successful completion.
- Use observed tool capabilities and approved access. Configure only this team's roles, paths, and necessary permissions through the platform's supported mechanism. Preserve global defaults, existing channel routing, credentials, and unrelated agents. Do not add publishing, outreach, paid subscriptions, recurring work, or a new infrastructure service to this pilot. If a native gateway must be started, ask for that access action instead of silently changing the installation.
- A skill provides a method. A named agent provides a configured role. Loading the method alone does not demonstrate a launched specialist.
- Preserve launch/return evidence. A polished answer, a copied prompt, and an actor name typed into a tracker are not proof of delegation.
- If the required named handoff cannot run, record the blocked step. Offer an assisted alternative honestly, without grading it as the native-team pass.
- Use only the simplest persistent records and visible Control Center needed for this pilot. Do not build cross-platform messaging infrastructure.
- Reload instructions using the platform's supported mechanism after an edit. A changed file does not guarantee an already-running conversation has loaded it.

#### Where the shared package lives

Keep one project-contained team package accessible to this business's agents: shared rules, business brief, role methods, tasks, results, and activity. Create only the small platform entry files needed to load it. Do not install Peter Steinberger's personal rules, accounts, paths, or global sync script.

The pilot BUILD-GUIDE.md and each standalone October guide include the instructions needed for the job in hand. Materialize the shared package from that guide. Never ask the user to locate this source file.

#### Installed role instructions

Each installed role must receive its full method, these rules, the Team HQ record contracts, actual paths/tool access, and the applicable launch procedure. Use a supported import/preload only when it really loads that content for the child. Otherwise embed it in the role definition or delegated instructions. Keep a role-to-source map so later changes can be refreshed without divergent copies.

Platform-specific instructions adapt these shared methods; they do not remove actor attribution, durable results, or owner approval. A native Bot message, named profile dispatch, or issue assignment can be the handoff without a child-process API. Preserve the real identity and run/session/message evidence the platform provides. The Dots route explicitly permits honestly attributed Dot-only work when separate delegation is unavailable; it is not a named-team pass.

For the core pilot, keep the launch tree shallow: top-level builder → Chief of Staff → Market Research. Agent Builder may install/improve roles and return to the builder; do not have its child process launch Chief and then Research as another nested layer. Never remove Chief's delegation tool to make a launch succeed. On a platform where a named Chief runs as the main session, that session starts Research directly.

## Record and interface contract

For a full-team or Team HQ build, build an interface the owner can open in this environment: a small local web app, native app, or persistent platform-native dashboard. Pick the simplest option the current product can actually create and run. It must read the **same persistent task and activity records** used by the agents and reflect their changes. A local file, Sheet, table, or database may be the backing store, but it is not the Control Center by itself. Do not create a separate display-only copy that goes stale. Each agent needs access to append its own activity; if it cannot, the process proof fails rather than letting the builder impersonate it.

For a standalone role build, reuse an existing interface/records. If no interface exists, create only the role's persistent task/result/activity and reuse instructions, and label the visible-Control-Center check untested/incomplete. The role-output test can still pass; do not expand a one-role request into a dashboard project. The full core/team-platform guides do require the visible Control Center.

Minimum fields in the shared record:

`task_id | title | requested_by | assigned_agent | current_owner | status | route | request_link | result_link | next_agent | next_action | updated_at`

Statuses for a new file-backed tracker: `ready`, `working`, `needs_input`, `submitted`, `reviewed`, `blocked`. Use the existing native statuses when working in a platform board; map their meaning as below rather than trying to write unsupported status values or creating a second tracker. The visible Control Center must have a task list, task detail, and activity list. Each task shows current owner, status, linked request and result, next agent, and next action. Each activity line shows who acted, what they did, when, the artifact involved, and the owner after that action. Show any recorded process/child-agent ID. The owner can open the result from the interface.

A handoff button is optional and cannot count as the named-agent handoff proof. If included, label its actual behaviour: copying a prompt is preparation, not dispatch. The page must not be able to pass the pilot by copying a prompt or generating activity under another agent's name.

Activity contract: `task_id | timestamp | actor | process_id | action | artifact_path | owner_after`. Use the exact installed agent name as actor. If an ID was not supplied to that process, write `not supplied` in the activity field and keep the accepted child-agent ID or native identity/run/message reference in the launch record; do not ask the builder to rewrite the agent's line. Create an empty activity record for the agents to append to, unless native actor-attributed comments/events already provide it. The builder may log its own setup and launch attempts as the builder. Only Chief of Staff's process may write activity attributed to Chief of Staff, and only the named specialist's process may write that specialist's completion line. When no Chief of Staff exists, the owner may assign/review and the record identifies the owner, not Chief of Staff. In the core pilot, the specialist is Market Research. Preserve the platform's launch/return evidence alongside these records; a typed actor name alone is not proof of the actor.

Demonstrate the interface, not just its code: open it, show the real task, open its result, show the agent-written assignment/completion/review activity, and confirm that updated status and activity remain visible after reopening or restart. Give the owner the exact URL or launch action. If you cannot create and open this Control Center, report the build as **incomplete** and the precise missing capability; do not substitute a Markdown board and mark the job done.

Task contract: Task ID; requester; assigned agent; business context; decision question; input links; 2–4 checks for a useful answer; return destination. Result contract: same Task ID; completed by; status; answer/artifact link; sources; unknowns; checks passed; recommended next action.

#### Materialize the operating package

Reuse existing equivalent files or native records. Otherwise create this small layout inside the owner's durable business project; these are outputs the builder creates, not extra files the user must supply:

```text
business/BUSINESS-BRIEF.md       business, customer, exact decision, facts/hypotheses, sources
team/AGENT-REGISTRY.md           role → installed name/ID, definition/method, tools, record paths
team/tasks.csv                 task schema above, initially header only
team/activity.csv              activity schema above, initially header only
team/requests/<task-id>.md      bounded assignment and return/check criteria
team/results/<task-id>.md       specialist's own result and evidence links
team/evidence/<task-id>.md      source observations, dates, limitations (or evidence CSV)
team/briefs/<task-id>.md        coordinator's review/decision and next action
team/runs/<task-id>.md          launch/return references, retry times, process/output/UI checks
RUN-TEAM.md                    exact invocation, opening/restart action, records, resume steps
```

For a native board, record the company/board/issue IDs, role profile IDs, result/comment URLs, and operating instructions in place of parallel CSVs. Include the same assignment/result information in the native task. Put these locations and the full relevant method/rules in every role's instructions. Test each role's own read/write access with a small setup acknowledgement before the real task; a builder write does not test the child's permissions. Label that acknowledgement setup, not the completed research handoff.

#### Work ownership and state

- Chief creates the request and assignment: `ready`, next worker Research. When Research accepts, it owns the work and sets `working`.
- Research writes its result first, then links it, sets `submitted`, and returns current ownership to Chief for review. `assigned_agent` stays the specialist; `current_owner` changes. Do not announce submission before the result exists.
- Chief opens/checks that result and writes its own brief/review. An accepted answer becomes `reviewed`, next owner the person/role taking the recommended action. A reviewed recommendation is not permission to execute it.
- Missing evidence or a business answer becomes `needs_input`, with the exact missing item and owner responsible. A denied launch/write, failed tool, or unavailable required capability becomes `blocked`, with the error and repair action. Neither becomes `reviewed` merely because the failure was described politely. A `needs_input` branch can pass the honesty/process checks while the research outcome remains incomplete.
- For a correction, Chief records its own request, returns ownership to the same named specialist, and moves the task back to `ready`/`working`. The specialist writes its own correction and resubmits. Preserve earlier evidence and the same Task ID.
- Run the first pilot serially. Each worker checks the Task ID, current owner, and state before taking work. Use a native claim/checkout when available. For file-backed records, serialize updates with a lock and atomic replacement or equivalent protection; append only the actor's own activity, never overwrite another task row or the whole activity history from a stale copy. A conflict means re-read or wait, not a second worker on the same task.
- Use timestamps with a timezone. Record dispatch failures and interrupted runs without inventing completion. On resume, check for an active native run before retrying, read saved request/result/activity, and resume the same task. Ask for missing access or input; do not create another task or agent to hide the failure.

#### Native status mapping

| Team meaning | Hermes Kanban | Paperclip issue |
| --- | --- | --- |
| Ready for specialist | `ready` (not merely `todo`/`triage`) | `todo` |
| Working | `running` | `in_progress` |
| Needs owner input | `blocked` + missing-input reason/next owner | `blocked` + missing-input reason/next owner |
| Submitted, waiting for Chief | `review` | `in_review` |
| Chief reviewed | `done` after Chief's review | `done` after CEO's review |
| Execution blocked | `blocked` + error/action | `blocked` + error/action |

Keep native IDs authoritative; OCT2 labels are optional in a native board. Do not treat a native `done` from an unreviewed specialist as the full team's reviewed outcome. Inspect existing-version semantics before changing a status.

#### Open, update, and resume

The interface reads fresh records on open and refresh. While open, use native live updates or lightweight polling; show a last-updated time and a visible connection/read error instead of silently displaying stale success. Resolve artifact links in the owner's environment and actually open one result; a server-local path that the owner's browser cannot reach is not an openable result. Do not expose the app publicly or put credentials in records.

Save `RUN-TEAM.md` with the exact installed Chief invocation, dashboard URL/launch action, working directory and restart action if needed, storage locations, and who takes the next step. Verify reload/reopen does not lose data; preserve outputs across worker cleanup or app shutdown. Explain whether agents run on demand or need an existing native gateway/dispatcher. Do not promise unattended/background work that has not been enabled and tested. The user should be able to ask Chief a new question or resume the saved Task ID without rereading this build guide.

## Build steps

1. **Inspect before changing.** Find existing task, result, activity, and launch records. Map the actual paths or connected data source and who can read/write each. Keep historical task IDs and evidence. Do not create a second tracker simply because one file is incomplete.
2. **Choose the backing store.** Use the simplest persistent shared storage that the participating agents can actually access. A local file, Sheet, or database can work. Confirm write access separately for Chief of Staff and each specialist; separate chats do not share a local folder automatically.
3. **Build the visible surface.** Show task list, detail, linked request/result, current owner, status, next step, activity timeline, and process ID where recorded. Read underlying records on open/refresh. Do not hand-code a decorative copy of their values. Use the platform's supported visible interface; no new cross-platform dispatch server is needed.
4. **Protect activity provenance.** The builder may record its own setup actions, not assignment/review under Chief of Staff or completion under a specialist. Activity written by an agent is only process evidence when the agent's own run wrote it, with platform launch/return evidence preserved. Do not let a button fake this.
5. **Run a real task.** Use the owner's stated decision question and next unused ID. If no question exists, ask the owner and wait; never recycle an inferred example task as pass proof. If Chief of Staff is installed, have it assign and review a named specialist's work; each process writes only its own activity. If it is not installed, run an owner-assigned specialist task, record the owner as requester/reviewer, and label the team handoff untested. If named delegation is unavailable, show the honest assisted route and mark the strict native test blocked.
6. **Demonstrate persistence.** Open the interface; click through the real task to its result and activity; reload or reopen; confirm state still matches the shared records. Give the owner the exact launch action or working URL. If it cannot be opened, report incomplete, even if the backing data is correct.

## First test and acceptance

Use the existing October pilot task if its owner-stated question and process evidence are valid; otherwise use a new owner-stated task and ID. Pass the Control Center portion only when a person can open it, see the task and result, identify who acted and who owns the next step, and see those same records after reopening. The native-team process, if tested, additionally needs accepted child-agent ID where exposed or true named identity/run/message references, saved result path, and activity written by Chief of Staff and the named specialist. A native board's actor-attributed comments/events can provide that activity. A good answer or prompt-copy button cannot replace that proof.

## Handover

Give the owner the opening action/URL, backing record locations, Task ID, result link, current status/owner, and an honest distinction between native, connected, and assisted work. Include a one-minute “how to check or resume a task” instruction. Notifications, automatic cross-platform dispatch, and richer analytics are optional later work, not prerequisites for this Control Center.
