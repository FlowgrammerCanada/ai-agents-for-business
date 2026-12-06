# Competitor Monitor Build Guide

## Purpose

Use this guide with `launch-agent` to help a user quickly launch a useful `Competitor Monitor` agent.

This guide is optimized for:

- fast setup
- strong business value
- low ambiguity
- useful v0 output

## Before you start

Assume the user has:

1. Downloaded or cloned this repo (https://github.com/FlowgrammerCanada/ai-agents-for-business).
2. Given the AI access to the repo's `skills/` folder, or knows its local path.
3. An AI tool that can read files and follow a skill. If it cannot load skills, it can follow `skills/launch-agent/SKILL.md` as written instructions.

The guide should tell the user to install `launch-agent` first from `skills/launch-agent`, then install or reference the required skills from the same `skills/` folder. No account or API key is required for the first version; any account the user later chooses to connect (email, Slack, a database) is theirs to set up, and no key belongs in this repo.

## What The User Is Building

A focused agent that watches a small set of competitors and produces a clear report on:

- website messaging changes
- pricing changes
- feature or launch page changes
- review themes and complaints
- community signals worth paying attention to

The user should leave with an agent that can answer:

- what changed
- why it matters
- what we should watch
- what opportunity or threat this creates

## Best For

- founders
- agencies
- consultants
- marketers
- product teams

## v0 Promise

The v0 agent should:

- monitor `3 competitors`
- use `3 source lanes max`
- produce `1 structured report`
- avoid paid enrichment by default
- avoid outreach or publishing

This is not a full intelligence platform.
It is a sharp first working version.

## Recommended Source Lanes For v0

Pick up to 3:

1. competitor website pages
2. pricing pages
3. one feature / launch / changelog page
4. review intelligence
5. community signal scan

Best default for this guide:

- homepage / product page
- pricing page
- reviews plus complaints summary

## Core Skills

- `competitor-profiling`
- `review-intelligence-digest`
- `community-signals`
- `hacker-news-scraper`

Useful extensions:

- `customer-research`
- `content-strategy`
- `copywriting`

## Skills And Files To Reuse

- `skills/competitor-profiling/SKILL.md`
- `skills/review-intelligence-digest/SKILL.md`
- `skills/community-signals/SKILL.md`
- `skills/hacker-news-scraper/SKILL.md`

Nothing else is required. If you already have a source list, style guide, earlier reports or other working files, give them to the builder and ask it to reuse them.

## Build Goal For Launch-Agent

The user is not building a giant monitoring system.

They are building an agent that:

1. reads a defined competitor list
2. checks selected source lanes
3. produces a readable report
4. optionally runs on a schedule later

## What Launch-Agent Should Build

Minimum build outputs:

- `my-agent/build-sheet.json`
- `my-agent/agent.md`
- `my-agent/outcome.md`
- `my-agent/first_prompt.txt`
- `my-agent/LAUNCH.md`
- `my-agent/NEXT-DIRECTIONS.md`
- `my-agent/competitors.csv`
- `my-agent/report-template.md`

Optional if time allows:

- `my-agent/evals/case-01/`
- `my-agent/agent-overview.html`

## Launch-Agent Kickoff Prompt

Use this as the initial direction if needed:

```text
I want to build a Competitor Monitor agent.

It should track 3 competitors, watch their website messaging, pricing, and review signals, and produce a structured report explaining what changed, why it matters, and what opportunities or threats it creates.

Keep v0 simple:
- 3 competitors
- 3 source lanes max
- no paid enrichment by default
- no outreach
- one clear report output

Use the Competitor Monitor build guide as the reference for scoping and interview details.
```

## Extra Questions Launch-Agent Should Ask

Ask these in addition to the normal launch-agent interview.

### Competitor Selection

0. Where is this repo's `skills/` folder on your computer?
1. Which `3 competitors` do you want to watch first?
2. What are their exact URLs?
3. Are these direct competitors, adjacent players, or aspirational players?

### Monitoring Focus

4. Which matters most in v0:
   - messaging
   - pricing
   - features
   - reviews
   - complaints
5. Do you want broad monitoring, or do you want to focus on one specific angle?
6. Which source lanes should be included in v0?

### Output Design

7. Do you want a `weekly report`, `daily summary`, or `on-demand scan`?
8. Should the report focus on:
   - threats
   - opportunities
   - content angles
   - product ideas
   - all of the above
9. Where should the report land:
   - markdown file
   - email
   - Discord
   - Supabase

### Boundaries

10. Do you want free-only sources for v0?
11. Should the agent only report changes, or also recommend responses?
12. What should it never do automatically?

## Recommended Default Answers

If the user is unsure, default to:

- `3 direct competitors`
- homepage + pricing + reviews
- weekly markdown report
- include threats, opportunities, and content angles
- free-only sources first
- no automatic publishing or outreach

## Input Template

Create `competitors.csv` like this:

```csv
name,website,homepage_url,pricing_url,feature_or_launch_url,notes
Competitor A,https://example.com,https://example.com,https://example.com/pricing,https://example.com/features,Main direct competitor
Competitor B,https://example2.com,https://example2.com,https://example2.com/pricing,https://example2.com/changelog,Mid-market competitor
Competitor C,https://example3.com,https://example3.com,https://example3.com/pricing,https://example3.com/product,Fast-growing adjacent player
```

## Output Template

Create `report-template.md` around this structure:

```md
# Competitor Monitor Report

## Scan Summary
- Run date:
- Competitors scanned:
- Source lanes used:

## Biggest Changes
- Competitor:
- Change:
- Why it matters:

## Pricing Signals

## Review And Complaint Signals

## Community / Market Signals

## Threats

## Opportunities

## Content Or Response Angles

## What To Watch Next
```

## Outcome Rubric

Use a simple pass/fail rubric in `outcome.md`.

Suggested criteria:

1. The report covers all selected competitors.
2. Each major claim cites a source URL or page.
3. The report clearly separates facts from interpretation.
4. The report includes at least one useful threat or opportunity.
5. The output format is readable and reusable.

## First Prompt

Use something like this for `first_prompt.txt`:

```text
Run the Competitor Monitor on the competitors listed in competitors.csv.

Use these source lanes:
- homepage or product page
- pricing page
- review / complaint signals

Write the output using report-template.md.

For each competitor, identify:
- what changed or stands out
- why it matters
- one threat
- one opportunity
- one content or product angle if relevant

Do not invent facts.
Do not enrich beyond public/free sources unless explicitly told to.
```

## Good v0 Boundaries

Do not let the build expand into:

- paid enrichment
- outreach automation
- CRM insertion
- too many competitors
- too many source lanes
- full historical diffing

If the user wants those, put them in `NEXT-DIRECTIONS.md`.

## Good v1 Ideas

- add community-signal scanning
- add review-source comparison
- add changelog / release monitoring
- add content draft suggestions from competitor moves
- add scheduled recurring runs

## Notes by experience level

If the user is less technical:

- keep it file-based
- keep it on-demand
- skip Supabase
- skip cron

If the user is more advanced:

- add scheduling
- add structured storage
- add response recommendations

## Success Condition

The build is successful if the user leaves with:

- a working v0 agent
- a competitor input file
- a report template
- one successful test run
- a clear v1 path

That is enough for this guide.
