> This file is for your AI, you don't need to read it.

# Launch Agent for Product Marketer

> For the AI builder only.

Use the [bundled Launch Agent](skills/launch-agent/SKILL.md) and its [interview prompts](skills/launch-agent/references/interview.md). The builder runs the workflow. The user confirms the scope, answers questions, and reviews the work.

Use the [starter records](templates/STARTER-RECORDS.md) for assignments and grading. Save the agreed checks in the build sheet and reopen steps in `RUN-TEAM.md`. Use the current tool’s question control or ask in chat.

## 1. Discover and confirm the job

Start with the tools and files the user already has. Carry forward relevant answers and approved choices from the work the owner shares. Ask what the user wants to get done today. Follow up only for missing decisions. For example, ask about their current alternative or where the result should go only when it changes the build. Continue with decisions the owner has already confirmed.

Define a useful first result in the user's words. Confirm the user’s own offer, audience, action, evidence, reviewer, and save location. Use the fictional business if they choose practice. Check what the tool can open, save, and reopen. Agree on the smallest first assignment it can support.

Use the owner’s business or idea by default. Agree on the two requests using the [request instructions](BUILD-GUIDE.md). One offer is enough. The second assignment can use that offer on a different surface. Use the included cases in order if the owner chooses practice. Save the outcome criteria before seeing the result.

## 2. Read it back and get scope approval

Copy [the build sheet template](templates/build-sheet.json) into the approved project as `build-sheet.json`. If the user already has a build sheet for this role, use it to prepare the scope. Keep its current approval in place until the user approves any changes. Record the working path in `AGENT-REGISTRY.md`. Record the agreed job, exclusions, locations the role may read or write, and actions it may take in the build sheet. Record where the role will live. In the build sheet’s cases, record each task ID, saved request location, and agreed result. Give a compact read-back and wait for your approval before installing or changing an agent or implementing the proposed scope. Scope approval covers the build and the assignments. Record claims and release decisions separately.

The owner reviews the handoff. An existing role can receive it after the owner approves the transfer. If you transfer it, check that the recipient can open the reviewed version.

## 3. Build and run

Follow the platform setup for this tool. Use the bundled skill directly or load it through the tool if supported. Save the role, build sheet, and two requests. Use the stages in the build guide to check access, send the first draft, and apply any correction. Open the files the role actually saved and record what you observed.

Keep one current checkpoint on the build sheet: `scope`, `setup`, `access`, `first_draft`, `review`, `correction`, `repeat`, or `handoff`. Record the current task and version, links to work already saved, who owns the next action, and the next action itself. Update it after every stop and continue from it after an interruption. A successful draft returns to the owner for review with zero approved claims in the draft export. Show the brief and two angles, say what to inspect, and ask for changes and exact claim approvals in that same review request. If review changes the copy or evidence, create a new draft version and a fresh pending review record. Keep the earlier approval with its original version. Confirm the final exact wording on the new version before replacing its draft handoff. If review declines approval, record the decision and leave that export draft. A draft with useful copy can still have a release hold.

## 4. Grade, correct and hand over

Group the guide's PM checks into the agreed outcome rubric: intake and scope, positioning and evidence, message variants and proposed test, review and handoff, repeat and reuse. Use the actual artifacts and ask the user to judge business fit. Fix failed checks and rerun the affected case within the skill's three-iteration limit. Give the reopened role a different second assignment. Check that it uses the second task’s sources. A pending or declined claim approval on the first assignment does not block running the already-approved second assignment as a draft. Save the exact run, reopen and resume actions in `RUN-TEAM.md` or the user’s equivalent existing note. Use the [resume template](templates/RUN-TEAM.md) if no note exists. Save the reopen note after the first setup. If the tool only accepts text, give the owner the filled resume note separately. Prepare the text for the saved role and its current request separately from the resume note and earlier results. Use the note’s saved second-assignment instruction in a separate invocation of the saved role. Fill in the exact launch action and prepared request yourself. Update the note with both result links after the repeat. Record which steps ran and which are still blocked or untested. Keep the earlier work available.

## 5. Resume without starting over

On resume, read the saved build sheet, approval, agent definition, task state, latest result and tests. Continue at the first unfinished step. If the record is waiting for a decision, ask for that decision. If it is already approved, continue without asking again. For another task inside an approved scope, load the saved Product Marketer and ask only for the new assignment. Reopen the interview only when the user's goal or permissions actually change.
