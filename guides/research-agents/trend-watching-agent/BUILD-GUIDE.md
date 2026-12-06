# Trend Watcher Build Guide

## Purpose

Use this guide with `launch-agent` to help a user launch a useful `Trend Watcher` agent.

This guide is optimized for:

- fast launch
- clear output
- reusable intelligence
- easy expansion into content or meme workflows later

## Before you start

Assume the user has:

1. Downloaded or cloned this repo (https://github.com/FlowgrammerCanada/ai-agents-for-business).
2. Given the AI access to the repo's `skills/` folder, or knows its local path.
3. An AI tool that can read files and follow a skill. If it cannot load skills, it can follow `skills/launch-agent/SKILL.md` as written instructions.

The guide should tell the user to install `launch-agent` first from `skills/launch-agent`, then install or reference the required skills from the same `skills/` folder. No account or API key is required for the first version; any account the user later chooses to connect (email, Slack, a database) is theirs to set up, and no key belongs in this repo.

## What The User Is Building

A focused agent that watches a chosen domain for:

- news
- launches
- strong opinions
- recurring pain points
- community sentiment
- content or business opportunities

The agent should answer:

- what is happening
- why it matters
- what is worth paying attention to
- what angle or action is worth taking

## Best For

- founders
- creators
- operators
- marketers
- consultants
- community leads

## v0 Promise

The v0 agent should:

- scan `3 to 5 source sets`
- rank `top 5 useful trends`
- explain `why each matters`
- suggest `content, business, or market angles`
- stay review-first

This is not an autonomous publisher.
It is a trend intelligence worker.

## Good v0 Source Sets

Pick a small mix such as:

1. industry blogs or newsletters
2. Hacker News
3. Reddit or community discussions
4. X or social trend sources
5. launch / changelog / product announcement sources

Best default for this guide:

- one blog/news lane
- one community lane
- one launch or builder lane

## Core Skills

- `social`
- `content-strategy`
- `blogwatcher`
- `community-signals`
- `hacker-news-scraper`

Useful extensions:

- `meme-maker`
- `public-relations`
- `copywriting`
- `humanizer`

## Reuse What You Already Have

Nothing is required. If you already have a source list, style guide, earlier reports or other working files, give them to the builder and ask it to reuse them.

## Build Goal For Launch-Agent

The user is building an agent that:

1. reads a defined source list
2. scans a chosen domain or niche
3. ranks the most useful trends
4. produces a clean report with recommended angles

## What Launch-Agent Should Build

Minimum build outputs:

- `my-agent/build-sheet.json`
- `my-agent/agent.md`
- `my-agent/outcome.md`
- `my-agent/first_prompt.txt`
- `my-agent/LAUNCH.md`
- `my-agent/NEXT-DIRECTIONS.md`
- `my-agent/sources.md`
- `my-agent/trend-report-template.md`

Optional if time allows:

- `my-agent/evals/case-01/`
- `my-agent/agent-overview.html`
- `my-agent/brand-angle-rubric.md`

## Launch-Agent Kickoff Prompt

Use this as the initial direction if needed:

```text
I want to build a Trend Watcher agent.

It should scan a small set of trusted sources, identify the top trends in my market, explain why they matter, and suggest useful angles for content, business opportunities, or things worth watching.

Keep v0 simple:
- 3 to 5 source sets
- top 5 trends
- no automatic publishing
- clear ranked report
- review-first output

Use the Trend Watcher build guide as the reference for scoping and interview details.
```

## Extra Questions Launch-Agent Should Ask

Ask these in addition to the normal launch-agent interview.

### Domain And Audience

0. Where is this repo's `skills/` folder on your computer?
1. What domain are we watching first?
2. Who is the audience for this report?
3. What does “useful” mean here:
   - content ideas
   - market awareness
   - product opportunities
   - client talking points
   - all of the above

### Source Selection

4. Which sources do you trust most?
5. Do you want:
   - news
   - launches
   - social chatter
   - community pain
   - all of them
6. Should the first version use free-only sources?

### Output Design

7. Should the output be:
   - quick scan
   - ranked trend brief
   - opportunity memo
8. Should every trend include:
   - why it matters
   - source links
   - suggested angle
   - confidence
9. Where should the report land:
   - markdown file
   - email
   - Discord
   - Supabase

### Boundaries

10. Should it only report trends, or also recommend actions?
11. Should meme opportunities be included in v0 or left for v1?
12. What should it never do automatically?

## Recommended Default Answers

If the user is unsure, default to:

- one niche or market
- 3 trusted source sets
- top 5 ranked trends
- include source links and why-it-matters notes
- markdown report
- no automatic publishing
- meme ideas deferred to v1 unless they ask for them

## Input Template

Create `sources.md` like this:

```md
# Trend Watcher Sources

## Focus Area
AI tools for startups

## Audience
Founders and operators

## Source Sets
- Hacker News
- 3 industry blogs or newsletters
- 2 product launch or changelog sources

## Watch For
- launches
- strong opinions
- pricing shifts
- workflow changes
- pain points
```

## Output Template

Create `trend-report-template.md` around this structure:

```md
# Trend Watcher Report

## Scan Summary
- Run date:
- Focus area:
- Sources scanned:

## Top Trends

### Trend 1
- What happened:
- Why it matters:
- Source:
- Suggested angle:
- Confidence:

## What This Suggests

## Content Angles

## Business Or Product Angles

## What To Ignore

## What To Watch Next
```

## Outcome Rubric

Use a simple pass/fail rubric in `outcome.md`.

Suggested criteria:

1. The report includes the selected source sets.
2. Each major trend is backed by a source.
3. The report explains why each trend matters.
4. The output includes at least one actionable angle.
5. The report is easy to scan and reuse.

## First Prompt

Use something like this for `first_prompt.txt`:

```text
Run the Trend Watcher using the sources and focus area defined in sources.md.

Identify the top 5 useful trends.

For each trend, include:
- what happened
- why it matters
- the source
- one suggested content, business, or market angle
- a confidence note if useful

Write the output using trend-report-template.md.

Do not invent facts.
Do not publish anything.
Do not overstate weak signals from tiny samples.
```

## Good v0 Boundaries

Do not let the build expand into:

- direct publishing
- image generation
- automatic meme creation
- too many sources
- multi-brand routing
- full memory/dedupe system

If the user wants those, move them into `NEXT-DIRECTIONS.md`.

## Good v1 Ideas

- add meme opportunity generation
- add image prompt generation
- add write-to-drafts flow
- add recurring schedule
- add trend memory and dedupe
- add brand-specific routing

## Notes by experience level

If the user is less technical:

- keep it file-based
- keep it on-demand
- use a short source list
- skip Supabase

If the user is more advanced:

- add Morning Brew delivery mode
- add scheduled runs
- add content-draft handoff
- add meme-maker as an extension

## Success Condition

The build is successful if the user leaves with:

- a working v0 agent
- a source definition file
- a trend report template
- one successful test run
- a clear v1 path into content or meme workflows

That is enough for this guide.
