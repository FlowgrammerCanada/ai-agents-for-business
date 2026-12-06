# Role Skill Pack: CRM and Follow-Up

Use with the existing role method, not instead of it.

Turn a conversation into a commitment ledger before proposing any field changes. Then use the follow-up skill to draft or hold. Do not change the live CRM.

| Skill | When to use it | Project skill file |
| --- | --- | --- |
| Conversation to Decision Ledger | Use to turn meeting notes or an email thread into verifiable commitments. | `skills/commitment-ledger/SKILL.md` |
| CRM Change and Follow-Up | Use when proposing a change or drafting the next reply. | `skills/crm-change-proposal/SKILL.md` |

For a fresh project or bot, copy this Markdown to the user-approved working location as `ROLE-SKILL-PACK.md`, or embed it in the saved role. Keep worked examples and approval fixtures outside the role. Confirm the role can open the saved instructions and the current assignment before drafting. If no file access is available, paste this file into the saved role with the role method and use only the current assignment as the run message. Never claim an install or a run succeeded without confirming it.

Record the skills actually used and one concrete decision they changed in `RUN-TEAM.md` or the existing run record, not in a downstream handoff JSON. If no skill is appropriate for the current stage, say why. The original role contract, human review, and only-approved-data rules always take precedence.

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

---

---
name: crm-change-proposal
description: Use when proposing a change or drafting the next reply.
---

> This file is for your AI, you don't need to read it.

# CRM Change and Follow-Up

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Resolve account and contact by authorized identifier first; make duplicates a hold. Map the latest fact to documented stage criteria, not a guessed default pipeline.
2. Show a field-level diff: old value, proposed value, evidence, decision owner. Do not move stage, set amount, or set a close date unless the current facts justify it.
3. Draft one reply that acknowledges the confirmed commitment and gives the one next step, or return hold with the exact resolving event. If a stop request is the latest verified fact, suppress the draft and propose the owner-managed update.

## Check before saving

- Field diff and draft agree on next owner and time; unknowns remain empty.
- Never create tasks, merge contacts, issue invites or write to CRM during the practice.

## Method reference

Adapted from [Corey Haines’s revops skill](https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/revops) (MIT). Use the method with the evidence assigned to the current request.
