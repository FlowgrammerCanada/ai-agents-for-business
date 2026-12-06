# Morning Brew Report Agent Build Guide

## Purpose

Use this guide with `launch-agent` to help a user launch a useful recurring `Morning Brew Report Agent`.

This guide is optimized for:

- clear daily usefulness
- recurring value
- easy report format
- modular add-ons from other agents

## Before you start

Assume the user has:

1. Downloaded or cloned this repo (https://github.com/FlowgrammerCanada/ai-agents-for-business).
2. Given the AI access to the repo's `skills/` folder, or knows its local path.
3. An AI tool that can read files and follow a skill. If it cannot load skills, it can follow `skills/launch-agent/SKILL.md` as written instructions.

The guide should tell the user to install `launch-agent` first from `skills/launch-agent`, then install or reference the required skills from the same `skills/` folder. No account or API key is required for the first version; any account the user later chooses to connect (email, Slack, a database) is theirs to set up, and no key belongs in this repo.

## What The User Is Building

A recurring morning briefing agent that scans a selected set of sources and delivers a concise report each morning.

The report should answer:

- what happened
- what matters
- what is worth watching
- what action or angle might be useful today

If the user has already built one of the other agents, the Morning Brew report can include that agent’s output as one of its sections.

Examples:

- `Competitor Monitor` section
- `Lead Research` section
- `Trend Watcher` section
- `Content Performance` section
- `Meme / topic ideas` section

## Best For

- founders
- operators
- creators
- consultants
- marketers
- anyone who wants a daily briefing workflow

## v0 Promise

The v0 agent should:

- run on a recurring morning schedule
- scan `5 to 10 sources`
- produce one daily report
- land in one destination
- optionally include one add-on section from an already-built agent

This is not a giant intelligence operating system.
It is a recurring daily briefing worker.

## Good v0 Inputs

Use:

1. a topic area or niche
2. a source list
3. a report format
4. one delivery destination
5. optionally one other built agent to summarize into the report

Best default for this guide:

- one topic area
- 5 to 10 trusted sources
- one morning run time
- markdown or email delivery
- no more than one add-on section in v0

## Core Skills

- `blogwatcher`
- `summarize`
- `copy-editing`
- `launch-agent`

Useful extensions:

- `social`
- `content-strategy`
- `analytics`
- `hacker-news-scraper`

Useful modular add-on skills depending on what the user already built:

- `competitor-profiling`
- `review-intelligence-digest`
- `community-signals`
- `github-repo-signals`
- `meme-maker`

## Reuse What You Already Have

Nothing is required. If you already have a source list, style guide, earlier reports or other working files, give them to the builder and ask it to reuse them.

## Build Goal For Launch-Agent

The user is building an agent that:

1. reads a source list
2. runs every morning
3. produces a concise daily briefing
4. optionally includes one section from another agent they already built

## What Launch-Agent Should Build

Minimum build outputs:

- `my-agent/build-sheet.json`
- `my-agent/agent.md`
- `my-agent/outcome.md`
- `my-agent/first_prompt.txt`
- `my-agent/LAUNCH.md`
- `my-agent/NEXT-DIRECTIONS.md`
- `my-agent/sources.md`
- `my-agent/report-template.md`

Optional if time allows:

- `my-agent/evals/case-01/`
- `my-agent/agent-overview.html`
- `my-agent/addon-sections.md`

## Launch-Agent Kickoff Prompt

Use this as the initial direction if needed:

```text
I want to build a Morning Brew Report Agent.

It should run every morning, scan a trusted source list, and deliver a concise report on what happened, what matters, and what is worth paying attention to today.

Keep v0 simple:
- recurring morning schedule
- 5 to 10 sources
- one report destination
- one concise report
- optionally include one section from another agent I already built

Use the Morning Brew Report build guide as the reference for scoping and interview details.
```

## Extra Questions Launch-Agent Should Ask

Ask these in addition to the normal launch-agent interview.

### Report Domain And Purpose

0. Where is this repo's `skills/` folder on your computer?
1. What topic area should the report cover?
2. Who is the report for?
3. Should the report optimize for:
   - quick scan
   - strategic awareness
   - action ideas
   - content ideas

### Source Selection

4. Which sources are trusted enough for v0?
5. Do you want:
   - blogs/newsletters
   - Hacker News
   - social sources
   - launch/changelog sources
   - all of the above
6. Should the first version be free-only?

### Delivery And Cadence

7. What time should it run every morning?
8. Where should it land:
   - markdown file
   - email
   - Discord
   - Supabase
9. How long should the report be?

### Add-On Agent Section

10. Have you already built one of the other agents?
11. If yes, which one should be included as an add-on section?
12. Should that add-on be:
   - summary only
   - top findings only
   - actionable items only

### Boundaries

13. Should the report stay pure briefing, or include recommendations?
14. What should it never do automatically?

## Recommended Default Answers

If the user is unsure, default to:

- one topic area
- 5 to 10 trusted sources
- run each morning
- concise markdown or email report
- include recommendations lightly
- no more than one add-on section in v0
- no publishing or drafting automatically

## Input Template

Create `sources.md` like this:

```md
# Morning Brew Report Sources

## Focus Area
AI tools and startups

## Audience
Founder / operator

## Source Sets
- 5 trusted blogs or newsletters
- Hacker News
- 2 launch or changelog sources

## Report Goal
- what happened
- what matters
- what to watch
- one action idea

## Optional Add-On Agent
Trend Watcher summary
```

## Output Template

Create `report-template.md` around this structure:

```md
# Morning Brew Report

## Morning Summary

## Top Stories

## Why They Matter

## What To Watch Today

## One Action Or Angle

## Optional Add-On Section

## Sources
```

## Optional Add-On Logic

If the user has already built another agent, the report may include one additional section.

Good examples:

- `Competitor Monitor`
  - biggest competitor change
  - biggest threat
  - biggest opportunity

- `Lead Research Agent`
  - number of new targets found
  - top 3 targets
  - strongest signal observed

- `Trend Watcher`
  - top trend
  - one angle worth using

- `Content Performance Analyst`
  - top content lesson
  - one thing to stop
  - one thing to repeat

- `Meme / topic ideas`
  - top 3 meme prompts or topic angles

Keep the add-on section short in v0.

## Outcome Rubric

Use a simple pass/fail rubric in `outcome.md`.

Suggested criteria:

1. The report runs on the chosen morning cadence.
2. The report covers the selected sources.
3. The summary is concise and useful.
4. The report includes at least one clear “why it matters” or action angle.
5. If an add-on section is included, it is short and relevant.

## First Prompt

Use something like this for `first_prompt.txt`:

```text
Use sources.md as the report definition.

Create a concise Morning Brew Report that includes:
- what happened
- what matters
- what to watch today
- one useful action or angle

If an add-on agent section is defined, include a short summary section for it.

Write the output using report-template.md.

Do not invent facts.
Do not overstate weak signals.
Do not publish or draft posts automatically.
```

## Good v0 Boundaries

Do not let the build expand into:

- giant multi-source intelligence systems
- auto-publishing
- multiple add-on agent sections
- heavy memory / dedupe infrastructure
- full dashboarding

If the user wants those, move them into `NEXT-DIRECTIONS.md`.

## Good v1 Ideas

- multiple add-on sections
- direct email delivery
- trend memory
- direct draft suggestions
- meme section powered by `meme-maker`
- account-specific or brand-specific variants

## Notes by experience level

If the user is less technical:

- keep it file-based or email-based
- keep it one-topic
- keep it concise
- skip add-ons unless they already built another guide

If the user is more advanced:

- add an add-on section from one prior built agent
- add schedule
- add delivery integration
- add multiple source lanes

## Success Condition

The build is successful if the user leaves with:

- a working recurring morning report agent
- a source definition file
- a report template
- one successful test run
- optionally one short section from another built agent

That is enough for this guide.
