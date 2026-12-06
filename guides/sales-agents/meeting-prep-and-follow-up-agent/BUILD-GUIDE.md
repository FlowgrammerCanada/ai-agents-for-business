# Meeting Prep + Follow-Up Agent Build Guide

## Purpose

Use this guide with `launch-agent` to help a user launch a useful `Meeting Prep + Follow-Up Agent`.

This guide is optimized for:

- immediate personal usefulness
- easy demo value
- strong recurring workflow potential
- clear on-demand v0 scope

## Before you start

Assume the user has:

1. Downloaded or cloned this repo (https://github.com/FlowgrammerCanada/ai-agents-for-business).
2. Given the AI access to the repo's `skills/` folder, or knows its local path.
3. An AI tool that can read files and follow a skill. If it cannot load skills, it can follow `skills/launch-agent/SKILL.md` as written instructions.

The guide should tell the user to install `launch-agent` first from `skills/launch-agent`, then install or reference the required skills from the same `skills/` folder. No account or API key is required for the first version; any account the user later chooses to connect (email, Slack, a database) is theirs to set up, and no key belongs in this repo.

## What The User Is Building

A focused agent that helps before and after important conversations.

Before the meeting, it should:

- research the person, company, or event
- produce a clean prep brief
- surface context, risks, and talking points

After the meeting, it should:

- summarize the conversation
- extract action items
- draft a follow-up
- organize next steps

## Best For

- founders
- consultants
- sales people
- creators doing interviews or podcasts
- operators
- community leaders

## v0 Promise

The v0 agent should:

- support one meeting type first
- produce one prep brief
- produce one follow-up package
- use one output destination
- stay on-demand unless the user clearly wants calendar-triggered prep

This is not a full CRM automation system.
It is a high-value meeting worker.

## Good v0 Meeting Types

Pick one:

1. sales call
2. discovery call
3. podcast or interview
4. investor call
5. networking follow-up
6. event meeting

Best default for this guide:

- one person or company
- one prep brief
- one follow-up summary + draft

## Core Skills

- `launch-agent`
- `gog`
- `customer-research`
- `copywriting`

Useful extensions:

- `social`
- `competitor-profiling`
- `emails`

## Reuse What You Already Have

Nothing is required. If you already have a source list, style guide, earlier reports or other working files, give them to the builder and ask it to reuse them.

## Build Goal For Launch-Agent

The user is building an agent that:

1. takes a person, company, or meeting context
2. creates a useful pre-meeting brief
3. accepts notes or a recap after the meeting
4. returns follow-up assets

## What Launch-Agent Should Build

Minimum build outputs:

- `my-agent/build-sheet.json`
- `my-agent/agent.md`
- `my-agent/outcome.md`
- `my-agent/first_prompt.txt`
- `my-agent/LAUNCH.md`
- `my-agent/NEXT-DIRECTIONS.md`
- `my-agent/prep-template.md`
- `my-agent/followup-template.md`

Optional if time allows:

- `my-agent/evals/case-01/`
- `my-agent/agent-overview.html`
- `my-agent/meeting-types.md`

## Launch-Agent Kickoff Prompt

Use this as the initial direction if needed:

```text
I want to build a Meeting Prep + Follow-Up Agent.

It should prepare me before an important meeting by researching the person, company, or event, then help me after the meeting by organizing notes, action items, and a follow-up draft.

Keep v0 simple:
- one meeting type first
- one prep brief
- one follow-up package
- one output destination
- on-demand first

Use the Meeting Prep + Follow-Up build guide as the reference for scoping and interview details.
```

## Extra Questions Launch-Agent Should Ask

Ask these in addition to the normal launch-agent interview.

### Meeting Type And Context

0. Where is this repo's `skills/` folder on your computer?
1. What kind of meeting is this for first?
2. Should v0 prep for:
   - people
   - companies
   - events
   - all three
3. What is the main goal of the meeting:
   - close a deal
   - qualify someone
   - build relationship
   - interview them
   - prepare talking points

### Prep Scope

4. What should the prep brief include:
   - background
   - recent activity
   - company context
   - opening questions
   - risks
   - likely objections
5. Which sources should it use in v0?
6. Should it prefer official/company sources first?

### Follow-Up Scope

7. What should the follow-up include:
   - summary
   - tasks
   - email draft
   - CRM-style notes
   - all of the above
8. Where should the follow-up land:
   - markdown file
   - email draft
   - Gmail
   - Discord
   - Supabase

### Trigger And Boundaries

9. Is this on-demand or tied to calendar events?
10. Should the agent use prior relationship context if available?
11. What should it never do automatically?
12. Should draft creation be allowed in v0, or only notes?

## Recommended Default Answers

If the user is unsure, default to:

- one meeting type
- prep for person + company
- official sources first
- prep brief plus follow-up notes and draft
- markdown output
- on-demand only
- no automatic sending

## Input Template

Create `prep-template.md` like this:

```md
# Meeting Prep Request

## Meeting Type
Discovery call

## Who
Name:
Company:
Role:

## Goal
What do I want from this meeting?

## Known Context
- website
- LinkedIn
- past messages
- referral source

## What I Need
- prep brief
- talking points
- key questions
```

Create `followup-template.md` like this:

```md
# Meeting Follow-Up

## Summary

## Key Points

## Action Items

## Risks Or Concerns

## Follow-Up Draft

## Next Step
```

## Output Template

Good prep brief sections:

- meeting objective
- who this is
- company or event context
- what matters most
- suggested talking points
- suggested questions
- red flags or opportunities

Good follow-up package sections:

- summary
- action items
- owner and next step
- draft follow-up message

## Outcome Rubric

Use a simple pass/fail rubric in `outcome.md`.

Suggested criteria:

1. The prep brief contains useful context, not filler.
2. The brief includes actionable talking points or questions.
3. The follow-up package includes a clear summary and next steps.
4. The output is usable without heavy rewriting.
5. No automatic send or publish actions happen.

## First Prompt

Use something like this for `first_prompt.txt`:

```text
Use prep-template.md as the input.

Create a concise meeting prep brief that includes:
- objective
- who this is
- relevant company or event context
- 5 talking points or questions
- key risks or opportunities

Then show what the follow-up package should look like using followup-template.md.

Do not invent facts.
Do not send any messages.
Do not overfill with generic background.
```

## Good v0 Boundaries

Do not let the build expand into:

- full CRM automation
- automatic email sending
- heavy calendar workflows
- complicated relationship memory
- multi-step orchestration across many systems

If the user wants those, move them into `NEXT-DIRECTIONS.md`.

## Good v1 Ideas

- calendar-triggered prep
- Gmail draft creation
- CRM insertion
- transcript-to-followup flow
- relationship memory
- event-specific prep mode

## Notes by experience level

If the user is less technical:

- keep it file-based
- keep it on-demand
- skip Gmail integration
- skip calendar triggers

If the user is more advanced:

- add `gog` calendar context
- add Gmail draft creation
- add event-triggered prep
- add transcript or notes ingestion

## Success Condition

The build is successful if the user leaves with:

- a working v0 agent
- a prep request template
- a follow-up template
- one successful prep run
- a clear v1 path into calendar, drafts, or CRM

That is enough for this guide.
