# Lead Research / Prospecting Agent Build Guide

## Purpose

Use this guide with `launch-agent` to help a user launch a useful `Lead Research / Prospecting Agent`.

This guide is optimized for:

- direct business value
- realistic first output
- strong fit for agencies, consultants, and B2B builders
- a clean path from research to action without overbuilding

## Before you start

Assume the user has:

1. Downloaded or cloned this repo (https://github.com/FlowgrammerCanada/ai-agents-for-business).
2. Given the AI access to the repo's `skills/` folder, or knows its local path.
3. An AI tool that can read files and follow a skill. If it cannot load skills, it can follow `skills/launch-agent/SKILL.md` as written instructions.

The guide should tell the user to install `launch-agent` first from `skills/launch-agent`, then install or reference the required skills from the same `skills/` folder. No account or API key is required for the first version; any account the user later chooses to connect (email, Slack, a database) is theirs to set up, and no key belongs in this repo.

## What The User Is Building

A focused agent that finds and qualifies prospect targets from a defined ICP and returns:

- a target list
- why each target fits
- what signals made them interesting
- optional outreach angles

The agent should help answer:

- who should I go after
- why them
- what signal makes them worth attention

## Best For

- agencies
- consultants
- B2B founders
- operators
- sales-minded builders

## v0 Promise

The v0 agent should:

- use `one ICP`
- target `one segment`
- return `20 qualified targets`
- include fit rationale
- stay free-first where possible

This is not a full enrichment or outbound machine.
It is a sharp prospect research worker.

## Good v0 Inputs

Use a simple prospecting brief such as:

- who the target is
- what industry or segment matters
- geography if needed
- what makes a good fit
- what signals matter

Best default for this guide:

- one ICP
- one vertical or niche
- 20 targets
- free-first research

## Core Skills

- `prospecting`
- `customer-research`
- `competitor-profiling`
- `analytics`

Useful extensions:

- `github-repo-signals`
- `community-signals`
- `review-intelligence-digest`
- `revops`

## Skills And Files To Reuse

- `skills/prospecting/`

Nothing else is required. If you already have a source list, style guide, earlier reports or other working files, give them to the builder and ask it to reuse them.

## Build Goal For Launch-Agent

The user is building an agent that:

1. reads a clear ICP definition
2. researches possible targets
3. filters and ranks them
4. outputs a useful, justified list

## What Launch-Agent Should Build

Minimum build outputs:

- `my-agent/build-sheet.json`
- `my-agent/agent.md`
- `my-agent/outcome.md`
- `my-agent/first_prompt.txt`
- `my-agent/LAUNCH.md`
- `my-agent/NEXT-DIRECTIONS.md`
- `my-agent/icp-template.md`
- `my-agent/target-list-template.csv`

Optional if time allows:

- `my-agent/evals/case-01/`
- `my-agent/agent-overview.html`
- `my-agent/qualification-rubric.md`

## Launch-Agent Kickoff Prompt

Use this as the initial direction if needed:

```text
I want to build a Lead Research / Prospecting Agent.

It should take a defined ICP, research a segment, and return a ranked target list with reasons each company or account is a fit.

Keep v0 simple:
- one ICP
- one segment
- 20 targets
- free-first research
- no automatic outreach

Use the Lead Research / Prospecting build guide as the reference for scoping and interview details.
```

## Extra Questions Launch-Agent Should Ask

Ask these in addition to the normal launch-agent interview.

### ICP And Segment

0. Where is this repo's `skills/` folder on your computer?
1. Who is the exact ICP?
2. What industry, niche, or category should we focus on first?
3. Does geography matter?
4. Does company size matter?

### Qualification

5. What makes a target a good fit?
6. What should disqualify a target?
7. Which signals matter most:
   - hiring
   - bad reviews
   - community pain
   - GitHub activity
   - outdated website
   - funding
   - new launch
   - competitor use
8. Do you want a short score or simple fit/no-fit rationale?

### Output Design

9. How many targets do you want in the first run?
10. Should the output include:
   - company name
   - website
   - fit reason
   - signal observed
   - outreach angle
11. Where should the target list land:
   - markdown file
   - CSV
   - Supabase
   - CRM-ready export

### Boundaries

12. Should this be free-only in v0?
13. Do you want enrichment in v0, or leave it for v1?
14. Should the agent stop at research, or include suggested outreach angles?
15. What should it never do automatically?

## Recommended Default Answers

If the user is unsure, default to:

- one ICP
- one niche
- 20 targets
- website + public web + free-first research
- output as CSV plus short markdown summary
- fit reason plus signal observed
- no paid enrichment
- no outreach automation

## Input Template

Create `icp-template.md` like this:

```md
# Prospecting Brief

## Offer
What are we selling?

## ICP
Who is the best-fit buyer?

## Segment
Industry / niche:
Geography:
Company size:

## Good Fit Signals
- signal 1
- signal 2
- signal 3

## Bad Fit Signals
- signal 1
- signal 2

## Desired Output
- 20 targets
- fit reason
- observed signal
- optional outreach angle
```

## Output Template

Create `target-list-template.csv` like this:

```csv
company_name,website,segment,geography,fit_reason,signal_observed,priority,optional_outreach_angle,notes
Example Co,https://example.com,AI SaaS,Canada,"Matches ICP and serves startups","Recent launch + strong category fit",high,"Angle around speed to implementation",""
```

## Outcome Rubric

Use a simple pass/fail rubric in `outcome.md`.

Suggested criteria:

1. The list matches the stated ICP and segment.
2. Each target has a clear fit reason.
3. Each target has at least one observed signal or justification.
4. The output is easy to review and use.
5. No fabricated companies or unsupported claims appear.

## First Prompt

Use something like this for `first_prompt.txt`:

```text
Use icp-template.md as the prospecting brief.

Research the target segment and return 20 qualified targets.

For each target, include:
- company name
- website
- fit reason
- signal observed
- optional outreach angle if it is obvious

Write the structured list using target-list-template.csv and provide a short markdown summary of what patterns you found.

Do not invent companies.
Do not use paid enrichment unless explicitly told to.
Do not produce outreach drafts unless explicitly requested.
```

## Good v0 Boundaries

Do not let the build expand into:

- Apollo enrichment by default
- CRM insertion
- automated outreach
- giant multi-segment searches
- full pipeline orchestration

If the user wants those, move them into `NEXT-DIRECTIONS.md`.

## Good v1 Ideas

- Apollo enrichment
- outreach draft generation
- recurring target refresh
- Supabase or CRM insertion
- signal scoring upgrades
- community or GitHub signal layers

## Notes by experience level

If the user is less technical:

- keep it CSV-based
- keep it on-demand
- use free-first sources
- skip enrichment

If the user is more advanced:

- add GitHub or community signal layers
- add enrichment approval gates
- add direct handoff into an outreach workflow

## Success Condition

The build is successful if the user leaves with:

- a working v0 agent
- a clear ICP brief
- a target-list output format
- one successful prospecting run
- a clear v1 path into enrichment or outreach

That is enough for this guide.
