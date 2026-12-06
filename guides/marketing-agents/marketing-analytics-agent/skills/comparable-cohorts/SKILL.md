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
