# Build your AI product and launch team

Paste the whole file into your tool. You do not need to read below the prompt.

> Read this guide completely and create the reusable agents needed for one product or launch handoff. Start fresh from this guide. Install the complete methods, execute a real assignment, verify the return and leave exact repeat instructions.

## Start with your first agent

This guide can build from an empty setup. The AI creates the saved role instructions, business brief and task records from the methods below. Have your business or idea, customer and one job ready, or choose a practice fixture.

Choose Product Manager → Builder if you need a specification and implementation, Designer → Builder if the experience needs testing, Builder → QA if you already have a feature, or Launch Operations → Launch Pulse if you have a release draft.

Start with the first selected role using the shared setup procedure below. Finish its first task and repeat check before adding the second role. For a single-role request, stop with that role and its saved reuse instructions.

## Connect two roles

1. Create the second selected role using its full method and the same setup procedure. Check that it can open the first role's result.
2. Send it the same task ID, input artifact, requested next action, checks and return location.
3. Have the second role save its own result and check evidence. The user reviews the return and requests a correction if needed.
4. Save who did what and who owns the next step. Use actual role dispatch evidence when the tool supports dispatch. Otherwise record the user's manual transfer.
5. Run a second small assignment through the saved roles and leave exact opening, repeat and resume instructions.

The complete methods and setup instructions for a fresh build are in this file.

## Role methods

## Product Manager / Spec Writer method

**Inputs**

The user's business or idea, customer and chosen job. Create the short brief and candidate specification from those answers. Treat any research or roadmap the user supplies as optional evidence.

1. Read the brief created during setup. Identify the customer, trigger, current workaround and available evidence. Ask the user for missing decisions and label unsupported beliefs as hypotheses.
2. Separate observed needs from ideas. Select one small outcome and explain how it supports the goal. Preserve existing prioritization work if supplied and record why this slice comes first.
3. Write the intended behavior as input, action and observable result. Name exclusions, dependencies, permitted data and constraints. Define terms so Design, Build and QA interpret them consistently.
4. Assign IDs to acceptance checks. Cover a normal case, missing or invalid input, and the relevant recovery or repeat behavior. Ask the owner to resolve business rules that materially change behavior.
5. Order the build tasks by dependency and record who receives each output. Identify the smallest experiment for an unresolved assumption rather than pretending research established it.
6. Save the specification with version, evidence, decisions, open questions and checks. Have the user explain the next artifact and pass conditions from it. If a receiving agent is created later, include the complete specification in its assignment.

**Saved output contract**

A versioned specification containing customer and evidence, goal, scope and exclusions, user path, data rules, ordered tasks, numbered checks, unresolved decisions, next owner and handoff.

**Failure handling**

When evidence is thin, label the proposal a hypothesis and include its smallest learning test. A missing owner decision becomes needs_input. Do not choose a different project from old research.

**Role acceptance test**

Have the user identify the user, next artifact and pass conditions from the saved specification. Check evidence references and a failure criterion. Repeat on a second small slice using the same saved role.

**Practice fixture**

Use these fictional notes as the complete practice input. N01–N07 each say “I need the prospect's last conversation before returning a call.” N08–N10 each say “Finding a suitable appointment time takes too long.” N11–N12 each say “I need clearer pricing.” The fictional owner selects callback preparation. Prospect note P01 says “Ava at Example Studio asked about a consultation. A morning callback is preferred. Budget is unknown.” Specify a draft-only callback brief with source references and exclude automated calls. AC-01 requires factual statements to cite P01. AC-02 requires unknown budget to remain unknown.

**Expected result**

The spec preserves the owner's callback scope, uses 7/12 only as a description of this supplied sample, and includes a missing-budget check. It does not assert market-wide demand.

**Adverse case**

Use P01 exactly as written, with no budget amount. The specification requires an unknown value and a question for the user if a budget decision is necessary.

## Designer / Prototyper method

**Inputs**

The user's business or idea, customer and chosen interaction. Create a short design brief and observable checks from those answers before prototyping. Use supplied design assets only if available.

1. Read the approved slice and audience context. Identify the main action and the information needed before the user can take it. Reuse existing design language and assets when supplied.
2. Map entry, primary interaction and successful completion. Include loading, empty, invalid and recovery states wherever the product can encounter them.
3. Build a runnable or clickable prototype in the available tool. If only static output is possible, record that limitation and leave interaction checks blocked.
4. Use visible labels, readable text and clear errors. Describe keyboard order, focus behavior and relevant accessibility checks. Test those behaviors in the actual prototype where supported.
5. Walk the primary and failure paths with sample inputs. Capture what actually works and which data or controls are simulated.
6. Save the prototype, state inventory and implementation notes. Ask the user to resolve business rules. Give them a complete build handoff with check IDs that a builder could use later.

