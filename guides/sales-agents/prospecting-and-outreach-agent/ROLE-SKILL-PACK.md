# Role Skill Pack: Prospecting and Sales

Use with the existing role method, not instead of it.

Use account qualification first. Open the outreach skill only for a candidate with enough relevant evidence and no hold. Practice stays inside the fictional accounts.

| Skill | When to use it | Project skill file |
| --- | --- | --- |
| Account Fit and Trigger | Use to separate durable ICP fit from a timely buying signal. | `skills/account-qualification/SKILL.md` |
| Evidence-Led Outreach Draft | Use to draft one specific, review-only message for a qualified account. | `skills/evidence-led-outreach/SKILL.md` |

For a fresh project or bot, copy this Markdown to the user-approved working location as `ROLE-SKILL-PACK.md`, or embed it in the saved role. Keep worked examples and approval fixtures outside the role. Confirm the role can open the saved instructions and the current assignment before drafting. If no file access is available, paste this file into the saved role with the role method and use only the current assignment as the run message. Never claim an install or a run succeeded without confirming it.

Record the skills actually used and one concrete decision they changed in `RUN-TEAM.md` or the existing run record, not in a downstream handoff JSON. If no skill is appropriate for the current stage, say why. The original role contract, human review, and only-approved-data rules always take precedence.

---
name: account-qualification
description: Use to separate durable ICP fit from a timely buying signal.
---

> This file is for your AI, you don't need to read it.

# Account Fit and Trigger

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Write the must-fit and disqualifying criteria before examining candidates. Evaluate fit and timing independently, with one evidence pointer each. No source is not a negative fit; mark it unknown.
2. Read the current assigned inputs. For each account, capture the business fact, observable signal, date/source locator, why it matters for the offer, and counterevidence. Do not infer urgency from old news, generic growth or a guessed contact.
3. Rank as pursue, research or pass using explicit reasons. A relevant person’s role is not a deliverable address; never generate or validate a guessed address during practice.

## Check before saving

- Strong fit plus unverified signal stays research or qualified without urgency, not invented personalization.
- Respect partner opt-outs, holds and exclusions; no scraping, enrichment or writeback required.

## Method reference

Adapted from [Corey Haines’s prospecting skill](https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/prospecting) (MIT). Use the method with the evidence assigned to the current request.

---

---
name: evidence-led-outreach
description: Use to draft one specific, review-only message for a qualified account.
---

> This file is for your AI, you don't need to read it.

# Evidence-Led Outreach Draft

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Write one verifiable opener that connects the recipient’s role or account signal to the likely business issue. If the connection cannot be supported, leave a research task rather than using a generic compliment.
2. State the offer and relevant deliverable without claiming the prospect has a problem or quoting unsupported outcomes. Use one proportionate CTA: a reply, permission to share something, or a short conversation if appropriate.
3. Run the substitution test: if another company name can fit unchanged, rewrite the first two sentences or hold. Record the evidence, draft recipient, channel and permission status separately.

## Check before saving

- Draft only. Do not send, schedule, build a sequence or invent contact details.
- If declined or wrong owner, record that status instead of drafting around it.

## Method reference

Adapted from [Corey Haines’s cold-email skill](https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/cold-email) (MIT). Use the method with the evidence assigned to the current request.
