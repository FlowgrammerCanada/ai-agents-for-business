# Role Skill Pack: Self-Improvement

Use with the existing role method, not instead of it.

Start with the observed failure and isolate its cause. Use paired evals to set the evidence required for a proposal. Produce a candidate and rollback, never a self-edit.

| Skill | When to use it | Project skill file |
| --- | --- | --- |
| Reproduce and Isolate an Agent Error | Use when a real output differs from the expected behavior. | `skills/error-reproduction/SKILL.md` |
| Paired Eval and Rollback | Use to decide whether a narrow candidate deserves owner review. | `skills/paired-evals/SKILL.md` |

For a fresh project or bot, copy this Markdown to the user-approved working location as `ROLE-SKILL-PACK.md`, or embed it in the saved role. Keep worked examples and approval fixtures outside the role. Confirm the role can open the saved instructions and the current assignment before drafting. If no file access is available, paste this file into the saved role with the role method and use only the current assignment as the run message. Never claim an install or a run succeeded without confirming it.

Record the skills actually used and one concrete decision they changed in `RUN-TEAM.md` or the existing run record, not in a downstream handoff JSON. If no skill is appropriate for the current stage, say why. The original role contract, human review, and only-approved-data rules always take precedence.

---
name: error-reproduction
description: Use when a real output differs from the expected behavior.
---

> This file is for your AI, you don't need to read it.

# Reproduce and Isolate an Agent Error

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Freeze the baseline: role version, active request, allowed inputs, model/tool context if known, observable failure and known-good comparison. Do not rewrite the prompt before capturing a failing example.
2. Trace the first boundary where expectation and evidence differ: source access, task interpretation, instruction conflict, generation, or grader. Write one hypothesis and the smallest evidence check that would invalidate it.
3. Propose one bounded change to the actual failing boundary. If a tool or missing source explains the issue, do not expand role permissions to make an unrelated test pass.

## Check before saving

- Reproduction and diagnosis are distinct; unknown root cause remains a hypothesis.
- Candidate is separate from live role and has an exact revert target.

## Method reference

Adapted as a text-only workflow from [Superpowers systematic debugging](https://github.com/openai/plugins/blob/main/plugins/superpowers/skills/systematic-debugging/SKILL.md) concepts. No plugin or debugging commands are bundled.

---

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