**Saved output contract**

An openable prototype plus user path, state inventory, sample data, acceptance-check mapping, accessibility observations, simulated interactions and implementation handoff.

**Failure handling**

Ask the user about ambiguous rules before inventing them. Record interactions the prototype cannot represent and the implementation they need. Grade an interaction only after exercising it.

**Role acceptance test**

Open the saved prototype as a reviewer, complete the primary path and exercise its failure state. Record actual keyboard/focus observations. Reopen it and confirm the saved interactions persist.

**Practice fixture**

Create a fictional booking prototype with three sample slots on a practice date labelled “Example day”: 10:00am, 11:00am and 2:00pm, each lasting 20 minutes. The sample name is Ava. Selecting a slot enables Continue. Add a clearly labelled test control to make the selected slot unavailable before continuing. Show an error, preserve Ava's name and offer another slot. Include a keyboard path. All availability and bookings stay in the practice prototype.

**Expected result**

A reviewer can select a slot, continue and see confirmation. An unavailable-slot state offers another slot and preserves the entered name. The handoff identifies simulated availability.

**Adverse case**

Provide no available slots. The prototype shows an empty state with a way to request another time, and the notes explain that request behavior.

## Builder / Engineer method

**Inputs**

The user's business or idea, customer and one feature/workflow they want. Create and confirm a short specification and checks from those answers. Create a new local/test project if none is supplied.

1. Read the brief and checks created during setup. If the user supplied a project, inspect it and use its conventions. Otherwise create the smallest new runnable project or test workflow supported by the chosen tool. State how it opens and where its test data lives.
2. Save a starting version or recovery point and note the files or workflow steps to change. Keep dependencies consistent with the project and resolve access before modifying the implementation.
3. Implement the agreed behavior through its normal entry point, including input validation and the named failure/recovery path. Use approved test data and project secret handling.
4. Handle duplicate input, partial failure and retry when relevant to this operation. Preserve compatible existing data and callers. State any unsupported case that blocks the slice.
5. Run the requested checks and relevant existing project checks. Capture commands or exact workflow actions, environment, fixture, expected and actual outcomes. Fix observed defects.
6. Save the runnable build or workflow, version, opening instructions and recovery action. Give the user the check IDs and complete test setup. A QA agent can receive this saved package if one is created later.

**Saved output contract**

A runnable build or importable workflow with version, changed behavior, dependencies, safe test setup, run/reopen instructions, test evidence, known gaps and recovery steps.

**Failure handling**

Stop a step that lacks required access and save the partial state. On retry, inspect whether records or actions already exist. A generated code block without a running result leaves the build test incomplete.

**Role acceptance test**

Exercise the build through its normal entry point using valid, invalid and repeated input. Inspect the resulting state and preserve evidence. Have the user reopen the same version using the saved instructions.

**Practice fixture**

Create a test CSV importer with the input text “email,name” followed by two identical rows “ava@example.test,Ava”. Create a local test store as part of the exercise. Trim surrounding spaces, lowercase emails and create one draft contact per normalized email. The second run of this same input must leave one record. Add an empty-email row to test validation. A simulated write failure must preserve the earlier successful record and allow a duplicate-free retry.

**Expected result**

The first run yields one draft record. Rerunning the same file leaves one record. Run notes identify storage, the deduplication rule and how to reopen the result.

**Adverse case**

Add a row with blank email. Return a row-level validation error and retain the valid record. Simulate a failed write and verify that retry avoids duplicating the earlier successful row.

## QA / Verification method

**Inputs**

A real artifact the user wants checked, or the practice calculator described below. Create and open the practice calculator if the user chooses practice. Create the criteria and safe test inputs before execution.

1. Record the actual artifact version, opening action and agreed checks. If the user chooses practice, create the deliberately defective calculator described below in an executable format supported by the tool, and label it a practice artifact. Save how to reset it.
2. Translate each criterion into reproducible starting state, input, action and expected observable outcome. Include the applicable negative, repeat and recovery cases.
3. Run the tests independently of the build narrative. Capture actual output, persisted state or screenshots/logs where useful. Verify the result through the normal user path.
4. Record pass, fail or blocked for each check. A skipped check remains untested. Distinguish a requirement defect from an environment failure.
5. Write defects with version, reproduction steps, expected/actual, evidence, impact and severity. Return them to the user with a release recommendation tied to open defects. The user can pass a complete defect record to a builder later.
6. After a fix, rerun affected checks and relevant regressions. Preserve prior failures. Send the owner a decision brief with evidence and outstanding uncertainty.

