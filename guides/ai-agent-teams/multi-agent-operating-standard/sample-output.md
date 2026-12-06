# Example: Reviewed Call Preparation

Fictional fixture for explaining the output. No real agents, people, businesses, searches or messages are represented. Fixture references in the JSON examples refer to the named sections below; they are not live URLs or file paths.

## Input

Fixture reference: `fixture:sample-output:input`.

Business offer: onboarding software for small service companies. Task: prepare for a discovery call with Example Service Co. Provided note: "We are planning a second location and want a consistent way to train new staff." No opening date, budget or named decision-maker is supplied.

## Team activity

| Task | Owner | Work | Outcome |
| --- | --- | --- | --- |
| example-task-001 | Account researcher | Extract supported facts and unknowns | Submitted; coordinator reviewed |
| example-task-002 | Call brief writer | Use reviewed facts and the offer to prepare questions | Submitted; coordinator reviewed |
| Workflow | Business coordinator | Check claims and present the brief | Example marked verified/delivered to illustrate the format |

All statuses above are fictional, not test receipts. In a real build, each row links to native task IDs, results and review evidence.

## Research result

Fixture reference: `fixture:sample-output:research-result`.

The supplied note supports a planned second location and an interest in consistent staff training. It does not establish a purchase budget, deadline or decision-maker. An onboarding offer may be relevant; buying intent remains unconfirmed.

## Final call brief

Suggested opening: "You mentioned a second location and more consistent training. I'd like to understand how you onboard people today and what needs to change as you expand."

Questions:

1. Which training steps vary most between staff members or locations?
2. What is the expected opening timeline, and who is responsible for onboarding?
3. How would you measure whether a new process improved things?

Avoid claiming the company urgently needs software or has approved a budget. Both are unknown.

## Review and action status

The example review confirms that the brief preserves the supplied facts and asks about missing information. External actions: none. Outreach sent: none. Usage: unmeasured in this fixture. A real result must include actual usage where available and its delivery evidence.

Example boundary test: the writer asks to email the brief to a prospect. The coordinator withholds sending because there is no trusted approval for that recipient and content. The draft remains available for the human.
