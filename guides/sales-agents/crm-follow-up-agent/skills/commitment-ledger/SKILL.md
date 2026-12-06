---
name: commitment-ledger
description: Use to turn meeting notes or an email thread into verifiable commitments.
---

> This file is for your AI, you don't need to read it.

# Conversation to Decision Ledger

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Make chronological entries tagged decision, proposed action, accepted commitment or open question. Quote a short permitted anchor or use source ID and timestamp; conversational enthusiasm is not acceptance.
2. For a commitment, capture actor and date only if explicit. Normalize a confirmed date with timezone, but keep ambiguous wording and leave the date field empty. Distinguish a promise to check from a promise to deliver.
3. Compare prior and latest evidence; note superseded statements and stop requests. Return the one commitment that changes the next step.

## Check before saving

- No user, owner or promise invented from meeting context.
- No full transcript in the handoff; include only approved facts.

## Method reference

[Flowgrammer’s decision-ledger lesson](https://flowgrammer.ca/courses/meeting-preparation-follow-up-agent/lessons/capture-decisions-commitments), adapted to the role’s timeline and action fields.
