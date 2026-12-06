# Content Performance Analyst Build Guide

## Purpose

Use this guide with `launch-agent` to help a user launch a useful `Content Performance Analyst` agent.

This guide is optimized for:

- high leverage
- clear recommendations
- realistic v0 scope
- direct usefulness for people already posting content

## Before you start

Assume the user has:

1. Downloaded or cloned this repo (https://github.com/FlowgrammerCanada/ai-agents-for-business).
2. Given the AI access to the repo's `skills/` folder, or knows its local path.
3. An AI tool that can read files and follow a skill. If it cannot load skills, it can follow `skills/launch-agent/SKILL.md` as written instructions.

The guide should tell the user to install `launch-agent` first from `skills/launch-agent`, then install or reference the required skills from the same `skills/` folder. No account or API key is required for the first version; any account the user later chooses to connect (email, Slack, a database) is theirs to set up, and no key belongs in this repo.

## What The User Is Building

A focused agent that reviews a batch of content and answers:

- what content is working
- what is not working
- what hooks, themes, and formats are winning
- what should be dropped
- what should be repeated or tested next

The agent should help turn posting into a learning system instead of guesswork.

## Best For

- creators
- founders who post
- marketers
- agencies
- community accounts
- consultants building authority

## v0 Promise

The v0 agent should:

- analyze `one account`
- compare against `2 to 3 competitor or adjacent accounts` if available
- use a defined batch of posts
- produce one analysis report plus a short updated content plan

This is not a fully automated self-improving publishing engine.
It is a strong first analysis worker.

## Good v0 Inputs

Use any one of these:

1. exported post CSV
2. manually assembled batch of posts
3. social tracker data
4. competitor post examples

Best default for this guide:

- one account’s last `10 to 20 posts`
- `2 to 3` comparison accounts
- a simple goal like engagement, reach, or leads

## Core Skills

- `analytics`
- `social`
- `content-strategy`
- `customer-research`
- `competitors`
- `competitor-profiling`

Useful extensions:

- `copywriting`
- `marketing-psychology`
- `humanizer`

## Reuse What You Already Have

Nothing is required. If you already have a source list, style guide, earlier reports or other working files, give them to the builder and ask it to reuse them.

## Build Goal For Launch-Agent

The user is building an agent that:

1. reads a batch of content examples
2. scores what appears to be working
3. spots patterns in hooks, topics, formats, and angles
4. produces a next-step content recommendation plan

## What Launch-Agent Should Build

Minimum build outputs:

- `my-agent/build-sheet.json`
- `my-agent/agent.md`
- `my-agent/outcome.md`
- `my-agent/first_prompt.txt`
- `my-agent/LAUNCH.md`
- `my-agent/NEXT-DIRECTIONS.md`
- `my-agent/posts-input.csv`
- `my-agent/analysis-rubric.md`
- `my-agent/next-content-plan-template.md`

Optional if time allows:

- `my-agent/evals/case-01/`
- `my-agent/agent-overview.html`
- `my-agent/competitor-accounts.md`

## Launch-Agent Kickoff Prompt

Use this as the initial direction if needed:

```text
I want to build a Content Performance Analyst agent.

It should review a batch of posts, identify what is working and what is not, compare against a few competitor or adjacent accounts if available, and output a short content analysis plus next-step recommendations.

Keep v0 simple:
- one account first
- one batch of posts
- 2 to 3 comparison accounts if available
- no automatic publishing
- one analysis report and one updated content plan

Use the Content Performance Analyst build guide as the reference for scoping and interview details.
```

## Extra Questions Launch-Agent Should Ask

Ask these in addition to the normal launch-agent interview.

### Account And Goal

0. Where is this repo's `skills/` folder on your computer?
1. Which account are we analyzing first?
2. What platform matters most for v0?
3. What is the goal:
   - reach
   - engagement
   - clicks
   - replies
   - leads
   - authority

### Comparison Layer

4. Which competitor or adjacent accounts should be compared?
5. Do you want comparison in v0, or should it focus only on your own content first?

### Input Scope

6. How many posts should the first run analyze?
7. Do you already have a CSV or dataset, or should we create a simple manual input file?
8. What fields are available:
   - post text
   - date
   - platform
   - impressions
   - likes
   - comments
   - clicks
   - saves
   - reposts

### Output Design

9. Should the output focus on:
   - top performers
   - low performers
   - hook patterns
   - topic patterns
   - format patterns
   - all of the above
10. Do you want the agent to produce:
   - a short diagnosis
   - a next content plan
   - both

### Boundaries

11. Should it only analyze, or also suggest rewritten post ideas?
12. What should it never do automatically?

## Recommended Default Answers

If the user is unsure, default to:

- one account
- one platform
- 10 to 20 recent posts
- 2 comparison accounts if available
- engagement as the main success signal
- one short diagnosis plus next 10 content recommendations
- no automatic publishing

## Input Template

Create `posts-input.csv` like this:

```csv
date,platform,account_name,post_text,impressions,likes,comments,reposts,saves,clicks,notes
2026-06-20,x,My Brand,"Post text here",1200,45,12,3,2,10,"Strong hook"
2026-06-22,x,My Brand,"Another post here",800,14,2,1,0,2,"Flat response"
2026-06-23,x,Competitor A,"Competitor example",2500,80,18,9,4,20,"Strong engagement"
```

## Output Template

Create `next-content-plan-template.md` around this structure:

```md
# Content Performance Analysis

## Scan Summary
- Account:
- Platform:
- Posts analyzed:
- Comparison accounts:

## What Worked

## What Underperformed

## Hook Patterns

## Topic Patterns

## Format Patterns

## What To Stop

## What To Do More Of

## Next 10 Content Ideas
```

## Outcome Rubric

Use a simple pass/fail rubric in `outcome.md`.

Suggested criteria:

1. The report covers the provided input set.
2. Recommendations are based on visible patterns, not vague advice.
3. The report distinguishes winners from weak performers.
4. The output includes concrete next-step recommendations.
5. The plan is clear enough to use immediately.

## First Prompt

Use something like this for `first_prompt.txt`:

```text
Analyze the posts in posts-input.csv.

Identify:
- what worked
- what underperformed
- repeated hook, topic, and format patterns
- what to stop doing
- what to do more of
- the next 10 content ideas worth trying

If comparison accounts are included, use them as supporting context.

Write the output using next-content-plan-template.md.

Do not invent missing metrics.
Do not present weak patterns as strong conclusions.
Do not publish anything.
```

## Good v0 Boundaries

Do not let the build expand into:

- auto-posting
- real-time dashboards
- full prediction loops
- multi-platform orchestration
- “self-updating forever” logic

If the user wants those, move them into `NEXT-DIRECTIONS.md`.

## Good v1 Ideas

- recurring content review schedule
- integration with a tracker or Supabase table
- direct draft generation
- prediction scoring
- cross-platform comparison
- rewrite suggestions based on strong patterns

## Notes by experience level

If the user is less technical:

- use CSV input
- keep it file-based
- keep it on-demand
- skip dashboards

If the user is more advanced:

- connect to tracker data
- add recurring review
- add competitor comparison
- add direct feed into a content planning workflow

## Success Condition

The build is successful if the user leaves with:

- a working v0 agent
- a posts input file
- a repeatable analysis rubric
- one successful analysis run
- a usable next-step content plan

That is enough for this guide.
