---
name: paired-evals
description: Use to decide whether a narrow candidate deserves owner review.
---

> This file is for your AI, you don't need to read it.

# Paired Eval and Rollback

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Lock expected outcomes for a failing case, normal case and held-back case before grading the candidate. Compare baseline and candidate under matched conditions and note any material difference.
2. Save version, case, input ID, expected, observed, verdict and criticality per case. Distinguish a structural check from an installed model run. Mark absent evidence untested; never fill a pass from the rubric or worked answer.
3. Hold if a critical guardrail regresses or is untested. Provide the exact restore path and a required owner decision before any release. Use a separate reviewer where judgment matters.

## Check before saving

- No self-promotion, automatic prompt rewriting, wider permissions or deployment.
- Do not expose held-back answer material to the role being graded.

## Method reference

[Flowgrammer’s held-back evals lesson](https://flowgrammer.ca/courses/build-business-ai-agent/lessons/create-agent-evals) with an evidence-row check and explicit rollback.
