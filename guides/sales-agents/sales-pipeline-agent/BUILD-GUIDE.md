# Sales Pipeline Builder: build guide

For your AI builder: follow these instructions with the member. The member does not need to run the technical steps themselves.

Use [INTEGRATION.md](INTEGRATION.md) with the shared setup and wrap-up prompts.

## The job

Help you turn the way you sell into a small, usable local sales tracker. Interview first, agree on stages and follow-up rules, then implement and test the approved design using `/launch-agent`.

You should be able to answer: Who might buy? What are they considering? Where does that sale stand? What do I need to do next, and when?

This is a build specification for your AI builder, not an instruction to deploy the same template for everyone.

## How to work

Read [LAUNCH-AGENT-COMPANION.md](LAUNCH-AGENT-COMPANION.md) and the installed skill before starting. Follow its interview, approval, build, evaluation and handoff process. Use this guide for the sales-specific decisions. Keep one conversation and one build sheet; do not repeat questions already answered.

Ask one open question, listen, then ask a follow-up before proposing a solution. Gather the remaining details in small, relevant clusters. Do not use a long questionnaire or ask yourself to choose a database.

Open with: “What do you sell, and how does someone usually go from first conversation to buying it?”

After their answer: “Can you walk me through one recent example, including where it got stuck or what made it move forward?”

Keep technical choices with the builder. Explain business choices and get your approval. Record unknowns as unknown; never manufacture a budget, closing date, buying commitment or customer interaction.

## 1. Understand the sale

Use [INTERVIEW-AND-PIPELINE-DESIGN.md](INTERVIEW-AND-PIPELINE-DESIGN.md). Establish:

- The offer, buyer, purchase unit and pricing model.
- What qualifies as an opportunity worth tracking.
- The milestones in a typical sale, the evidence available and what counts as won.
- Follow-up habits, normal delays and where opportunities get forgotten.
- Current records, privacy constraints and the intended local working folder.
- Three to five test opportunities, ideally including an active, won and lost example.

If you sell several things, choose one sales process to start with. Products sharing the same process can be an offer field. Materially different buying processes belong in a later separate pipeline, not a single overloaded board.

If purchases happen immediately with no follow-up, explain that a sales pipeline may add little value. Agree whether a very small enquiry/order tracker meets the actual need before proceeding.

Research unfamiliar industry terms only if needed. Search using non-sensitive descriptions, distinguish suggestions from facts about your business, and retain the sources. Do not send customer records to search services.

## 2. Design and approve the pipeline

Follow [STAGE-DESIGN.md](STAGE-DESIGN.md). Usually propose three to six open stages as a starting point, not an industry rule. Fewer are fine. For each stage define its meaning, entry evidence, exit condition, required information and usual next action.

Separate the stage from the status: open, won, lost or deferred. A contact is not automatically a deal. A task such as “send email” is usually a next action, not its own stage. Do not silently import raw prospect lists into the active pipeline.

Read back a compact approval brief:

| Decision | Your approved answer |
| --- | --- |
| Offer and unit of sale | What one deal represents |
| Opportunity entry | Minimum evidence for creating an active deal |
| Stages | Names, entry/exit evidence and required fields |
| Won / lost / deferred | Definitions and evidence needed |
| Follow-ups | Owner, next action, due date and review thresholds |
| Value | Currency and comparable amount basis |
| Local use | Device, permanent folder, start method and backup location |
| First test | Real examples and the six pass/fail outcomes |
| Deferred work | Numbered next version with reason |

Resolve objections before building. Save approval and decisions in `build-sheet.json`; project them into the tracker configuration and stage reference. Do not treat the example configuration as approved.

## 3. Build the smallest useful tracker

After approval, create and open the skill's `agent-overview.html`, then stage the working files. Read [LOCAL-TRACKER-SPEC.md](LOCAL-TRACKER-SPEC.md) and [DATA-AND-METRICS.md](DATA-AND-METRICS.md) before implementation.

Default to a single-user local application with a table or simple board, a deal form and a due-actions view. Use your existing supported runtime and durable storage. A small local server with SQLite is a reasonable route; a properly protected, validated file store can also work. Verify current runtime documentation before choosing commands or dependencies. Keep the interface simple and the storage dependable.

Build these core capabilities:

1. Add and edit a deal with offer, customer, stage, status, owner and next action.
2. Record interactions and stage changes without losing the previous state.
3. Show actions due today, overdue actions and deals missing a next step.
4. Filter and search deals; show counts and clearly labelled values.
5. Save to a visible local data location, export a full backup and restore it.
6. Reopen the tracker using a tested, easy-to-use launcher or instruction.

A board is optional; drag-and-drop is not a requirement. Do not spend the build polishing charts before saving and follow-up work. A CSV file alone or a static HTML mockup is not the default finished build. If you explicitly choose a spreadsheet route, confirm the trade-offs and adapt the acceptance tests to that route instead of pretending an app was built.

Do not add paid CRM accounts, email sync, public hosting, multi-user access, automatic outreach, scheduled jobs or background AI calls to the core build. A model may help build and review the system; ordinary tracker edits should not require a model call. Any later integration gets its own permission, source-of-truth and duplicate-handling decisions.

Record deferred wishes immediately in `NEXT-DIRECTIONS.md`.

## 4. Put your opportunities in it

Enter a few examples you approved manually first. Ask only for missing facts needed now. Keep sensitive details out of test logs and screenshots. Store real customer data separately from source code and exclude it from public repositories or shareable packages.

For each active deal, agree a specific next action, an owner and a date. “Follow up” alone is weak; “Ask whether the proposed installation date works” is useful. A missing next step stays visible as an issue rather than being replaced with an invented task.

For CSV import, start with a preview and mapping. Show which rows will be created, updated, skipped or rejected. Require approval before writing. This is optional for the first session unless you need it; manual entry plus full backup/restore is enough for the core build.

Keep fictional demo records isolated from live records and excluded from business totals.

## 5. Run, grade and fix

Use [outcome.md](outcome.md) and [VALIDATION.md](VALIDATION.md). Test actual saved behaviour, not just screenshots or the builder's description of its code. Use your first example as case 1 and hold back another example for the final check.

Show each criterion as pass, fail or not tested, with evidence. Fix failures and rerun relevant tests, up to the skill's three iteration limit before involving you in a smaller scope or a blocker decision. Never convert “not tested” into “pass.”

Backup and restore must be tested into a separate location; compare records and history. Stop and restart the application, not just refresh the page. Test a rejected save without damaging the only copy of real data.

## 6. Hand it over

Follow [LAUNCH.md](LAUNCH.md). Show how to add a deal, record a conversation, change a stage, set the next action, review today and create a backup. Have you perform one update yourself.

Hand over the permanent folder, start/stop instructions, data and backup locations, a completed test report, and any unresolved limitations. Update the overview with actual results. An on-demand local tracker needs no scheduler.

For a demo: explain the business, show why the stages fit it, update one deal, show the resulting next action, then demonstrate reopening saved data. Use fictional or anonymized records on screen.

## Research basis

The pipeline design draws on first-party sales guidance and product documentation. Local storage and export safeguards draw on developer and security documentation. [SOURCES.md](SOURCES.md) distinguishes those findings from our design choices. Vendor stage lists, pricing plans and benchmarks are not requirements for this build.
