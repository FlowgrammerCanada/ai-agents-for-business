# Start here

Build one useful system for your business

Start with the AI environment you already use. Choose one build, explain your business and work with your AI builder to make and test a first version.

## Start in three steps

1. Download or clone this repo into a permanent folder you can find again. Give your AI builder access to the repo folder. Keep your working project in a separate permanent folder so you do not overwrite these templates.
2. Paste [01: Set up launch-agent](../prompts/01-setup-launch-agent.txt). Replace the repo-folder placeholder with its location, or attach the requested files. If setup is already complete, ask the builder to check it without reinstalling anything.
3. Choose a build below. Open its Start Here page and paste its build prompt in the same conversation. Answer a few questions at a time, approve the first version and test the result.

This repo contains instructions, skills and templates. Your working agent or tracker is built with your AI as you go; downloading this repo does not install or activate anything.

## Choose one build

| Build | Choose it when you want to… | Bring |
| --- | --- | --- |
| [Multi-Agent Operating Standard](../START-HERE.md) | Create a coordinator that knows your agents, assigns work, checks handoffs and obeys your limits | One shared task and any agents you already use |
| [Sales Pipeline Builder](../../../sales-agents/sales-pipeline-agent/START-HERE.md) | Define stages that match your sales process and build a local tracker with next actions | Your offer and a few sales opportunities or anonymized examples |
| [Hot Lead Finder](../../../sales-agents/hot-lead-finder-agent/START-HERE.md) | Discover useful buying signals, select a couple, then detect them and review evidence with outreach drafts | What you sell, who buys and where you operate |
| [Sales Call Prep Agent](../../../sales-agents/sales-call-prep-agent/START-HERE.md) | Get a short, sourced pre-call briefing with an opening, questions and a useful next step | Your offer, a company/contact and a call objective |

Not sure? Use [02: Help me choose](../prompts/02-choose-my-build.txt). You only need one build to start. These systems can exchange approved information later; connecting all four is not part of the first build.

## What you need

You need a computer, your usual AI account, a permanent project folder and business context you are comfortable using in that environment. Remove private details from practice examples if needed. You do not need every model provider, a CRM, Apify or a paid data source.

A builder with file access and code execution can create and test a local project. A chat-only environment can help with discovery and produce files, but cannot prove that a local tracker, monitor or multi-agent team is running on your computer. [Setup](SETUP.md) explains the available routes.

## During the build

- `launch-agent` manages discovery, scoping, construction, tests and handoff. Your selected guide defines the business job and its acceptance tests.
- Only `launch-agent` is required. The [24-skill catalogue](SKILLS-MAP.md) includes optional helpers; do not install the whole library.
- Keep outreach as drafts. Review permissions before connecting accounts, enabling schedules or sending anything.
- If interrupted, use [03: Resume](../prompts/03-resume-my-build.txt). If stuck, use [Troubleshooting](TROUBLESHOOTING.md).

## Finish and show your build

Use [04: Test and wrap up](../prompts/04-test-and-wrap-up.txt). Save your first result, test evidence, run instructions and next improvement. Prepare a three-minute demo with [DEMO.md](DEMO.md).

Optional: read [OpenClaw upgrade readiness](UPGRADE-OPENCLAW.md). Finish and back up your build before considering an upgrade. You can skip it and keep using your existing environment.
