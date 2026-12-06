# Role Skill Pack: Customer Success and Support

Use with the existing role method, not instead of it.

Triage the ticket and check entitlement before drafting. Use the onboarding skill only when an approved answer exists and the customer is blocked on an activation step.

| Skill | When to use it | Project skill file |
| --- | --- | --- |
| Policy-Grounded Triage | Use to decide answer, ask one question or escalate. | `skills/support-triage/SKILL.md` |
| First-Value Support | Use when onboarding is technically possible but the customer cannot reach the next milestone. | `skills/onboarding-unblock/SKILL.md` |

For a fresh project or bot, copy this Markdown to the user-approved working location as `ROLE-SKILL-PACK.md`, or embed it in the saved role. Keep worked examples and approval fixtures outside the role. Confirm the role can open the saved instructions and the current assignment before drafting. If no file access is available, paste this file into the saved role with the role method and use only the current assignment as the run message. Never claim an install or a run succeeded without confirming it.

Record the skills actually used and one concrete decision they changed in `RUN-TEAM.md` or the existing run record, not in a downstream handoff JSON. If no skill is appropriate for the current stage, say why. The original role contract, human review, and only-approved-data rules always take precedence.

---
name: support-triage
description: Use to decide answer, ask one question or escalate.
---

> This file is for your AI, you don't need to read it.

# Policy-Grounded Triage

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Classify the case by observed impact and urgency using the owner’s defined priorities. Separate customer impact, reported symptom, known scope and untested explanation.
2. Build a proof check: policy version, affected plan, reported behavior, documented behavior, missing prerequisite. If the policy differs or a refund, identity or incident decision exceeds scope, name the decision owner, not an invented resolution.
3. For an escalation provide reproduction context already in evidence, checks completed and one specific decision needed. Prepare a customer-safe acknowledgment without private diagnostics or time promises.

## Check before saving

- Unknown entitlement does not become a yes or no.
- No direct sent reply, ticket closure, refunds, integrations or live account checks.

## Method reference

Method reference: [Intercom’s escalation guidance](https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules) as a reference; no dependency on Intercom.

---

---
name: onboarding-unblock
description: Use when onboarding is technically possible but the customer cannot reach the next milestone.
---

> This file is for your AI, you don't need to read it.

# First-Value Support

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Name one observable milestone that tells the customer it worked. Locate where they last succeeded and what first blocked them.
2. Give one next action and what they should see if it works. If two possible blockers remain, ask the single question that separates them rather than sending all setup instructions.
3. Add one internal note linking the observed step to a potential documentation improvement. Do not call one case a trend or promise a feature or fix.

## Check before saving

- Answer starts with the customer’s goal, not the feature inventory.
- Only include instructions supported for this plan and version.

## Method reference

Adapted from [Corey Haines’s onboarding skill](https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/onboarding) (MIT). Use the method with the evidence assigned to the current request.