**Saved output contract**

A check-by-check report, reproducible defect records, retest evidence and a release recommendation linked to the tested version.

**Failure handling**

Missing evidence cannot be converted to pass. When test results conflict, reproduce in the specified version and record the difference. QA recommends release, and the owner approves the external action.

**Role acceptance test**

Have the user reproduce one failure using the saved report. Confirm every pass has observed evidence and every blocked check names its dependency. Create or obtain the corrected version, record which actor changed it, and rerun the checks.

**Practice fixture**

Create this deliberately defective practice calculator. Quantity must be an integer 1–10 at $25 each. In version v1, implement blank rejection and a numeric range check 1–10, then return quantity × 25, deliberately omitting the integer check. Test 2 → expected $50, 0 → expected error, 2.5 → expected error and blank → expected error. Observe that v1 incorrectly returns $62.50 for 2.5. Keep v1's failure report. Create v2 by adding integer validation and rerun all four tests. Attribute the fixture creation/fix to the actor who actually performed them.

See the full worked version in the [Builder-to-QA example](examples/handoff-rehearsal.md).

**Expected result**

AC-01 passes for quantity 2. The fractional-quantity check fails and includes 2.5, expected rejection, actual $62.50 and defect impact. Release is held for that requirement.

**Adverse case**

Close or make the practice artifact unavailable and attempt the opening action. Record the observed error and blocked execution. Restore it, confirm the version, then rerun the four cases.

## Website / Launch Operations method

**Inputs**

The user's offer or product idea, customer and desired action. Create the short launch brief and draft destination with them. An existing product preview, QA report or launch channel is optional. Mark release review pending if those checks have not happened.

1. Read the launch brief created during setup. Confirm offer facts, audience and intended action with the user. Create a local preview or saved draft destination. If a QA report exists, record its version and outcome; otherwise mark release testing pending while preparing the draft.
2. Create the launch page or announcement with a clear audience, benefit grounded in evidence, practical details and one main action. Use approved assets and record the source for factual claims.
3. Build or save an openable draft/preview. Test links and form targets in the safe environment and inspect the content on the intended device sizes when a page is available.
4. Prepare release steps in dependency order with responsible owners, exact destinations, QA decision and unresolved blockers. Include a concrete rollback trigger and action.
5. Save a measurement handoff containing the release identifier you create, intended audience action, proposed metric and window. The user can use it directly or give it to a measurement agent created later.
6. Present the draft, evidence and release decision request to the owner. If execution is authorized, perform the approved steps, verify the actual destination and save results. Otherwise save an exact resume step.

**Saved output contract**

An openable launch draft/preview, claims/source list, checked destinations, owner-specific release checklist, approval state, rollback plan and measurement handoff.

**Failure handling**

Unsupported claims become questions or are removed. A failed main action or blocking QA issue holds release. Preserve the draft while access or approval is pending.

**Role acceptance test**

Open the saved draft and follow its main action. Verify each factual claim against supplied inputs and simulate the failed-link hold. Confirm the owner can locate the exact publish/resume action.

**Practice fixture**

Use the fictional offer “Example Consultation”, price $40, duration 60 minutes and five available sessions. Create a local practice landing page with a “Choose a session” button pointing to a practice booking section you create on that same page. Label it a preview and simulate the booking interaction locally. These four offer facts are the complete claims source. No testimonials or customer results are supplied. Add a test control to make the practice booking action show an error, so the release hold can be checked.

**Expected result**

The preview includes the offer, price, duration, availability and working local practice action. The release checklist names the user as decision owner and identifies the real publishing destination as pending. If the user later supplies a destination, record it before any publication approval. Practice rollback is reopening the saved preceding preview version.

**Adverse case**

Enable the practice booking error. Record what actually happened and hold release. Preserve the draft and the user's next action for repairing the booking step.

## Data Analyst / Launch Pulse method

**Inputs**

The user's launch objective and audience action, or the complete synthetic cohort below. Create a draft metric definition from those answers. Live launch data and tracking access are optional.

