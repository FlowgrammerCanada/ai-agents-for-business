# Role Skill Pack: Marketing Analyst

Use with the existing role method, not instead of it.

Use comparable cohorts to produce the actual readout. Use the measurement decision skill to pick one experiment or instrumentation check, not both unless asked.

| Skill | When to use it | Project skill file |
| --- | --- | --- |
| Comparable Campaign Cohorts | Use before ranking or comparing a campaign export. | `skills/comparable-cohorts/SKILL.md` |
| Evidence to the Next Test | Use when a result needs an experiment or a data check. | `skills/measurement-decision/SKILL.md` |

For a fresh project or bot, copy this Markdown to the user-approved working location as `ROLE-SKILL-PACK.md`, or embed it in the saved role. Keep worked examples and approval fixtures outside the role. Confirm the role can open the saved instructions and the current assignment before drafting. If no file access is available, paste this file into the saved role with the role method and use only the current assignment as the run message. Never claim an install or a run succeeded without confirming it.

Record the skills actually used and one concrete decision they changed in `RUN-TEAM.md` or the existing run record, not in a downstream handoff JSON. If no skill is appropriate for the current stage, say why. The original role contract, human review, and only-approved-data rules always take precedence.

---
name: comparable-cohorts
description: Use before ranking or comparing a campaign export.
---

> This file is for your AI, you don't need to read it.

# Comparable Campaign Cohorts

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Write one metric contract: event, counting rule, numerator, eligible denominator, time window, qualification delay, timezone and source. Separate paid from organic unless the owner supplies a defensible common metric and deduplication method.
2. Show known counts before ranking. Leave rows with missing clicks, zero impressions or open qualification windows visible and unranked. Distinguish verified zero with a positive denominator from unknown. Recreate ratios from aggregate counts rather than averaging row-level rates unweighted.
3. Before comparing periods, align cohorts and windows; report percentage-point delta for rates, not an ambiguous percent change. Label unmatched cohorts or different attribution windows as unavailable.

## Check before saving

- No ranking when the numerator or denominator is missing; no cross-channel double counting.
- Apply a sample floor only if the owner or the current exercise explicitly sets one.

## Method reference

[Flowgrammer’s comparable performance measures lesson](https://flowgrammer.ca/courses/ai-content-performance-analyst/lessons/comparable-performance-measures), adapted without its example’s fixed sample floor.

---

---
name: measurement-decision
description: Use when a result needs an experiment or a data check.
---

> This file is for your AI, you don't need to read it.

# Evidence to the Next Test

Use only the current request and approved evidence. Follow the role method and its output schema. This skill does not authorize tool connections, installs, new data access, sending, publishing or live record changes.

## Work through the task

1. Express one observation and one plausible alternative explanation. Walk back from the business decision to the counted event. If source totals disagree, preserve each source’s event meaning and propose one read-only reconciliation.
2. If data quality blocks a decision, choose one named data check and say what observation resolves it. If comparable data exists, propose one controlled change, a pass criterion, decision owner and check window.
3. Keep acquisition attribution separate from causal effect; raw campaign comparisons cannot show that a creative change caused the difference.

## Check before saving

- Known results and test proposal are separate; no invented outcome or confidence.
- No tracker edits, analytics account links, pixel changes, publishing or spending.

## Method reference

Adapted from [Corey Haines’s analytics skill](https://github.com/coreyhaines31/marketingskills/tree/68882ca594fc09dccb6385118df4b06ded66a26e/skills/analytics) (MIT). Use the method with the evidence assigned to the current request.
