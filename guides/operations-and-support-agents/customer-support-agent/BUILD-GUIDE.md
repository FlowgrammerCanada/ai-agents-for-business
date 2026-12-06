> This file is for your AI, you don't need to read it.

# Build procedure | Customer Success and Support

The owner wants: Draft a supported customer reply or route the issue. Use your chosen tool. Follow its platform instructions or give that same tool the saved role directly. Start with files unless the person chooses another save location. Start by opening and following the [Launch Agent skill](skills/launch-agent/SKILL.md), its [role interview](skills/launch-agent/references/interview.md), and the [launch companion](LAUNCH-AGENT-COMPANION.md). Launch Agent runs the setup. Use the [role method](skills/customer-success-support/SKILL.md) and [skill pack](ROLE-SKILL-PACK.md) for decisions and the role’s output requirements. Do not install anything just to complete the exercise.

## Before the first draft

1. Run the Launch Agent interview before drafting or setting up the role. Use its own questions, one unresolved decision at a time, and reuse approved answers. For practice, start with the fictional evidence and confirm missing decisions. Never use the worked answers as inputs.
2. State the proposed scope in plain words. Wait for approval, then save the approved limits with the full role method and skill pack in `SAVED-ROLE.md`. Ask about credentials only in the sense of asking whether an authorized connection already exists. Never ask for a key in chat. See [storage setup](storage/SETUP.md) only if a different save location is requested.
3. Make a filled [assignment](templates/ASSIGNMENT.md). Include the source references, one job, review rules and what a good result looks like. If using an earlier role’s handoff, include only the version and excerpt they are allowed to use. Do not carry approval into a new assignment.
4. Check the role can open the saved instructions and the one allowed input. If the tool can’t really save a file, return full copy-ready text and an exact filename. Do not claim a save or reopen you didn’t observe.

## Draft, review and reopen

1. Run the first assignment. Give the owner the full result and its evidence references. In a short note outside the handoff, name one skill that changed an actual decision. Keep unsupported claims or actions on hold and identify the missing proof. Use the role’s required output structure where the tool supports it.
2. Ask the owner to review the actual draft. Record their decision and the version. If they request a correction, keep the original and save a new draft with its own review. Do not carry over permission to send, publish or write to a live system.
3. Give the owner the next assignment and the exact [start line](START-HERE.md) for a fresh conversation. Reopen from the saved role instructions, not from the first answer. If the AI cannot open a fresh chat, the person opens it and confirms the result. The next result must use its own assigned material. Return both results and the steps to repeat.
4. Keep a short record of the setup that worked in the [agent registry](templates/AGENT-REGISTRY.md). Write down what you should check next, if anything. The optional `check_result.py` checks supplied JSON records; it does not perform the owner’s review. Run it only if needed and Python is already available. The guide can be done by reading the results instead.

## Practice materials

The AI may read [fictional inputs](practice/inputs.json) and the specifically assigned fictional upstream excerpts named there. Use the first task before the second and keep their evidence separate. Only if the tool cannot read the full guide, use [QUICK-START-FOR-AI.txt](QUICK-START-FOR-AI.txt). You can compare the worked answers separately after review; do not open them as AI context.

## Finish

Follow [Launch Agent’s wrap-up](skills/launch-agent/references/wrap-up.md). Use the [working-files guide](skills/launch-agent/references/working-files.md) to refresh the saved status, exact reopen steps and next-version plan.

The user can open the role instructions, first draft and second draft, and point to what they will do in their next fresh chat. No live update or release approval is assumed.
