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
