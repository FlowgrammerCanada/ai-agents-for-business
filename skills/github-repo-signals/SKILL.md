---
name: github-repo-signals
description: "Find relevant public GitHub repository activity and evaluate it as a business or research signal."
---

# GitHub Repo Signals

Read [USAGE.md](USAGE.md) before applying this copy or any of its supporting references.

Use this skill to build a reviewable lead sheet from public GitHub activity around one or more repositories.

The goal is not to scrape the whole internet. The goal is to find people already signaling intent through real repo behavior:

- stars
- forks
- issue creation
- PRs
- comments
- contributions
- watcher activity when available

Default mode is free-first and read-only. Do not enrich, email, or launch outreach unless the user explicitly approves the next step.

## When to Use

Use this skill when the user wants to:

- find leads from open-source repositories
- identify people interacting with competitor or category repos
- build a developer-intent prospect list
- understand which companies or users show repeated repo engagement
- map technical champions before running Apollo enrichment

Good fits:

- Flowgrammer prospecting for AI/devtool clients
- OpenClaw ecosystem lead research
- TorontoStarts technical audience mapping
- OSS ecosystem partnership discovery

## Core Rules

1. Free-first by default.
2. Enrich late, not early.
3. Score before export.
4. Keep a separate raw interactions file and a deduplicated users file.
5. Ask for approval before any paid enrichment or outbound handoff.

## Intake

Collect:

1. Repository list
   - accept full URLs or `owner/repo`
2. User limit
   - suggest 100-500 depending on repo size
3. Why we are doing this
   - outbound sales, partnership mapping, community building, research
4. ICP clues if known
   - titles, companies, geographies, product category

If the user has not specified repos, help them identify likely category or competitor repos first.

## Workflow

### Step 1: Normalize Repos

Convert user input into canonical `owner/repo` strings.

### Step 2: Pull Interaction Data

Use `gh` CLI or GitHub tools to collect as much of the following as is practical:

- stargazers
- forkers
- contributors
- issue authors
- PR authors
- issue commenters
- PR commenters
- watchers when available

Prefer structured output.

### Step 3: Build a Weighted Score

Default weights:

- issue opener: 5
- PR author: 5
- contributor: 4
- issue or PR commenter: 3
- forker: 3
- watcher: 2
- stargazer: 1

Multi-repo interaction is a major signal. Rank first by total repos touched, then by score.

### Step 4: Build Two Outputs

Create:

- `data/github-repo-signals/<slug>-users-<stamp>.csv`
- `data/github-repo-signals/<slug>-interactions-<stamp>.csv`

Users file should contain one row per person with the best available public metadata:

- username
- display name
- public email if available
- company
- location
- blog
- twitter/x handle
- followers
- total repos interacted
- total score
- confidence note

Interactions file should contain one row per user per repo with behavior flags.

### Step 5: Analyze Before Enrichment

Always brief the user before suggesting the next step.

Summarize:

- total unique users
- top multi-repo users
- company clusters if visible
- email coverage
- strongest interaction types
- whether this looks like real buying/champion intent or just broad OSS interest

### Step 6: Approval Gate

If the next step is Apollo enrichment or outreach prep, stop and ask.

Use language like:

> I have the free GitHub signal layer ready. The next step would be paid enrichment on the top-scored users or company clusters. Do you want me to proceed?

## Output Style

Keep the summary operational:

- what repos were scanned
- how many users surfaced
- who the highest-signal users are
- which companies appear repeatedly
- what action is recommended next

## Good Next Steps

Only recommend these after the free signal layer is complete:

- Apollo enrichment on top users
- company-level enrichment on clusters
- manual review of top champions
- import into a client lead sheet
- handoff into cold-email or partnership research

## Guardrails

- Do not mass-enrich every user.
- Do not pretend GitHub engagement alone means buyer intent.
- Do not send outreach from this skill.
- Do not label users as leads without evidence.
- Keep source lineage in the output.

## Trigger Phrases

- find leads from GitHub repos
- who is engaging with this repository
- repo-based lead gen
- OSS prospecting
- developer-intent leads
- scan competitor repos for prospects
