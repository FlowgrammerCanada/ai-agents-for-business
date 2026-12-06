# Role Skill Pack: Finance and Operations

Use with the existing role method, not instead of it.

For a reconciliation, establish the balance control first and then route any exception. Use only exception routing for an operations queue; do not manufacture a reconciliation.

| Skill | When to use it | Project skill file |
| --- | --- | --- |
| Statement Reconciliation | Use against one supplied account and one stated closing window. | `skills/statement-reconcile/SKILL.md` |
| Exception Queue and Control Owners | Use when an unresolved variance or recurring operation needs an owner. | `skills/exception-queue/SKILL.md` |

For a fresh project or bot, copy this Markdown to the user-approved working location as `ROLE-SKILL-PACK.md`, or embed it in the saved role. Keep worked examples and approval fixtures outside the role. Confirm the role can open the saved instructions and the current assignment before drafting. If no file access is available, paste this file into the saved role with the role method and use only the current assignment as the run message. Never claim an install or a run succeeded without confirming it.

Record the skills actually used and one concrete decision they changed in `RUN-TEAM.md` or the existing run record, not in a downstream handoff JSON. If no skill is appropriate for the current stage, say why. The original role contract, human review, and only-approved-data rules always take precedence.

---
name: statement-reconcile
description: Use against one supplied account and one stated closing window.
---

> This file is for your AI, you don't need to read it.

# Statement Reconciliation

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Build a control header with source, date range, account scope, currency, reported opening/closing and whether all are known. Preserve the statement’s sign convention and currency.
2. Match stable transaction references first. Keep duplicate candidates visible and separate from posted movement. For fuzzy matches require independent support such as booking date, payee or bank reference; absent that, leave unmatched.
3. Calculate opening plus unique signed posted rows, then reported minus computed. Report each reconciling item and classify timing, duplicate suspicion, missing record, wrong scope or unexplained variance. Do not net currencies.

## Check before saving

- One traceable source row for each counted item; pending movement not counted.
- If a control is missing mark the statement unverified, not balanced. Keep approvals and money movement out of scope.

## Method reference

Method references: [Anthropic Finance financial-statements](https://github.com/anthropics/knowledge-work-plugins/blob/main/finance/skills/financial-statements/SKILL.md) and [Actual Budget’s import guidance](https://actualbudget.org/docs/transactions/importing/) as reference methods, not copied implementations.

---

---
name: exception-queue
description: Use when an unresolved variance or recurring operation needs an owner.
---

> This file is for your AI, you don't need to read it.

# Exception Queue and Control Owners

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. State the exact thing that failed to tie or complete and the business effect. Record both what the source says and what remains inferred.
2. Make a compact queue with evidence pointer, blocker, dependency, next action and decision owner. Use an empty due date when none was agreed.
3. Define the observable closure evidence, such as one statement line confirming a timing difference, then order work by dependency and avoid duplicate actions.

## Check before saving

- An operations-only mode leaves balances empty.
- Draft recommendations only: no payments, bookkeeping entries, account access or tax advice.

## Method reference

[Anthropic Finance workflow](https://github.com/anthropics/knowledge-work-plugins/tree/main/finance), narrowed to evidence and internal decision owners.
