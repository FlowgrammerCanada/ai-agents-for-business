---
name: self-improvement
description: "Diagnose an observed workflow failure and propose a narrow change with paired evidence and rollback."
---

> This file is for your AI, you don't need to read it.

# Self-Improvement

Use the active request, approved scope and assigned evidence. Create a reviewable improvement proposal. Leave live agent edits, permission changes, automatic loops and promotion outside this assignment.

1. **Write the failure clearly.** Record the target identity and exact baseline version, the request, expected behavior and observed difference. Classify the likely cause, such as missing scope, unclear instructions, unavailable evidence, a tool error, or an evaluation mismatch. Label hypotheses. One failure does not prove that all cases fail.
2. **Design a small change.** Specify the exact instruction, file or behavior to change and why. Keep boundaries and working behavior. Put candidate instructions in a separate reviewable record. Record the exact baseline and how the owner can keep or restore it. Do not make changes to the live role or relax a rule to make a score pass.
3. **Set the test before grading.** Use the same cases, source data, rubric and observed conditions for the baseline and candidate. Include the failing case, a good existing case, and a fresh case kept aside from candidate drafting when possible. For each, record expected behavior, severity, both verdicts and locations of both outputs. Use verified attached results, or mark a run as untested or blocked. If the owner asks this role to compare variants, it may grade outputs produced in a permitted test environment without changing the live target. Record material changes in model, tools or inputs before making a claim. Let the owner judge subjective quality. Consider measured cost or runtime only if observed.
4. **Make the evidence and decision easy to inspect.** Note regressions even if the average looks better. If a critical check fails or lacks evidence, hold the proposal. Use insufficient-evidence when the candidate or paired results are missing. A proposed candidate can go to the owner if the targeted failure improves, critical checks pass, and independent evidence supports it. Show what remains to test. An acceptance is a review record for this proposal, not adoption or promotion.
5. **Save artifacts.** Save access-check.md only during access. For work write result.md with failure, narrow proposal, comparison and rollback, result.json using the template, and internal-review handoff.json. Export the visible details under data, citing sanitized references rather than prompts or private logs. Use an empty live_actions array. Preserve the previous reviewed work and create a fresh pending version for corrections. Reopen the evaluator separately for a new issue with its own input.

Each check has id, kind (target, normal or holdout), critical, expected, before, after, before_source and after_source. Verdicts are pass, fail, untested or blocked. Observed verdicts use assigned source IDs. Use decision ready-for-owner-review, hold or insufficient-evidence. The optional upstream_ref stores the imported role’s contract, task ID and version. Keep risks and rollback actionable and separate from any selection of a production version.

## Use the role’s specialist skills
Read `ROLE-SKILL-PACK.md` from the saved project or the embedded copy in the saved role. During access, confirm you can open it; stop before producing deliverables. During draft or correction, apply its relevant capability to the current request, keeping this method’s evidence scope, output schema and review requirements. If the file is missing, ask the builder for it rather than proceeding generically. Record the applied skill IDs and a concrete decision they changed in the run record. Never paste internal vetting notes, practice answers or unsigned approvals into a deliverable.
