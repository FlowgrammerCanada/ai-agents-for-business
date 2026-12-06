---
name: community-signals
description: "Find relevant public community discussions and business signals for a defined audience."
---

# Community Signals

Read [USAGE.md](USAGE.md) before applying this copy or any of its supporting references.

Use this skill to find public discussions that reveal real buyer pain, dissatisfaction with competitors, migration intent, or active category research.

This is a signal-mining skill, not a direct outreach skill.

## When to Use

Use this skill when the user wants to:

- find people publicly looking for alternatives
- mine pain points from developer or startup communities
- detect migration intent away from competitor tools
- understand how a market describes its own problems
- build a scored queue of community-originated prospects before Apollo enrichment

Best fits:

- devtools
- AI tools
- B2B software with active technical communities
- founder-led markets with strong public discussion footprints

## Core Rules

1. Use free sources first.
2. Use paid Reddit scraping only after the query set is reviewed.
3. Score the signal before enriching the person.
4. Keep community insight and prospect action separate.
5. Capture exact language — this skill is as useful for messaging as it is for leads.

## Inputs

Collect:

1. what the product does
2. competitors
3. target buyer or user
4. key pain points solved
5. relevant keywords or technologies
6. desired time window
7. whether the user wants:
   - lead signals
   - message mining
   - both

Do not proceed without product context. Query quality determines result quality.

## Workflow

### Step 1: Generate Query Buckets

Create search queries across these categories:

- alternative seeking
- competitor pain
- problem-space questions
- tool comparisons
- DIY / built-it-myself
- scaling challenges
- migration intent
- pricing pain
- feature gap complaints

### Step 2: Discover Relevant Communities

Use web search to identify relevant subreddits and adjacent communities.

### Step 3: Review Before Paid Scan

Show the query set and expected scan scope before using any paid Reddit path.

If using only Hacker News, proceed directly.

### Step 4: Run the Scan

Support:

- Hacker News via free Algolia API
- Reddit via Apify when approved

### Step 5: Score the Signals

Score by:

- category intent strength
- recency
- cross-platform presence
- post/comment engagement
- specificity of the pain signal

### Step 6: Produce Two Outputs

Save:

- `data/community-signals/<slug>-signals-<stamp>.csv`
- `data/community-signals/<slug>-summary-<stamp>.md`

CSV should contain raw signal rows.
Markdown should contain:

- top themes
- strongest signal categories
- notable users or threads
- exact phrases worth reusing
- suggested next steps

## Best Next Steps

After the signal layer is done, recommended next moves are:

- Apollo enrichment on top signal owners if identifiable
- content hooks based on exact language
- competitive positioning updates
- deeper scans on a narrowed query set

## Guardrails

- Do not use weak mentions as proof of buying intent.
- Do not enrich everyone.
- Do not skip the query review step when paid scans are involved.
- Separate message-mining insights from lead recommendations.
- Always preserve source links and dates.

## Trigger Phrases

- find pain points on Reddit
- what are people complaining about
- competitor pain signals
- alternative-seeking discussions
- migration intent
- community lead signals
- what language does the market use
