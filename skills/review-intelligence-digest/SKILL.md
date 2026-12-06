---
name: review-intelligence-digest
description: "Summarize public review patterns with source references for a defined business question."
---

# Review Intelligence Digest

Read [USAGE.md](USAGE.md) before applying this copy or any of its supporting references.

Use this skill to turn reviews from your product and competitor products into a reusable intelligence digest.

This skill is for insight extraction, not vanity reporting.

## When to Use

Use this skill when the user wants to:

- improve website copy using real customer language
- mine proof points from G2, Capterra, or Trustpilot reviews
- identify objections and friction themes
- understand what competitors' customers complain about
- build stronger sales-enablement or offer messaging

## Core Rules

1. Extract exact language whenever possible.
2. Separate proof points from opinions.
3. Distinguish your product reviews from competitor reviews.
4. Highlight repeated themes, not one-off anecdotes.
5. Turn review text into actionable messaging assets.

## Inputs

Collect:

1. product name
2. review URLs for the product
3. competitor names and review URLs
4. time range
5. primary objective:
   - proof-point mining
   - objection mapping
   - competitor displacement
   - feature-gap analysis
   - full digest

## Workflow

### Step 1: Gather Reviews

Collect reviews from supported sources such as:

- G2
- Capterra
- Trustpilot

Use source URLs and preserve platform labels.

### Step 2: Segment the Review Set

Split into:

- your product reviews
- competitor reviews
- positive reviews
- mixed/negative reviews

### Step 3: Analyze Through Lenses

Always extract through these lenses:

- proof points
- customer pain language
- objections and friction
- competitive displacement signals
- buyer language and category framing

### Step 4: Produce a Digest

Save outputs under:

- `data/review-intel/<slug>-review-digest-<stamp>.md`
- `data/review-intel/<slug>-review-notes-<stamp>.json`

The markdown digest should include:

- proof points library
- exact customer phrases
- objection map
- competitor complaint summary
- vocabulary worth reusing
- recommended actions

### Step 5: Turn Insight Into Action

Always end with concrete uses such as:

- homepage proof points to add
- outbound hooks to test
- objection responses to add to sales material
- competitor weakness angles to exploit
- content topics suggested by the review language

## Best Next Steps

After the digest, the strongest follow-ons are:

- copy refresh
- outbound sequence updates
- sales one-pager updates
- offer positioning changes
- competitive comparison pages

## Guardrails

- Do not cherry-pick one review and overstate it.
- Do not confuse feature requests with buying blockers.
- Always show when a claim is based on repeated evidence.
- Keep review-source lineage in the digest.
- Do not frame inferred patterns as confirmed facts unless repetition supports them.

## Trigger Phrases

- what are customers saying about us
- mine our reviews
- what do competitor customers hate
- extract proof points from reviews
- objection mapping from G2
- customer language from reviews