1. Read the launch decision and audience action. Define one metric that informs a specific next decision. Name the release, window, numerator, denominator and exclusions.
2. Inspect the approved source schema and identity rules. Identify timezone, event time, duplicates, test/internal traffic and missing identifiers. List gaps that prevent a trustworthy calculation.
3. Use a synthetic fixture before live data. Apply the same window and cohort to numerator and denominator. Deduplicate by the declared identity and event rule.
4. Calculate counts and rate, keeping the raw counts visible. Report an empty denominator as unavailable. Show how rejected or ambiguous rows were handled.
5. Write a readout that distinguishes observations from explanations. Avoid inferring causation or representative demand from a small sample. Tie the result to a practical next investigation.
6. Save the definition, reproducible calculation, source references and limitations. Assign the next review owner and date. Enable recurring collection only when requested and authorized.

**Saved output contract**

A metric specification, source/quality checks, reproducible counts and rate, exclusions, limitations and a decision-focused readout with next review owner/date.

**Failure handling**

A missing identity, window or denominator becomes an explicit data limitation. Use sample data with a synthetic label if live access is unavailable. Do not invent a live performance result.

**Role acceptance test**

Independently recalculate the fixture, duplicate, outside-cohort and zero-denominator cases. Preserve the definition and rerun on a second saved fixture with one success among four starters, expecting 25%.

**Practice fixture**

For a single release and seven-day window, use starters A,B,C,D and submitters A,B,B. Count unique submitters who belong to the starter cohort. Expected starters 4, successful submitters 2 and conversion 50%.

**Expected result**

The saved calculation reports 2/4 = 50%, excludes the duplicate B success and labels the dataset synthetic. Its decision is a next investigation, not a claim of launch success.

**Adverse case**

Add success Z with no matching starter and flag it for reconciliation while excluding it from cohort conversion. An empty starter set yields unavailable. A blank identity is reported as a quality issue.

## Builder setup procedure

You are the AI tool receiving this guide. Help the user create their first reusable agent for the role named in this guide. Start from an empty setup. The user supplies their business or idea, customer and one job, or chooses the practice example in this guide.

The guide contains the role's instructions, working method, example and tests. The files named below are records you create during setup. The user can begin with this guide alone.

1. Ask one compact question for the business or idea, customer and exact job if those are missing. If the user chooses practice, use this guide's fictional fixture and label its results as practice. Save a short business brief from their answers. Create the minimum specification, sample data or test artifact needed for this role from that brief. Ask the user to resolve missing business decisions. For practice, generate the small synthetic inputs described in this guide's fixture and label them synthetic. If the role needs a working artifact to test, create the described practice artifact before testing it, preserving the intended defect. Record its actual observed behavior. The user can start without prepared input files.
2. Check what the user's current AI tool can create and save. Choose its supported custom agent, bot, project or reusable workflow mechanism. Explain the selected route in one sentence. Create a new project or choose an owner-accessible folder for the saved instructions and results. If only a saved chat/project is available, use that route and explain how the user will start it again.
3. Create the named role using the full method and operating instructions embedded in this guide. Configure only the tools and access required for the chosen job. Save the role's definition or native configuration reference and record the name or ID that the tool actually creates. Generate new role/task names as needed. The user does not need to supply a bot ID.
4. Create the business brief, agent registry, task request and empty activity record using the fields below, or their equivalents inside the tool. Write the first assignment from the user's stated job. Fill in actual input and result locations. These records are setup outputs.
5. Start the saved role on a small access check. Have it open the brief and task request, then save a setup acknowledgment in its result location. Record the real actor and available run/message reference. If the tool cannot open project files, include the brief and request in its saved instructions or assignment and explain the manual save action.
6. Run the first assignment using the saved role and its method below. Have it save what it made, the expected and observed check results, and its own activity. Show the user the artifact and ask them to review it. The user is the reviewer for a first-agent build. A failed check goes back to this same role for correction.
7. Open the saved result again and start the same saved role on a second small assignment. Confirm it retained its instructions. Record exactly how the user can start it again, where the work is saved and what is unfinished.
8. Save the repeat/resume instructions in RUN-TEAM.md or an equivalent named project note. For a single agent this is simply its reuse note. Finish by showing the saved role, first result, checks, review and repeat action.

For a two-role exercise, repeat setup for the second selected role, then pass the saved assignment and result between the two using the same task ID. The user can transfer the assignment manually when the tool cannot dispatch another role. Record the actual route.

If setup needs an action only the user can perform, supply the complete values and exact action, then continue after they act. Save any unresolved access or setup dependency as incomplete.

## Installed instruction bundle

The builder must install the following content in the actual role definition, or use a verified preload mechanism that gives the role all of it.

- Identity and purpose from this guide's named role and method.
- The entire role method, output contract, checks and failure rules below.
- Relevant business brief, the owner-stated task, facts versus hypotheses and source locations.
- This guide's operating records, lifecycle, attribution, access, review and retry rules.
- Actual permitted tools, input locations, output locations and allowed external actions.
- How this role receives work, returns a result, requests missing input and resumes an interrupted task.

Fill in the new project's actual locations before saving the instructions, and record a new role ID only when the tool supplies one. Do not install unresolved placeholders. Verify what the role actually loaded with its setup acknowledgment. A separate method file can be used when the platform demonstrably loads it. Keep the installed definition and method reference in one registry so future edits can be reloaded together.

## Operating records and ownership

Create the following records inside the new project using these embedded fields. If the tool stores tasks and notes directly, use those equivalents. These are outputs the AI creates during this build.

- BUSINESS-BRIEF.md holds business, customer, goal, evidence, assumptions, constraints and exact requested task.
- AGENT-REGISTRY.md maps role to installed name/ID, definition location, method version, tools, input/output access, invocation, reviewer and setup-check evidence.
- Requests and results use separate saved files or native issue/attachment records linked by task ID.
- Task fields are task_id, title, requested_by, assigned_agent, current_owner, status, route, input_links, acceptance_checks, result_link, next_action and updated_at with timezone.
- Result fields are task_id, actual_actor, artifact_link, summary, evidence_links, checks_expected_and_observed, limitations, next_owner and next_action.
- Activity fields are task_id, timestamp_with_timezone, actual_actor, actual_run_or_message_reference, action, artifact_link and owner_after.
- RUN-TEAM.md records where the definition and records live, how to open the saved result, the exact launch/reload/repeat action, current task state, recovery steps and known manual actions.

Use existing native states and map their meaning. For new records use ready, working, needs_input, submitted, reviewed and blocked. Assignment starts ready. The recipient claims work and sets working. It saves the result before setting submitted and returning ownership to the reviewer. The reviewer checks the artifact before reviewed. A correction returns to ready for the same recipient. Missing facts become needs_input with a named next owner. Tool or permission failure becomes blocked with the error and recovery action.

Each actor records its own activity. Record an unavailable run ID as unavailable and retain actual message/task evidence. Never fabricate an agent's launch, result or review. A single-session rehearsal identifies the actual session actor. An assisted transfer identifies the user who transferred it. Native handoff requires actual configured-role dispatch and return evidence.

Run the guide serially. Check current ownership before starting. Use the native claim/checkout where available. For files, serialize writers and update task records atomically under a lock or equivalent protection. Preserve prior activity and artifacts. On conflict, reread state before claiming again. On resume, inspect active runs and existing outputs before retrying. Reuse the same task ID for retries and corrections, and choose a fresh ID for a new assignment. Check whether an external action already occurred before repeating it.

A first-agent or two-role build uses the saved task, result and activity records above. The user reviews these saved records directly. Build a dashboard only when the user specifically requests that additional work.

## Access and evidence

Use only observed tool capabilities and approved access. Keep secrets out of instructions and records. Use fictional or approved test data for practice. Record the source, observation date and relevant limitation for factual claims. Mark hypotheses and unavailable sources.

Prepare previews and drafts within the requested scope. Obtain owner approval for public deployment, publication, outreach, spending, production changes or live tracking when those actions have not already been authorized. Record the concrete destination, action and recovery owner. Save partial work if approval or access blocks execution.

## Exit and reuse checks

Report each check separately as pass, fail, blocked or untested, with its observed evidence.

1. The configured role and complete instructions are saved and can be reopened.
2. The actual recipient read its inputs and wrote its own setup acknowledgment.
3. One requested task produced an openable artifact and passed its role-specific content checks.
4. The reviewer recorded the actual review outcome. Handoff identity and return evidence are present for any claimed native team run.
5. A repeat invocation loaded the saved role and completed a second bounded assignment, or its exact blocker is recorded.
6. RUN-TEAM instructions contain the actual invocation, result location, current owner and next action.

Keep installation, artifact quality, native handoff and repeatability results separate. A useful draft can be shown while installation or dispatch is still blocked. End with what works, what remains manual and the exact repeat/resume action.
